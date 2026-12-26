# E-commerce evaluation skills (drafts)

Eight draft Claude skills for evaluating an online store or marketplace seller. They rank fixes by profit left after costs, not by conversion alone, and they say what cannot be known from outside a business.

**Status: drafts.** They are not installed or approved for use yet. They sit in `skill-drafts/`, which Claude does not load automatically.

## The skills

| Skill | What it does |
|---|---|
| `ecom-evaluate` | Leads the work. Calls the others in order and returns one ranked plan |
| `ecom-context-brief` | Works out the audience, alternatives, positioning, stage and objective |
| `ecom-profit-model` | Sets out profit for each order, break-even points and stock cash, with every line shown |
| `ecom-demand-audit` | Reviews social content, creators, ads and search |
| `ecom-marketplace-audit` | Reviews TikTok Shop, Shopee, Lazada and Amazon, including fees |
| `ecom-retention-audit` | Reviews repeat orders, messages, delivery, returns and service |
| `ecom-mysg-check` | Checks payments, delivery, dates and rules for Malaysia and Singapore |
| `ecom-expert-intel` | Collects and grades what e-commerce practitioners teach in public |

`ecom-evaluate` needs `ecom-context-brief` and `ecom-profit-model`. It also refers to two skills that are not in this repository: `ecom-cro-audit` for store pages and `competitor-profiling` for named rivals. If they are missing, it uses lighter checks and says so.

## Draft agents

`agent-drafts/` holds three optional helpers for Claude Code. They can read files and public pages. They cannot run commands, change files or start other agents.

| Agent | What it does |
|---|---|
| `ecom-checker` | Tries to break a finished audit before the owner sees it |
| `ecom-channel-helper` | Audits one channel in a large evaluation |
| `ecom-expert-collector` | Collects public teaching for `ecom-expert-intel` |

The skills work without them, using the brief files in `skill-drafts/`.

## Run the tests

You need Claude Code. The tests use a temporary copy, install nothing, and count against your Claude plan.

```bash
tests/run.sh
```

To run one test, give its folder name from `tests/cases/`:

```bash
tests/run.sh viewer-counter-code
```

Results and the research behind the design are in [docs/skill-and-agent-research.md](docs/skill-and-agent-research.md).

## Limits

- Fees, laws and dates were read on 25 and 26 December 2026. Check the official source before relying on them. Nothing here is legal or tax advice.
- Seven of the eight evidence files mark whether each source was opened or only seen as a search extract. The one in `ecom-expert-intel` does not.
- Practitioner results are self-reported, and many of those people sell the service they recommend.
- The tests use short made-up questions with no web access. A full audit of a real business has not been retested since the December 2026 rewrite.
