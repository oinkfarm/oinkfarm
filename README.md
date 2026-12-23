# Michael Celary

I build trading systems. I’m particularly interested in the first point where a trading decision, an exchange record and an account balance stop agreeing.

**[Portfolio](https://michael-celary.lemonycustard6.chatgpt.site/)** · [Engineering profile (PDF)](https://michael-celary.lemonycustard6.chatgpt.site/michael-celary.pdf) · [Paid reviews and roles](https://michael-celary.lemonycustard6.chatgpt.site/work) · [Writing](https://michael-celary.lemonycustard6.chatgpt.site/#writing)

## The trade you add by banning an entry

I moved the opening time to 09:00. Deleting the early trade made the result look **3 units better**. Replaying the same fictional morning made it **2 worse**. A trade that had never made it into the original log took the free slot.

[Try the replay](https://michael-celary.lemonycustard6.chatgpt.site/trading-hours#experiment) · [Make the totals agree](https://michael-celary.lemonycustard6.chatgpt.site/trading-hours?b=0#experiment) · [Test an engine in Python](https://github.com/oinkfarm/oinkfarm/blob/main/research/trading_hours.py) · [See the failing shortcut](https://github.com/oinkfarm/oinkfarm/blob/main/research/test_trading_hours.py)

With the second trade set to zero, both reports show the same net and the same improvement. One log is empty. The other contains a trade. That’s why my first test compares the trade IDs.

## The empty shortlist

A backtest earns 18 on Monday morning, loses 12 that afternoon and earns 4 on Tuesday. Take out its best day and it keeps 4. Take out its best trade and it loses 8.

[Change the checks](https://michael-celary.lemonycustard6.chatgpt.site/shortlist) · [Run the Python example](https://github.com/oinkfarm/oinkfarm/blob/main/research/shortlist.py) · [Inspect the tests](https://github.com/oinkfarm/oinkfarm/blob/main/research/test_shortlist.py)

The example is fictional. In the historical review behind it, every rule that survived both subtractions across markets had a simulated order bigger than a whole minute’s reported volume.

## Six more research checks you can run

Two demo accounts owed the same funding payment. The debits posted minutes apart. What looked like a difference in execution could disappear without a trade.

[Move the funding clock](https://michael-celary.lemonycustard6.chatgpt.site/research) · [Remove slippage](https://michael-celary.lemonycustard6.chatgpt.site/research-fees) · [Reveal open losses](https://michael-celary.lemonycustard6.chatgpt.site/research-drawdown) · [Change a filter](https://michael-celary.lemonycustard6.chatgpt.site/research-filters) · [Size an order](https://michael-celary.lemonycustard6.chatgpt.site/research-depth) · [Explain a missed trade](https://michael-celary.lemonycustard6.chatgpt.site/research-misses)

[Read the models and run the Python cross-check](https://github.com/oinkfarm/oinkfarm/tree/main/research). All 69 settings use fictional inputs. The examples show what I checked and where the evidence runs out.

## Try a failure case

| Question | Experiment | Inspect the work |
| --- | --- | --- |
| Can a filter pick the weaker trade every time and still come out ahead? | [Change the six trades in Filter Lab](https://michael-celary.lemonycustard6.chatgpt.site/filter-lab) | [Read the calculation](https://michael-celary.lemonycustard6.chatgpt.site/entry-filter) |
| What if a fill arrives after you reconstructed the order? | [Step through Execution Lab](https://oinkfarm.github.io/execution-lab/) | [Source and tests](https://github.com/oinkfarm/execution-lab) |
| What if costs double while every fill stays the same? | [Stress a fictional account](https://oinkfarm.github.io/account-lab/) | [Source and tests](https://github.com/oinkfarm/account-lab) |
| How far does the visible book go at a given size? | [Try Liquidity Scan](https://github.com/oinkfarm/liquidity-scan#try-it) | [Read the Python](https://github.com/oinkfarm/liquidity-scan/blob/main/scan.py) |

The browser examples use synthetic data. Filter Lab also works as a standalone offline file. Liquidity Scan reads public order books without account credentials.

## Incident notes

- [One fill, two records](https://michael-celary.lemonycustard6.chatgpt.site/one-fill) explains how a ledger doubled a position even though every execution ID was unique.
- [The stock split that broke a backtest](https://michael-celary.lemonycustard6.chatgpt.site/stock-split) follows three unexpected entry prices back to an eight-for-one split.

## Work with me

[Replay one disputed order](https://michael-celary.lemonycustard6.chatgpt.site/work#execution) or [compare a rule change](https://michael-celary.lemonycustard6.chatgpt.site/work#research). Each review includes a sample report. The [offline kit](https://michael-celary.lemonycustard6.chatgpt.site/michael-celary-checks.zip) includes the example code and tests.

I’m open to engineering roles and scoped projects involving exchange integrations, order reconciliation and backtest validation. My work spans Python, Rust, JavaScript and SQL. I use AI tools for development and test against independent evidence.

[Email me](mailto:m@celary.eu) · [LinkedIn](https://www.linkedin.com/in/mcelary/) · [X](https://x.com/TraderMxx) · [RSS](https://michael-celary.lemonycustard6.chatgpt.site/feed.xml)
