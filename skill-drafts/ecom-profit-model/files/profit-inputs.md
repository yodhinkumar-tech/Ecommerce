# Inputs and formulas

## Order file
`{"channels": [ {...}, {...} ]}`. The first channel is the baseline for comparison.

| Field | Required | Meaning |
|---|---|---|
| name | no | Label |
| price | yes | Price paid after seller discount |
| shipping_paid_by_buyer | no | Added to income |
| fees_also_on_shipping | no | List of names from fee_rates that are also charged on delivery paid by the buyer, such as card fees and the US TikTok Shop fee |
| sales_tax_in_price | no | Tax inside the price that must be handed over, as an amount |
| product | yes | Landed cost including import duty |
| packaging, fulfilment, shipping_paid_by_seller, returns_allowance | no | Amounts per order |
| fee_rates | yes | Percentage fees as shares, for example `{"commission": 0.1491}`. Use `{}` if none |
| fixed_fees | no | Flat fee per order |
| affiliate_rate, ads_rate | no | Shares of price |
| assumed | no | List of inputs that are guesses |

Fields left out count as zero and the result lists them under `not_supplied_treated_as_zero`. Read that list before trusting the number.

## Shipping policy file
`{"policies": [{"name","orders","aov","margin","shipping_income","shipping_cost","fulfilment"}]}`. Margin is before shipping and fulfilment.

## Formulas
- Contribution before marketing = price + shipping income - tax - product - packing - fulfilment - seller shipping - returns allowance - platform and payment fees.
- Break-even ad return = price / (contribution before marketing - affiliate cost).
- Extra units for a discount = discount / (margin - discount), both as shares of the original price.
- Units you can lose after a price rise = rise / (margin + rise).
- Payback = acquisition cost / monthly contribution per customer.
- Cash conversion cycle = days of stock + days to be paid - days to pay suppliers.
- Weeks of cover = stock units / average weekly units sold at full price.

## Returns allowance
Return rate x (outbound shipping + return shipping + handling + value lost on resale + fees not refunded). Use returns by product when available.

## Low and high cases
Add `low` and `high` groups to a channel. Put only the fields that change in them. Use `low` for the cheaper cost case and `high` for the dearer one.

```json
{"channels": [{"name": "Single pack", "price": 38.9, "fee_rates": {"payment": 0.02},
  "low": {"product": 13.5, "shipping_paid_by_seller": 7},
  "high": {"product": 21, "shipping_paid_by_seller": 12}}]}
```

`decision_flips` lists options that make money in one case and lose it in the other. For those, find the missing cost before deciding. Break-even ad return divides everything the buyer paid, including delivery, by what is left before ads.
