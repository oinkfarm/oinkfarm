# Can you trust the number of jobs closed?

A workshop has two finished repairs on the board. One was closed while the book was still on the bench. When permission finally arrived, the desk treated it as a duplicate.

[Try the desk](https://research.celary.eu/ai-inbox) · [Read the implementation brief](https://research.celary.eu/Inbox-pilot-brief.pdf) · [Explore all twelve field notes](https://research.celary.eu/ai#articles)

## Reproduce the two decisions

Run the following command at the repository root with a recent Node.js release. It uses built-in modules, local fixtures and no network calls.

```sh
node --test ai-at-work/check.test.cjs
```

Open [the ten messages](messages.json) at items 6 and 8. The incoming text, the assistant’s proposed state and a person’s confirmation are all scripted. The routing logic reads structured proposals. It never interprets the text or calls a model. The `expected` field scores an action after the desk chooses it.

| Fictional replay | Closed | Wrong closes | Missed closes | Human checks |
| --- | ---: | ---: | ---: | ---: |
| Route by ticket and state | 2 | 1 | 1 | 4 |
| Also confirm each proposed close | 2 | 0 | 0 | 7 |

A person reviews three more decisions in [the second replay](desk.js). A withheld confirmation on message 6 leaves the job open. By message 8 the desk can act on the real approval. A team still has to decide whether the extra review time is worth the risk it avoids. Ten examples cannot tell us how often the mistake happens in a business.

## What is the saved time worth?

[Try a separate fictional trial](https://research.celary.eu/ai-value) or change [the worksheet inputs](example.json). Twenty correct cases take 40 staff minutes in the first version and 20 in the second. At 600 cases a month that releases ten hours. At €30 per usable hour, €60 in extra running costs and €750 of setup spread over six months, the monthly value is **€115** if all ten hours can be used and **−€185** if none can. These are invented costs.

[The calculator](pilot.js) compares correct decisions per staff hour. A missing approval, a rise in mistakes or an unfinished case can stop the decision even when the arithmetic looks attractive. The example uses a target of two times the rate and positive value to justify a larger test. It gives no estimate of actual client savings.

## How I’d test this with a team

Give a reviewer the original requests with the assistant’s verdict hidden. Agree what counts as an error before testing. Compare two approaches on the same unseen cases. Include review and correction time. Ask who can use the time saved and what they would do with it.

[Discuss an inbox or handover pilot](https://research.celary.eu/ai#pilot) · [Michael Celary](https://research.celary.eu/)
