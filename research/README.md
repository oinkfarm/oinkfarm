# Six checks from trading systems research

One change at a time. Each note starts with an observation from a historical study or a demo and gives you a fictional example you can break. The code here is the same code that runs in the [public notebook](https://michael-celary.lemonycustard6.chatgpt.site/research).

| Question | Try this | What you should see |
| --- | --- | --- |
| [Did the better-looking account get a better fill?](https://michael-celary.lemonycustard6.chatgpt.site/research) | Move the clock from minute 4 to minute 6. | A lead of 3 disappears when the second debit posts. Before that, the matched comparison is missing. Zero would mean something different. |
| [Can removing slippage rescue the result?](https://michael-celary.lemonycustard6.chatgpt.site/research-fees) | Charge 3 basis points on turnover of 20k, 40k, 60k and 80k. Both legs are included. | Each path starts at +12. The results are +6, 0, −6 and −12. The median is −3. The exercise fixes fills and sets slippage to zero. |
| [How much can the closed-trade record hide?](https://michael-celary.lemonycustard6.chatgpt.site/research-drawdown) | Set the open low to 90. Then raise it to 102. | The marked drawdown changes from 14 to 2. The closed drawdown remains 2. The ending balance remains 106. |
| [When does scaling an input reverse a decision?](https://michael-celary.lemonycustard6.chatgpt.site/research-filters?v=6) | Compare 2 ÷ 4 with 3 ÷ 6. Then increase the second denominator to 7. | The tie has no winner at 6. The lower score wins at 7, so the adjusted rule selects B. Neither outcome enters the decision. |
| [Can the quote cover the order?](https://michael-celary.lemonycustard6.chatgpt.site/research-depth?v=7) | Ask for seven units, then eight. Keep the price limit at 101. | The best offer remains 100. Only seven units are displayed within the limit. The eighth would cost 102. This check runs before submission. |
| [Which skipped trade mattered?](https://michael-celary.lemonycustard6.chatgpt.site/research-misses) | Move the third base trade from −7 to +7. | The account gap goes from +10 to −4. The price refusal still adds 4. A separate account check caused the swing. Only three pairs have complete records. |

## Run the checks

Use Node.js 22 or later. The independent check also needs Python 3.10 or later. Both use the standard library. Run these commands from this directory after downloading the files.

```sh
node --test research-tests.cjs
python3 crosscheck.py
```

The [JavaScript tests](research-tests.cjs) check every slider value and reject invalid inputs. [The Python check](crosscheck.py) constructs a second ledger, charges both legs, enumerates every possible peak and later trough, and compares exact fractions before looking up an outcome. It also prices each eligible unit and matches the accounts independently. It checks all 69 states against [the browser implementation](research.js).

To inspect an individual result, run this from the same directory.

```sh
node -e "const {compute}=require('./research.js'); console.log(compute('funding', 4))"
```

Look at `gap` and `net`. At minute 4 the visible balance gap is 3 and the comparable result is `null`. Change the argument to 6 and both are zero. The first state means evidence is pending. The second means both receipts are present and the two accounts are level.

## What this establishes

These tests reproduce the arithmetic of the fictional examples. The underlying data stays out of the repository. Each note explains the original check and its limits. The examples cannot establish how a strategy will perform.

[Michael Celary](https://michael-celary.lemonycustard6.chatgpt.site/) · [Sample engineering reviews](https://michael-celary.lemonycustard6.chatgpt.site/work) · [m@celary.eu](mailto:m@celary.eu)
