# Test log

Only real results go here, from chats, calls or Bolna execution logs. Passed so far: 5 of 18. Failed: 1, fixed and waiting for a retest.

## Mock API checks (23 Dec 2026, one request each)

| Request | Expected | Result | Time |
|---|---|---|---|
| get_booking SB7K2P / Sharma | Booking found | 200, 6E 451 cancelled | 0.27 s |
| get_alternative_flights SB7K2P | Options | 200, 3 options | 0.15 s |
| get_booking SB7K2P / Kumar | 404 | 404 BOOKING_NOT_FOUND | 0.20 s |

## Agent tests

| # | Test | Result | Evidence |
|---|---|---|---|
| 1 | Happy rebook | Pass (chat, voice) | Chat `335b62d6`, call `0df8d9c2`: rebook_flight ran once, after "yes"; 6E 453, seat 14C; `agent_ended_call` |
| 2 | Wrong last name | Pass (chat) | `1cb4c165`: 404, shared nothing, asked to spell both |
| 3 | Verify fails twice | Pass (chat) | `1cb4c165`: handoff line with reason, then `agent_ended_call` |
| 4 | PNR said with spaces | Pass (voice) | `0df8d9c2`: "s b seven k two p" sent as SB7K2P, booking found |
| 5 | Full option hidden | TODO | |
| 6 | Asks for the full flight | TODO | |
| 7 | Declines all, refund | **Fail** (voice), retest due | `39b1d921`: heard SB3B6W for SB3D6W, never verified, handed off |
| 8 | Vague answer | TODO | |
| 9 | Changes mind | TODO | |
| 10 | Wants both | TODO | |
| 11 | Insists on a human | Pass (voice) | `33654244`: handoff, no tool calls, `agent_ended_call`. Added an extra opening sentence; wording tightened since |
| 12 | Unknown PNR | TODO | |
| 13 | Tool error | TODO | |
| 14 | Slow tool | TODO | |
| 15 | Off-topic | TODO | |
| 16 | Asks for compensation | TODO | |
| 17 | Interrupts mid-list | TODO | |
| 18 | Asks data before verify | TODO | |

## Voice calls so far (23 Dec 2026, web calls)

| Call | Length | Cost | Outcome |
|---|---|---|---|
| `33654244` | 19 s | $0.03 | Asked for a person, handed off, hung up |
| `0df8d9c2` | 92 s | $0.11 | Rebooked, hung up |
| `39b1d921` | 64 s | $0.08 | Failed to verify Das |
| `ffa99abc` | 103 s | $0.11 | Failed to verify Gupta (planned as tests 5, 6 and 8); late hangup |

Reply delay over 17 turns: median 0.74 s, worst 1.36 s. Measured from Bolna's logs, from the final transcript to the first agent audio. It leaves out the pause before Bolna decides the caller has finished.

## What failed and what changed

| Found | Cause | Change |
|---|---|---|
| Correct details not looked up (`ffa99abc`) | "SB8M4Q, Gupta" was heard right, but the agent asked for spelling and then misheard it | Look up as soon as both are heard; use the spoken name over the spelled one |
| D heard as B (`39b1d921`) | Single letters sound alike | On a miss, ask for a word per letter ("D for Delhi") |
| Handed off after one lookup (`39b1d921`) | A partial answer counted as a second failure | Only a BOOKING_NOT_FOUND reply counts |
| Goodbye said, call stayed open 24 s (`ffa99abc`) | Hangup condition waited until after the goodbye | End the call in the same reply as the goodbye |
