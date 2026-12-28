# Michael Celary

**Trader and entrepreneur · Systematic trading research · AI workflow consulting**

I use AI to investigate trading ideas. I also look at what happens when an assistant hands a job back to a person. One of mine sent three completion reports for the same study. [I went looking for the other two schedules.](https://research.celary.eu/ai-finished-three-times)

[Research](https://research.celary.eu/) · [AI at work](https://research.celary.eu/ai) · [LinkedIn](https://www.linkedin.com/in/mcelary/) · [X](https://x.com/TraderMxx)

## Two repairs closed. Which one closed too early?

A fictional workshop gets ten messages. An assistant reads “Please don’t close ticket 41 yet” and proposes closing it. Two messages later the real approval looks like a duplicate. The total on the manager’s screen still looks right.

[Try the repair desk](https://research.celary.eu/ai-inbox) · [Run the test offline](ai-at-work/) · [Read the one-page implementation brief](https://research.celary.eu/Inbox-pilot-brief.pdf)

I’m open to remote AI implementation and operations roles. For a paid pilot, we can start with one inbox or one handover, compare time and errors, and leave the team a test it can run again. [See the two pilots](https://research.celary.eu/ai#pilot) or [message me on LinkedIn](https://www.linkedin.com/in/mcelary/).

## Four decisions from my research

These are questions I’ve worked on in historical research, demo trading and paper tests. The charts use fictional examples so you can reproduce the reasoning offline.

### [Does waiting for a fill pay?](research/market-studies/entry-replay.md)

Entry timing · Fictional example · 16 attempts · Immediate vs delayed · Cumulative net by attempt · units

<picture>
  <source media="(max-width: 559px)" srcset="research/market-studies/figures/entry-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="research/market-studies/figures/entry-primary-medium.svg">
  <img alt="Fictional example. After 16 opportunities, waiting ends at +7 units and immediate market orders at −4." src="research/market-studies/figures/entry-primary-wide.svg">
</picture>

I wanted a better price. The replay finished ahead for a different reason. The losses it skipped outweighed the gains it missed. I kept my original entry method.

[Read the calculation](research/market-studies/entry-replay.md) · [Change which orders fill](https://research.celary.eu/entry-replay#misses)

### [Does a better score pick better trades?](research/market-studies/trade-ranking.md)

Model scores · Fictional example · 12 trades · Two lists of six · Net units per 1,000 filled

<picture>
  <source media="(max-width: 559px)" srcset="research/market-studies/figures/ranking-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="research/market-studies/figures/ranking-primary-medium.svg">
  <img alt="Fictional example. The model loses 1.833 units per 1,000. The technical ranking loses 0.667." src="research/market-studies/figures/ranking-primary-wide.svg">
</picture>

In this example the model picks four winners out of six. The technical ranking picks three. Both lists lose money. Two changed picks explain the entire gap.

### [Should the whole market agree?](research/market-studies/market-agreement.md)

The same rule avoided losses in one period and missed gains in the next. Retire the agreement filter. *Fictional example · 40 chances*.

### [When is an early exit worth it?](research/market-studies/early-exits.md)

Holding and closing early had the same win count. Only one came out ahead. Keep both active exits out of demo. *Fictional example · 10 calls*.

[Reproduce the charts](research/market-studies/README.md) · [Explore the studies](https://research.celary.eu/studies) · [Work with me](https://research.celary.eu/work)

## What I research

| Research area | Question I want to answer |
| --- | --- |
| Systematic trading | Which entry and exit rules actually improve results? |
| Quantitative scoring | Can we rank opportunities before taking a trade? |
| Market conditions | Which strategies work in which environments? |
| Applied AI | How can AI agents accelerate research without sacrificing evidence? |

## Explore the public labs

| Lab | What you can try |
| --- | --- |
| [Execution Lab](https://github.com/oinkfarm/execution-lab) | Replay a fill and see how a position ledger can double-count it. |
| [Account Lab](https://github.com/oinkfarm/account-lab) | Test trading costs against fictional account data. |
| [Liquidity Scan](https://github.com/oinkfarm/liquidity-scan) | Inspect public order-book depth. |
| [Research examples](https://github.com/oinkfarm/oinkfarm/tree/main/research) | Run reproducible Python and JavaScript checks. |

## Selected research and experiments

The examples below illustrate the testing process. Fictional data and backtests are not live returns.

### The trade you add by banning an entry

I moved the opening time to 09:00. Deleting the early trade made the result look **3 units better**. Replaying the same fictional morning made it **2 worse**. A trade that had never made it into the original log took the free slot.

[Try the replay](https://research.celary.eu/trading-hours#experiment) · [Make the totals agree](https://research.celary.eu/trading-hours?b=0#experiment) · [Test an engine in Python](https://github.com/oinkfarm/oinkfarm/blob/main/research/trading_hours.py) · [See the failing shortcut](https://github.com/oinkfarm/oinkfarm/blob/main/research/test_trading_hours.py)

With the second trade set to zero, both reports show the same net and the same improvement. One log is empty. The other contains a trade. That’s why my first test compares the trade IDs.

### The empty shortlist

A backtest earns 18 on Monday morning, loses 12 that afternoon and earns 4 on Tuesday. Take out its best day and it keeps 4. Take out its best trade and it loses 8.

[Change the checks](https://research.celary.eu/shortlist) · [Run the Python example](https://github.com/oinkfarm/oinkfarm/blob/main/research/shortlist.py) · [Inspect the tests](https://github.com/oinkfarm/oinkfarm/blob/main/research/test_shortlist.py)

The example is fictional. In the historical review behind it, every rule that survived both subtractions across markets had a simulated order bigger than a whole minute’s reported volume.

### Six more research checks you can run

Two demo accounts owed the same funding payment. The debits posted minutes apart. What looked like a difference in execution could disappear without a trade.

[Move the funding clock](https://research.celary.eu/research) · [Remove slippage](https://research.celary.eu/research-fees) · [Reveal open losses](https://research.celary.eu/research-drawdown) · [Change a filter](https://research.celary.eu/research-filters) · [Size an order](https://research.celary.eu/research-depth) · [Explain a missed trade](https://research.celary.eu/research-misses)

[Read the models and run the Python cross-check](https://github.com/oinkfarm/oinkfarm/tree/main/research). All 69 settings use fictional inputs. The examples show what I checked and where the evidence runs out.

### Try a failure case

| Question | Experiment | Inspect the work |
| --- | --- | --- |
| Can a filter pick the weaker trade every time and still come out ahead? | [Change the six trades in Filter Lab](https://research.celary.eu/filter-lab) | [Read the calculation](https://research.celary.eu/entry-filter) |
| What if a fill arrives after you reconstructed the order? | [Step through Execution Lab](https://oinkfarm.github.io/execution-lab/) | [Source and tests](https://github.com/oinkfarm/execution-lab) |
| What if costs double while every fill stays the same? | [Stress a fictional account](https://oinkfarm.github.io/account-lab/) | [Source and tests](https://github.com/oinkfarm/account-lab) |
| How far does the visible book go at a given size? | [Try Liquidity Scan](https://github.com/oinkfarm/liquidity-scan#try-it) | [Read the Python](https://github.com/oinkfarm/liquidity-scan/blob/main/scan.py) |

The browser examples use synthetic data. Filter Lab also works as a standalone offline file. Liquidity Scan reads public order books without account credentials.

### Incident notes

- [One fill, two records](https://research.celary.eu/one-fill) explains how a ledger doubled a position even though every execution ID was unique.
- [The stock split that broke a backtest](https://research.celary.eu/stock-split) follows three unexpected entry prices back to an eight-for-one split.

## Let's connect

My business background spans investing, real estate and business development. I’m interested in remote roles and consulting projects in systematic trading, financial markets and AI operations. A sentence about the decision you’re trying to make is enough. Please leave customer data out.

[Message me on LinkedIn](https://www.linkedin.com/in/mcelary/) · [X](https://x.com/TraderMxx)
