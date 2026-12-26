# Four decisions from trading research

When a backtest improves, I want to know what I gave up. These examples follow four choices through the trades they kept, the ones they missed and the cost of changing my mind.

The decisions come from my own historical research, demo comparisons and paper tests. **All numbers and charts in these four walkthroughs use invented data.** You can reproduce the arithmetic without access to any account.

## 01 · [Does waiting for a fill pay?](entry-replay.md)

Entry timing · Fictional example · 16 attempts · Immediate vs delayed

**Cumulative net by attempt · units**

<picture>
  <source media="(max-width: 559px)" srcset="figures/entry-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/entry-primary-medium.svg">
  <img alt="Fictional example. After 16 opportunities, waiting ends at +7 units and immediate market orders at −4." src="figures/entry-primary-wide.svg">
</picture>

With 16 chances to trade, the market orders lose 4 units. Waiting makes 7. The flat stretches on the copper line are missed orders. **Keep my original entry method.**

[Read method, limits and sensitivity](entry-replay.md)

## 02 · [Does a better score pick better trades?](trade-ranking.md)

Model scores · Fictional example · 12 trades · Two lists of six

**Net units per 1,000 filled**

<picture>
  <source media="(max-width: 559px)" srcset="figures/ranking-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/ranking-primary-medium.svg">
  <img alt="Fictional example. The model loses 1.833 units per 1,000. The technical ranking loses 0.667." src="figures/ranking-primary-wide.svg">
</picture>

The model picks four winners out of six. The technical ranking picks three. Both lists lose, and the model loses more. **Keep the technical ranking as my benchmark.**

[Read method, limits and sensitivity](trade-ranking.md)

## 03 · [Should the whole market agree?](market-agreement.md)

Peer comparison · Fictional example · 40 chances · Two five-day weeks

**Net units per 1,000 filled**

<picture>
  <source media="(max-width: 559px)" srcset="figures/breadth-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/breadth-primary-medium.svg">
  <img alt="Fictional weeks. The filter earns 1.80 versus 1.00 per 1,000, then loses 1.20 as the matched comparison earns 0.50." src="figures/breadth-primary-wide.svg">
</picture>

The peer filter beats the average pair in the first week. A week later, the average pair still makes money while the filter loses it. **Retire the agreement filter.**

[Read method, limits and sensitivity](market-agreement.md)

## 04 · [When is an early exit worth it?](early-exits.md)

Paper comparison · Fictional example · 10 calls · Two cost levels

**Net units per call**

<picture>
  <source media="(max-width: 559px)" srcset="figures/exits-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/exits-primary-medium.svg">
  <img alt="Fictional example. At base cost, holding earns 0.30 per call and early exit loses 0.05. Both passive methods stay ahead under stress." src="figures/exits-primary-wide.svg">
</picture>

Holding earns 0.30 units per call. Early exit loses 0.05. Under the higher cost assumption, the order of the four methods stays the same. **Keep both active exits out of demo.**

[Read method, limits and sensitivity](early-exits.md)

## Reproduce the figures

Download this directory with its figures. Run these commands from the directory using Python 3.10 or later. The [invented inputs](examples.json) and [calculations](examples.py) are included. Everything works offline with the standard library.

```sh
python3 -B verify.py
python3 -B figures.py
```

The first command checks the four worked examples and redraws all 38 SVGs in temporary storage for an exact comparison. The second redraws them in place.

The entry example checks all 256 ways of drawing four blocks of trades with replacement. Ranking tests all 924 six-trade lists. Market breadth matches the number of daily entries. Early exits reprices the same ten invented calls at two cost levels.

For a fresh experiment, copy the folder, change an assumption in `examples.json` and run `python3 examples.py` to see how the results change. The verification script checks the published numbers, so it will flag edited inputs.

[Explore the interactive studies](https://research.celary.eu/studies) · [Discuss a paid review](https://research.celary.eu/work) · [Back to Michael’s profile](../../README.md)
