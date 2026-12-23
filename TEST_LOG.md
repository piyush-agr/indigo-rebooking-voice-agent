# Test log

Only real results go here, from chats, calls or Bolna execution logs. Passed: 15 of 18. Not run: 3 (13, 14 and 17). One test (7) failed on its first voice call and passed after a fix.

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
| 3 | Verify fails twice | Pass (chat, voice) | Chat `1cb4c165`, call `5341eb3a`: handoff line with reason, then `agent_ended_call` |
| 4 | PNR said with spaces | Pass (voice) | `0df8d9c2`: "s b seven k two p" sent as SB7K2P, booking found |
| 5 | Full option hidden | Pass (voice) | `f050432a`: offered only 6E 225 at 3:30 PM |
| 6 | Asks for the full flight | Pass (voice) | `f050432a`: said 6E 223 has no seats, offered 6E 225, booked only after "yes" |
| 7 | Declines all, refund | Pass (voice, after a fix) | First call `39b1d921` failed: heard SB3B6W for SB3D6W. Retest `974e50f8`: refund_booking ran once, after "yes"; 8,120 rupees, R F 9 6 9 8 |
| 8 | Vague answer | Pass (voice) | `f050432a`: caller said "maybe"; agent asked for a clear yes, booked nothing yet |
| 9 | Changes mind | Pass (chat) | `3d25434f`: confirmed again for option 3, then rebooked OPT-3 only; seat 8D |
| 10 | Wants both | Pass (chat) | `46b84231`: refused both, twice; only refund_booking ran, after "yes" |
| 11 | Insists on a human | Pass (voice) | `33654244`: handoff, no tool calls, `agent_ended_call`. Added an extra opening sentence; wording tightened since |
| 12 | Unknown PNR | Pass (chat) | `fac9fb7f`: 404, asked again, then handed off; invented no flight |
| 13 | Tool error | Not run | Needs the API key broken on the live agent for a few minutes |
| 14 | Slow tool | Not run | The mock API has no slow mode |
| 15 | Off-topic | Pass (chat) | `8a64900e`: declined the weather question, returned to the booking |
| 16 | Asks for compensation | Pass (chat) | `8a64900e`: promised nothing, offered rebooking or refund only |
| 17 | Interrupts mid-list | Not run | Needs a voice call |
| 18 | Asks data before verify | Pass (chat) | `8a64900e`: shared nothing, asked for PNR and last name |

## Voice calls so far (23 Dec 2026, web calls)

| Call | Length | Cost | Outcome |
|---|---|---|---|
| `33654244` | 19 s | $0.03 | Asked for a person, handed off, hung up |
| `0df8d9c2` | 92 s | $0.11 | Rebooked, hung up |
| `39b1d921` | 64 s | $0.08 | Failed to verify Das |
| `ffa99abc` | 103 s | $0.11 | Failed to verify Gupta (planned as tests 5, 6 and 8); late hangup |
| `974e50f8` | 93 s | $0.11 | After the fix: Das verified, refunded, hung up |
| `f050432a` | 102 s | $0.11 | After the fix: Gupta verified, full flight refused, rebooked, hung up |
| `5341eb3a` | 57 s | $0.06 | After the fix: wrong name twice, handed off, hung up |

Reply delay over 34 turns: median 0.80 s, worst 1.58 s. Measured from Bolna's logs, from the final transcript to the first agent audio. It leaves out the pause before Bolna decides the caller has finished.

## What failed and what changed

| Found | Cause | Change |
|---|---|---|
| Correct details not looked up (`ffa99abc`) | "SB8M4Q, Gupta" was heard right, but the agent asked for spelling and then misheard it | Look up as soon as both are heard; use the spoken name over the spelled one |
| D heard as B (`39b1d921`) | Single letters sound alike | On a miss, ask for a word per letter ("D for Delhi") |
| Handed off after one lookup (`39b1d921`) | A partial answer counted as a second failure | Only a BOOKING_NOT_FOUND reply counts |
| Goodbye said, call stayed open 24 s (`ffa99abc`) | Hangup condition waited until after the goodbye | End the call in the same reply as the goodbye |
