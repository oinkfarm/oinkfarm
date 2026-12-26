# When is an early exit worth it?

Paper comparison · Fictional example · 10 calls · Two cost levels

Taking profit early felt safer. Then I counted the winners. Closing early and holding had the same win count, but one method lost money. I wanted to know what I had given up.

[Open the interactive study](https://research.celary.eu/early-exits)

## Net units per call

<picture>
  <source media="(max-width: 559px)" srcset="figures/exits-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/exits-primary-medium.svg">
  <img alt="Fictional example. At base cost, holding earns 0.30 per call and early exit loses 0.05. Both passive methods stay ahead under stress." src="figures/exits-primary-wide.svg">
</picture>

Holding earns 0.30 units per call. Early exit loses 0.05. Under the higher cost assumption, the order of the four methods stays the same.

**My decision.** Keep both active exits out of demo. I’d consider giving up some upside for a smaller loss while a position is open. I first need an honest price for that protection. Counting winning trades didn’t give me one.

## Total net · 10 fictional calls

| Policy | Base | Stress |
| --- | ---: | ---: |
| Hold | +3.00 | +2.50 |
| TWAP | +2.50 | +2.00 |
| Early exit | −0.50 | −1.00 |
| Re-entry | −0.60 | −1.10 |

The chart divides total net by ten calls. I use per call because buying and selling again changes turnover. Counting both sides as entry value would make the active methods look artificially cheap.

## What did the biggest winner cost?

On the first call I get 2.50 units by holding and only 0.14 by closing early. That one call accounts for 2.36 of the 3.50 units I gave up. Both rules record a win.

| Base units | Hold | Early |
| --- | ---: | ---: |
| First call | +2.50 | +0.14 |
| Other nine | +0.50 | −0.64 |
| All ten | +3.00 | −0.50 |

## Win count · Profitable calls out of 10

<picture>
  <source media="(max-width: 559px)" srcset="figures/exits-alternate-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/exits-alternate-medium.svg">
  <img alt="Six of ten calls win for holding and early exit at base cost. Five win for both under stress." src="figures/exits-alternate-wide.svg">
</picture>

Holding, splitting the entry and closing early each win six times. Charge an extra 0.05 per call and every method wins five times.

Remove that winner and the comparison still favors holding, by 1.14 units. Repricing the same ten calls with extra costs tests an assumption. It gives no additional independent observations.

## How I tested it

I compared holding the original fills with splitting the entry over time at a fixed budget, known as TWAP. I also modeled an early exit and a version that allowed re-entry. I priced all four choices on the same calls.

A question from a paper exit study. The chart uses ten invented calls with the same budget for each method. Stress adds a cost of 0.05 units per call to those same ten outcomes.

### Limits

A quote in a snapshot cannot prove a fill. Separate paper calls also leave out the funding and capacity problems of running them in one account. The ten outcomes here give final payoffs only, so they cannot measure losses while trades were open.

These invented figures illustrate the decision. They show no live returns.

### A separate example

[See the open loss](https://research.celary.eu/research-drawdown) · Try a separate example where looking only at closed trades hides the worst drawdown.

[All four studies](README.md) · [Check the numbers](verify.py) · [Study data](examples.json)
