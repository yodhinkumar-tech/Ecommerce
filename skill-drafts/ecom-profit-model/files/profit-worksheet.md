# Profit worksheet

## Inputs for one order

| Line | Note |
|---|---|
| Price paid | After the seller's discount |
| Delivery paid by buyer | Adds to income. Some platforms charge fees on it |
| Sales tax inside the price | Only if the seller must hand it over |
| Product | Landed cost with import duty |
| Packing, fulfilment, seller-paid delivery | Per order |
| Returns allowance | Return rate x (both delivery legs + handling + value lost on resale + fees not refunded) |
| Percentage fees | List each one and the amount it is charged on |
| Fixed fee | Per order |
| Affiliate commission, ads | Usually a share of price |

A missing line is not zero. Write "unknown", then use a low and a high case.

## Formulas

- **Contribution before marketing** = price + buyer delivery - tax - product - packing - fulfilment - seller delivery - returns allowance - all platform and payment fees.
- **Contribution after marketing** = contribution before marketing - affiliate cost - ad cost.
- **Extra orders needed after a change** = old contribution / new contribution - 1.
- **Orders you can lose after a change** = 1 - old contribution / new contribution.
- **Break-even ad return** = (price + buyer delivery) / (contribution before marketing - affiliate cost). If the platform reports return without delivery income, leave delivery out of the top line and say so.
- **Shipping policy total** = orders x (order value x margin + delivery income - delivery cost - fulfilment). Compare totals, not order values.
- **Payback in months** = cost to win a customer / monthly contribution per customer.
- **Cash cycle in days** = days of stock + days to be paid - days to pay suppliers.
- **Weeks of cover** = stock units / average weekly units sold at full price.

Always work out contribution again at the new price. The common shortcut, discount / (margin - discount), is wrong when any fee is a percentage of price, because the fee falls with the price.

## Worked example 1: discount with a percentage fee
Price 100, product 40, platform fee 20% of price. Offer: 20% off.

| | Now | With 20% off |
|---|---|---|
| Price | 100 | 80 |
| Product | 40 | 40 |
| Fee at 20% | 20 | 16 |
| Contribution | **40** | **24** |

Extra orders needed: 40 / 24 - 1 = **66.7%**. The shortcut would say 100%.
Check: 100 orders x 40 = 4,000 and 166.7 orders x 24 = 4,000.

## Worked example 2: the best option changes
Both packs sell at 100 with no fees.

| Case | Pack A cost | Pack A earns | Pack B cost | Pack B earns | Better |
|---|---|---|---|---|---|
| Low | 40 | 60 | 30 | 70 | B |
| High | 60 | 40 | 75 | 25 | A |

Both packs make money in both cases, yet the better one changes. The answer is "get the supplier's cost first", not a winner. If costs can move separately, also compare one option's best case with the other's worst.

## Worked example 3: voucher programme on TikTok Shop Malaysia
Women's top at RM100. Fees from the December 2026 snapshot. Costs are assumed: product 35, packing 2, delivery 4, returns 3, affiliate 10%, ads 10%.

| | No programme | With programme |
|---|---|---|
| Commission | 14.91 | 12.74 |
| Programme fee | 0 | 4.86 |
| Transaction fee | 3.78 | 3.78 |
| Fixed fee | 0.54 | 0.54 |
| Costs | 44.00 | 44.00 |
| Before marketing | **36.77** | **34.08** |
| Affiliate and ads | 20.00 | 20.00 |
| After marketing | **16.77** | **14.08** |

The programme pays only if it brings at least 16.77 / 14.08 - 1 = **19.1%** more orders.
