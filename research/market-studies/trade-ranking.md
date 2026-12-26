# Does a better score pick better trades?

Model scores · Fictional example · 12 trades · Two lists of six

I gave a model and a technical ranking the same number of places. The model was better at putting winners first. A single large winner can still make the other list worth more.

[Open the interactive study](https://research.celary.eu/trade-ranking)

## Net units per 1,000 filled

<picture>
  <source media="(max-width: 559px)" srcset="figures/ranking-primary-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/ranking-primary-medium.svg">
  <img alt="Fictional example. The model loses 1.833 units per 1,000. The technical ranking loses 0.667." src="figures/ranking-primary-wide.svg">
</picture>

The model picks four winners out of six. The technical ranking picks three. Both lists lose, and the model loses more.

**My decision.** Keep the technical ranking as my benchmark. I’ll give a new score credit for the money its different choices would have made after costs. Getting the order of winners and losers right is only part of that question.

## Six picks each · fictional units

| Measure | Model | Technical |
| --- | ---: | ---: |
| Places | 6 | 6 |
| Winners | 4 | 3 |
| Net units | −11.00 | −4.00 |
| Per 1,000 filled | −1.833 | −0.667 |
| Per opportunity | −0.917 | −0.333 |

Each list enters 6,000 units across six trades. Net per 1,000 divides the total by six. Net per opportunity divides it by 12, including the trades each ranking passes up.

## Only two picks mattered.

The four trades both lists keep lose 14 units together. The model adds two small wins. The technical list adds a large win and a small loss. That one large win outweighs the extra loss.

| Net units | Model | Technical |
| --- | ---: | ---: |
| Shared four | −14 | −14 |
| First change | +2 | +12 |
| Second change | +1 | −2 |
| Total | −11 | −4 |

### How much of the list changed?

<picture>
  <source media="(max-width: 559px)" srcset="figures/ranking-accounting-phone.svg">
  <img alt="Each list contains six of the twelve trades. Only two places per list differ. Percentages use all twelve as the denominator." src="figures/ranking-accounting-wide.svg">
</picture>

Each list contains six of the twelve trades. Only two places per list differ. Percentages use all twelve as the denominator.

## Per opportunity · Net units per eligible trade

<picture>
  <source media="(max-width: 559px)" srcset="figures/ranking-alternate-phone.svg">
  <source media="(max-width: 899px)" srcset="figures/ranking-alternate-medium.svg">
  <img alt="Across all 12 chances the model loses 0.917 units per chance. The technical ranking loses 0.333." src="figures/ranking-alternate-wide.svg">
</picture>

With the six unselected trades counted as zero, the model loses 0.917 units per chance. The technical ranking loses 0.333.

### All six-trade lists · per 1,000

<picture>
  <source media="(max-width: 559px)" srcset="figures/ranking-range-phone.svg">
  <img alt="There are 924 ways to pick six trades from twelve. The dot shows the model’s result. The middle 95% of all lists run from −4.00 to +3.33 units per 1,000." src="figures/ranking-range-wide.svg">
</picture>

There are 924 ways to pick six trades from twelve. The dot shows the model’s result. The middle 95% of all lists run from −4.00 to +3.33 units per 1,000.

Of the 924 lists, 256 did as badly as the model or worse. These are all possible selections from the fictional pool. The range describes the pool, so it cannot tell me whether the scores will work on new trades.

## How I tested it

In the original retrospective test I used demo trades for which both scores were available at decision time. I kept equal capacity and split ties at the cutoff. Here I use simple ranks with no ties so you can trace the two trades that change.

A question from my retrospective ranking work. These are two shortlists drawn from the same 12 invented trades. They share four choices.

### Limits

The two lists overlap. They were never traded as independent portfolios. Trades with a missing score could change the answer. The illustration uses a fixed entry size and has no separate portfolio drawdown.

These invented figures illustrate the decision. They show no live returns.

### A separate example

[Change the shortlist](https://research.celary.eu/entry-filter#experiment) · Try a separate six-trade experiment with only two places.

[All four studies](README.md) · [Check the numbers](verify.py) · [Study data](examples.json)
