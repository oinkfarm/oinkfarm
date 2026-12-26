# Does waiting for a fill pay?

Entry timing · Fictional example · 16 attempts · Immediate vs delayed

I tried waiting for a better entry. The replay finished ahead. Then I compared only the orders that filled both ways. On those, waiting cost me money.

[Open the interactive study](https://research.celary.eu/entry-replay)

## Cumulative net by attempt · units

<picture>
  <source media="(max-width: 559px)" srcset="figures/entry-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/entry-primary-medium.svg">
  <img alt="Fictional example. After 16 opportunities, waiting ends at +7 units and immediate market orders at −4." src="figures/entry-primary-wide.svg">
</picture>

With 16 chances to trade, the market orders lose 4 units. Waiting makes 7. The flat stretches on the copper line are missed orders.

**My decision.** Keep my original entry method. I wanted better fills. What I found was a way to take fewer trades. Before I change how I enter, I want to know whether I could identify the bad trades when the order arrived.

## All 16 attempts · fictional units

| Measure | Market | Wait |
| --- | ---: | ---: |
| Entries filled | 16 | 12 |
| Wins | 8 | 7 |
| Net units | −4.00 | +7.00 |
| Per 1,000 filled | −0.250 | +0.583 |
| Per attempt | −0.250 | +0.438 |

Each filled entry uses 1,000 units. For the rate per 1,000 I divide net by the value actually filled and multiply by 1,000. For the rate per attempt I divide by the number of opportunities. A missed order earns zero.

## What paid for the extra 11 units?

The four orders I missed were worth −8, +4, −5 and −8. That saves 17 units. On each of the 12 remaining orders I pay 0.60 more for the fill and save 0.10 in fees. That costs 6.

| Change from market | Units |
| --- | ---: |
| Losses avoided | +21.00 |
| Profits missed | −4.00 |
| Worse prices | −7.20 |
| Fees saved | +1.20 |
| Net difference | +11.00 |

### Adding up the difference

<picture>
  <source media="(max-width: 559px)" srcset="figures/entry-accounting-phone.svg">
  <img alt="The first two steps measure which orders filled. The next two measure what execution cost on the orders both methods kept." src="figures/entry-accounting-wide.svg">
</picture>

The first two steps measure which orders filled. The next two measure what execution cost on the orders both methods kept.

## What if the misses filled?

The wait method starts at +7 units. Adding order 3 costs 8.5 units including the extra execution cost, which puts it at −1.5. If all four fill, waiting ends at −12 and the market orders still end at −4.

[Change which orders fill](https://research.celary.eu/entry-replay#misses)

## Omit attempt 7 · Cumulative net by attempt · units

<picture>
  <source media="(max-width: 559px)" srcset="figures/entry-alternate-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/entry-alternate-medium.svg">
  <img alt="Without the seventh entry, waiting ends at −1.5 units and market orders at −13. Both are below zero." src="figures/entry-alternate-wide.svg">
</picture>

Take away attempt 7, a winner for both. Waiting now loses 1.5 units while the market orders lose 13. Waiting still ranks first. Would I want to trade either version?

### Attempt 7 omitted · 15 opportunities

| Measure | Market | Wait |
| --- | ---: | ---: |
| Entries filled | 15 | 11 |
| Wins | 7 | 6 |
| Net units | −13.00 | −1.50 |
| Per 1,000 filled | −0.867 | −0.136 |
| Per attempt | −0.867 | −0.100 |

### Wait minus market · units

<picture>
  <source media="(max-width: 559px)" srcset="figures/entry-range-phone.svg">
  <img alt="The dot marks the 11-unit gap. The middle 95% of the resampled gaps run from −4 to +26." src="figures/entry-range-wide.svg">
</picture>

The dot marks the 11-unit gap. The middle 95% of the resampled gaps run from −4 to +26.

I split the example into four consecutive groups of four. I drew four groups with replacement in every possible order. Some of those 256 sequences favor market orders. This is a sensitivity check on invented data.

## How I tested it

In my research I start both versions with the same intended orders and exit decisions. I account for fees and funding on the size each one fills. Then I separate the effect of trading a different amount from the price paid on common size.

A question from my comparison of recorded demo orders with a historical replay. I rebuilt the arithmetic here using 16 invented opportunities.

### Limits

A quote cannot tell me where my order would have been in the queue. The original comparison was historical, and the difference was uncertain. This short example also leaves out partial fills and losses while positions are open.

These invented figures illustrate the decision. They show no live returns.

### A separate example

[Replay a skipped trade](https://research.celary.eu/trading-hours#experiment) · See how a skipped order can make room for a different trade.

[All four studies](README.md) · [Check the numbers](verify.py) · [Study data](examples.json)
