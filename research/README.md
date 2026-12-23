# Trading systems research

## Which trade takes the free slot?

I changed the hours when a strategy could open a position. In two historical periods, deleting rows from the old log got the direction of the change right. It understated the improvement in one period and the damage in the other. The extra trades only appeared when I replayed the decisions.

[The trade you add by banning an entry](https://michael-celary.lemonycustard6.chatgpt.site/trading-hours) uses a fictional morning to show where the shortcut breaks. A takes the only slot at 08:55 and closes at 09:40 for −3. B arrives at 09:10 and would close at 10:00 for −5. The original run skips B. The new rules allow entries from 09:00.

| Try it | Delete rows from the old log | Replay the opportunities | What a test should catch |
| --- | --- | --- | --- |
| [One slot](https://michael-celary.lemonycustard6.chatgpt.site/trading-hours#experiment) | No trades, net 0 | B, net −5 | A change of +3 becomes −2. |
| [B breaks even](https://michael-celary.lemonycustard6.chatgpt.site/trading-hours?b=0#experiment) | No trades, net 0 | B, net 0 | The exact net and change both agree. The fills differ. |
| [Add C at 09:45](https://michael-celary.lemonycustard6.chatgpt.site/trading-hours?c=1#experiment) | C, net +7 | B, net −5 | C still meets the time rule. B occupies the slot. |
| [Give it two slots](https://michael-celary.lemonycustard6.chatgpt.site/trading-hours?slots=2#experiment) | B, net −5 | B, net −5 | The original log already contains B. |

Run these commands from this directory with Python 3.10 or later. No packages, data downloads or credentials are needed.

```sh
python3 trading_hours.py
python3 -m unittest -v test_trading_hours
```

[The fixture](trading_hours.py) is the same file you can download from the article. To test a different engine, pass a function to `check_engine`. It receives a chronological stream of opportunities, an inclusive opening minute and a position limit. Return the IDs it admitted in order. An exit at 09:40 frees a slot for a new entry at 09:40. The 125 checks cover admission and release. This small example assumes fixed sizes, no entry ties and no partial fills.

[The tests](test_trading_hours.py) include a deliberately broken adapter that starts from an export. Its first failure is at **08:56**. The first trade is now ineligible and the export has no record of B.

### How often can an exact total hide the problem in this example?

I tried every setting in the article. There are 31 opening minutes, 11 possible results for B, two position limits and two choices for including C. That gives **1,364 synthetic cases**.

- In **330**, deleting rows and replaying select different trades. There are 15 openings from 08:56 through 09:10, one slot, 11 results and two choices for C.
- In **15 of those 330**, the net totals still agree. B breaks even and C is absent.
- In **225 of the 330**, the two methods point in opposite directions. Without C this happens for four results below −3. With C it happens for all eleven results. Multiply those 15 combinations by 15 opening times.

These are counts of settings I designed. They tell me which errors my tests can catch. They say nothing about how often the errors occur in a market.

## Six more checks from trading systems research

One change at a time. Each note starts with an observation from a historical study or a demo and gives you a fictional example you can break. The code here is the same code that runs in the [public notebook](https://michael-celary.lemonycustard6.chatgpt.site/research).

| Question | Try this | What you should see |
| --- | --- | --- |
| [Did the better-looking account get a better fill?](https://michael-celary.lemonycustard6.chatgpt.site/research) | Move the clock from minute 4 to minute 6. | A lead of 3 disappears when the second debit posts. Before that, the matched comparison is missing. Zero would mean something different. |
| [Can removing slippage rescue the result?](https://michael-celary.lemonycustard6.chatgpt.site/research-fees) | Charge 3 basis points on turnover of 20k, 40k, 60k and 80k. Both legs are included. | Each path starts at +12. The results are +6, 0, −6 and −12. The median is −3. The exercise fixes fills and sets slippage to zero. |
| [How much can the closed-trade record hide?](https://michael-celary.lemonycustard6.chatgpt.site/research-drawdown) | Set the open low to 90. Then raise it to 102. | The marked drawdown changes from 14 to 2. The closed drawdown remains 2. The ending balance remains 106. |
| [When does scaling an input reverse a decision?](https://michael-celary.lemonycustard6.chatgpt.site/research-filters?v=6) | Compare 2 ÷ 4 with 3 ÷ 6. Then increase the second denominator to 7. | The tie has no winner at 6. The lower score wins at 7, so the adjusted rule selects B. Neither outcome enters the decision. |
| [Can the quote cover the order?](https://michael-celary.lemonycustard6.chatgpt.site/research-depth?v=7) | Ask for seven units, then eight. Keep the price limit at 101. | The best offer remains 100. Only seven units are displayed within the limit. The eighth would cost 102. This check runs before submission. |
| [Which skipped trade mattered?](https://michael-celary.lemonycustard6.chatgpt.site/research-misses) | Move the third base trade from −7 to +7. | The account gap goes from +10 to −4. The price refusal still adds 4. A separate account check caused the swing. Only three pairs have complete records. |

### Run the six checks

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

## Which rule passes all the checks?

I started with a historical shortlist of rules that finished ahead on every market with enough data. I subtracted the best trade in each market. Then I went back to the original totals and subtracted the best day instead.

Every rule still positive across all markets in both checks had at least one simulated entry larger than a whole minute’s reported volume. The rules with no execution flags all failed the best-day test in at least one market.

[The empty shortlist](https://michael-celary.lemonycustard6.chatgpt.site/shortlist) uses nine invented trades on one market to show why the two lists can have no names in common.

| Rule | Net after costs | Without best trade | Without best day | Largest fill relative to minute volume | Why it fails |
| --- | ---: | ---: | ---: | ---: | --- |
| A | +12 | +6 | +4 | 8 / 5 | The simulation filled more than the reported minute volume. |
| B | +9 | +3 | −2 | 2 / 9 | Two wins occurred on the same day. |
| C | +10 | −8 | +4 | 3 / 8 | A same-day loss concealed the importance of one win. |

[Change volume from 5 to 8](https://michael-celary.lemonycustard6.chatgpt.site/shortlist?v=8). A clears the volume check at equality. That tells me nothing about the price available when the order arrived. A full minute’s volume becomes known too late to make the decision. Both subtractions hold all later admissions fixed.

Use Python 3.10 or later in this directory. The [example](shortlist.py) and [tests](test_shortlist.py) use the standard library.

```sh
python3 shortlist.py
python3 shortlist.py --volume 8
python3 shortlist.py --skip trade
python3 -m unittest -v test_shortlist
```

The check requires the **same rule ID** to pass on every requested market. A missing market stops the comparison. The tests cover all 88 browser settings, including the case where the result after subtraction is exactly zero. A separate two-market example gives each market a passing rule but leaves the intersection empty.

## What this establishes

These tests reproduce the arithmetic of the fictional examples. The underlying data stays out of the repository. Each note explains the original check and its limits. The examples cannot establish how a strategy will perform.

[Michael Celary](https://michael-celary.lemonycustard6.chatgpt.site/) · [Sample engineering reviews](https://michael-celary.lemonycustard6.chatgpt.site/work) · [m@celary.eu](mailto:m@celary.eu)
