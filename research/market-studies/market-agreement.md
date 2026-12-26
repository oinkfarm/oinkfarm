# Should the whole market agree?

Peer comparison · Fictional example · 40 chances · Two five-day weeks

When the rest of the market disagrees with a trade, I’m tempted to pass. My test was whether agreement helped more than simply taking fewer trades.

[Open the interactive study](https://research.celary.eu/market-agreement)

## Net units per 1,000 filled

<picture>
  <source media="(max-width: 559px)" srcset="figures/breadth-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/breadth-primary-medium.svg">
  <img alt="Fictional weeks. The filter earns 1.80 versus 1.00 per 1,000, then loses 1.20 as the matched comparison earns 0.50." src="figures/breadth-primary-wide.svg">
</picture>

The peer filter beats the average pair in the first week. A week later, the average pair still makes money while the filter loses it.

**My decision.** Retire the agreement filter. I couldn’t make a case for adding this condition. Once the comparison took just as few trades, the filter’s advantage changed direction in the second period.

## Equal daily counts · fictional units

| Measure | Week 1 | Week 2 |
| --- | ---: | ---: |
| Opportunities | 20 | 20 |
| Taken per rule | 10 | 10 |
| Peers per 1,000 | +1.80 | −1.20 |
| Match per 1,000 | +1.00 | +0.50 |
| Peers per chance | +0.90 | −0.60 |
| Match per chance | +0.50 | +0.25 |

Peers takes the two trades with stronger agreement. Match averages all six possible pairs each day. Both use 1,000 units per entry. Per chance divides the weekly net by all 20 opportunities.

## Could one bad day explain it?

Take out any one day in week two. The filter still trails by at least 10.5 units. That makes blaming a single bad day a poor explanation.

| Net units | Week 1 | Week 2 |
| --- | ---: | ---: |
| Peers | +18 | −12 |
| Daily match | +10 | +5 |
| Difference | +8 | −17 |
| Drop one day¹ | +2.5 | −10.5 |

## Per opportunity · Net units per opportunity

<picture>
  <source media="(max-width: 559px)" srcset="figures/breadth-alternate-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/breadth-alternate-medium.svg">
  <img alt="The filter earns 0.90 units per opportunity then loses 0.60. The matched average earns 0.50 then 0.25." src="figures/breadth-alternate-wide.svg">
</picture>

Include the two skipped trades each day at zero. The first week earns 0.90 units per chance with the filter. The next week loses 0.60.

¹ This is the difference closest to zero after removing a day from both sides. All five omissions in week one favor the filter. All five in week two favor the comparison.

## How I tested it

In my research I compared the direction of related markets before entry. I matched the number of trades chosen each day and allowed for fees, slippage and funding. I checked the conclusion again after removing each date in turn.

I tested the rule on two stretches of market history. This example compresses the idea into two invented weeks. Every day offers four trades and two places.

### Limits

I had already studied both historical periods. In the weaker one a loss limit would have halted the filter. Following every trade helps explain the reversal, but a trader respecting that stop would have a shorter history.

These invented figures illustrate the decision. They show no live returns.

### A separate example

[Change a filter](https://research.celary.eu/research-filters) · See how a different benchmark can change the conclusion.

[All four studies](README.md) · [Check the numbers](verify.py) · [Study data](examples.json)
