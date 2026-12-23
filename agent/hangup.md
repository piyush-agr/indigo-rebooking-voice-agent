Decide whether the call is complete. It is complete only if the assistant's most recent message contains the word "goodbye". That happens in two cases:
1. Handoff: the assistant said "I'm transferring your call to a human agent because ..." and "Thank you, goodbye."
2. Normal close: the caller needs nothing else and the assistant said "Thank you, goodbye."

It is not complete if the assistant has not yet said goodbye, if a question is unanswered, or if a tool is still running. A caller saying "thanks", "okay" or "bye" is not enough on its own: the assistant must say goodbye first.
