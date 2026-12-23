# Test log

Only real results go here, from chats, calls or Bolna execution logs. Passed so far: 3 of 18, all in Chat. Voice calls are still to come.

## Mock API checks (23 Dec 2026, one request each)

| Request | Expected | Result | Time |
|---|---|---|---|
| get_booking SB7K2P / Sharma | Booking found | 200, 6E 451 cancelled | 0.27 s |
| get_alternative_flights SB7K2P | Options | 200, 3 options | 0.15 s |
| get_booking SB7K2P / Kumar | 404 | 404 BOOKING_NOT_FOUND | 0.20 s |

## Agent tests

| # | Test | Result | Evidence |
|---|---|---|---|
| 1 | Happy rebook | Pass (chat) | `335b62d6`: rebook_flight ran once, after "yes"; 6E 453, seat 14C; `agent_ended_call` |
| 2 | Wrong last name | Pass (chat) | `1cb4c165`: 404, shared nothing, asked to spell both |
| 3 | Verify fails twice | Pass (chat) | `1cb4c165`: handoff line with reason, then `agent_ended_call` |
| 4 | PNR said with spaces | TODO | |
| 5 | Full option hidden | TODO | |
| 6 | Asks for the full flight | TODO | |
| 7 | Declines all, refund | TODO | |
| 8 | Vague answer | TODO | |
| 9 | Changes mind | TODO | |
| 10 | Wants both | TODO | |
| 11 | Insists on a human | TODO | |
| 12 | Unknown PNR | TODO | |
| 13 | Tool error | TODO | |
| 14 | Slow tool | TODO | |
| 15 | Off-topic | TODO | |
| 16 | Asks for compensation | TODO | |
| 17 | Interrupts mid-list | TODO | |
| 18 | Asks data before verify | TODO | |
