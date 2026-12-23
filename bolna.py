"""Set up the agent on Bolna and read its logs. Places no calls.

  python3 bolna.py wallet            show balance
  python3 bolna.py voices            list female Indian-accent voices
  python3 bolna.py create            create the agent (or update it if BOLNA_AGENT_ID is set)
  python3 bolna.py get               read the saved agent back
  python3 bolna.py logs              cost and delay of every run

Reads BOLNA_API_KEY, MESA_CLASS_KEY and BOLNA_AGENT_ID from .env.
"""
import json, os, pathlib, statistics, sys, urllib.error, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).parent
ENV = dict(os.environ)
if (HERE / ".env").exists():
    for line in (HERE / ".env").read_text().splitlines():
        k, eq, v = line.removeprefix("export ").partition("=")
        if eq and not k.startswith("#"):
            ENV[k.strip()] = v.strip().strip("'\"")


def redact(text):
    for k in ("BOLNA_API_KEY", "MESA_CLASS_KEY"):
        if ENV.get(k):
            text = text.replace(ENV[k], f"<{k}>")
    return text


def api(method, path, body=None):
    req = urllib.request.Request(
        "https://api.bolna.ai" + path, method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": "Bearer " + ENV["BOLNA_API_KEY"], "Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        sys.exit(f"{method} {path} -> {e.code}: {redact(e.read().decode())[:600]}")


def payload():
    raw = (HERE / "agent/tools.json").read_text().replace("<MESA_CLASS_KEY>", ENV["MESA_CLASS_KEY"])
    tools = json.loads(raw)
    params = {t["name"]: t.pop("value") for t in tools}
    synth = json.loads((HERE / "agent/voice.json").read_text())
    return {
        "agent_config": {
            "agent_name": "IndiGo flight rebooking (Mesa)",
            "agent_welcome_message": (HERE / "agent/welcome.txt").read_text().strip(),
            "agent_type": "other",
            "tasks": [{
                "task_type": "conversation",
                "toolchain": {"execution": "sequential", "pipelines": [["transcriber", "llm", "synthesizer"]]},
                "tools_config": {
                    "llm_agent": {"agent_type": "simple_llm_agent", "agent_flow_type": "streaming",
                                  "llm_config": {"provider": "openai", "model": "gpt-4.1-mini",
                                                 "max_tokens": 150, "temperature": 0.2}},
                    "synthesizer": synth,
                    "transcriber": {"provider": "deepgram", "model": "nova-3",
                                    "language": "en", "stream": True,
                                    "encoding": "linear16", "sampling_rate": 16000, "endpointing": 250,
                                    "keywords": "PNR,IndiGo,Sharma,Gupta,Das,refund,rebook,"
                                                "B for Bombay,D for Delhi,G for Goa,M for Mumbai,P for Pune"},
                    "input": {"provider": "plivo", "format": "wav"},
                    "output": {"provider": "plivo", "format": "wav"},
                    "api_tools": {"tools": tools, "tools_params": params},
                },
                "task_config": {
                    "hangup_after_silence": 20, "trigger_user_online_message_after": 10,
                    "call_terminate": 300, "incremental_delay": 400, "number_of_words_for_interruption": 2,
                    "hangup_after_LLMCall": True,
                    # The agent speaks its own goodbye, so Bolna adds none and the caller can't cancel it.
                    "call_hangup_message": None, "interruptible_hangup_message": False,
                    "call_cancellation_prompt": (HERE / "agent/hangup.md").read_text().strip(),
                },
            }],
        },
        "agent_prompts": {"task_1": {"system_prompt": (HERE / "agent/prompt.md").read_text().strip()}},
    }


def main(cmd):
    aid = ENV.get("BOLNA_AGENT_ID")
    if cmd == "wallet":
        print("wallet:", api("GET", "/user/me").get("wallet"))
    elif cmd == "voices":
        for p in api("GET", "/api/v1/voice-config/tts?language=en")["providers"]:
            for m in p["models"] if p["is_supported"] else []:
                q = urllib.parse.urlencode({"language": "en", "provider_id": p["id"], "model_id": m["id"]})
                for v in api("GET", "/api/v1/voice-config/tts/voices?" + q)["items"]:
                    if v.get("gender") == "female" and "ind" in str(v.get("accent")).lower():
                        print(p["slug"], m["model_id"], v["voice_id"], v["name"], v.get("use_case"), sep=" | ")
    elif cmd == "create":
        print(redact(str(api("PUT", "/v2/agent/" + aid, payload()) if aid else api("POST", "/v2/agent", payload()))))
    elif cmd == "get":
        print(redact(json.dumps(api("GET", "/v2/agent/" + aid), indent=2)))
    elif cmd == "logs":
        runs = api("GET", f"/v2/agent/{aid}/executions")
        ttfa = []
        for r in runs.get("data", []) if isinstance(runs, dict) else runs:
            ms = (r.get("latency_data") or {}).get("time_to_first_audio")
            ttfa += [ms] if ms else []
            print(r["id"], r["status"], r.get("conversation_duration"), "s", r.get("total_cost"), "cents", ms, "ms",
                  r.get("termination_reason"))
        if ttfa:
            print("first audio: median", statistics.median(ttfa), "ms, worst", max(ttfa), "ms")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
