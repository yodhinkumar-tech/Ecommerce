# E-commerce evaluation skills (drafts)

Eight draft Claude skills for evaluating an online store or marketplace seller. They rank fixes by profit left after costs, not by conversion alone, and they say what cannot be known from outside a business.

**Status: drafts.** They are not installed or approved for use yet. They sit in `skill-drafts/`, which Claude does not load automatically.

## The skills

| Skill | What it does |
|---|---|
| `ecom-evaluate` | Leads the work. Calls the others in order and returns one ranked plan |
| `ecom-context-brief` | Works out the audience, alternatives, positioning, stage and objective |
| `ecom-profit-model` | Calculates profit for each order, break-even points and stock cash |
| `ecom-demand-audit` | Reviews social content, creators, ads and search |
| `ecom-marketplace-audit` | Reviews TikTok Shop, Shopee, Lazada and Amazon, including fees |
| `ecom-retention-audit` | Reviews repeat orders, messages, delivery, returns and service |
| `ecom-mysg-check` | Checks payments, delivery, dates and rules for Malaysia and Singapore |
| `ecom-expert-intel` | Collects and grades what e-commerce practitioners teach in public |

`ecom-evaluate` needs `ecom-context-brief` and `ecom-profit-model`. It also refers to two skills that are not in this repository: `ecom-cro-audit` for store pages and `competitor-profiling` for named rivals. If they are missing, it uses lighter checks and says so.

## Try the profit calculator

```bash
python3 skill-drafts/ecom-profit-model/files/profit.py order skill-drafts/ecom-profit-model/files/example-malaysia-top.json
```

The example costs are assumptions, not figures from a real business.

## Limits

- Fees, laws and dates were read on 25 and 26 December 2026. Check the official source before relying on them. Nothing here is legal or tax advice.
- Evidence files mark whether each source was opened or only seen as a search extract.
- Practitioner results are self-reported, and many of those people sell the service they recommend.
- Some rules were added after the last test and have not been tested again.
