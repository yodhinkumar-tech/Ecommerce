# Finding format and ranking definitions

Used by every ecom specialist skill. Keep the field names.

**In the report** the reader sees: observed, evidence, problem and mechanism, fix, needs, ratings and test. Put id, tag, metric, blocks, not_verified and owner_question in one short table at the end. Do not print both in full.

| Field | What to write |
|---|---|
| id | Area letter and number, such as S1 store, D1 demand, M1 marketplace, R1 retention, L1 local rules, P1 profit, C1 context |
| page_or_asset | Exact address, post, listing or document |
| seen_on | Date, device or reader used, and market or currency shown |
| observed | What is there. Facts only |
| evidence | Quoted text (short), screenshot name, or owner file and cell |
| tag | See tags below |
| problem | Why this matters to this customer or this business |
| mechanism | How it changes money |
| metric | Contribution, conversion, order value, returns, repeat rate, cost per new customer, cash days, or legal exposure |
| fix | What changes and where, specific enough to brief someone |
| needs | What must be true for the fix to pay |
| contribution, reach, confidence, effort, cash | Ratings below |
| blocks | Finding or missing figure that must come first |
| not_verified | What you could not see |
| owner_question | The one question that would settle it |
| decide_by | Date, only if waiting removes the choice |
| test | How to check it worked, or "no test needed: fault, legal or factual fix" |

Specialists fill every field except the final rank.

## Tags
- **Owner data:** export, invoice or statement supplied by the business.
- **Our observation:** seen directly on a dated page.
- **Official:** law, regulator or platform fee page, with its date.
- **Research:** independent study or experiment. Name the market and year.
- **Vendor or platform claim:** the source sells something related.
- **Practitioner opinion** or **Commenter:** one person's view.
- **Inference:** our reasoning. Name the facts it rests on.

A finding from `ecom-cro-audit` keeps its own tags. Treat "Creator test" and "Creator opinion" as Practitioner opinion when ranking.

## Ratings

**Contribution** (effect on profit after product, delivery, fees, returns and marketing)
First choose the type:
- *Money per order* (price, discount, fee, delivery, returns): work it out line by line and use the cut-offs below.
- *Number of orders* (checkout, information, trust, search): you cannot size this from outside, so rate it Unknown. Two exceptions: with owner funnel data, use the cut-offs below; for a fault that stops purchase, rate it High.

Add the basis in brackets: (owner), (visible prices), (assumed costs) or (order numbers). If two apply, show the weaker. If one row mixes strong and weak evidence, rate the weaker part. High with assumed costs is allowed only if the low and high cases give the same decision. Write the basis in the table, because an assumed High is weaker than an owner High.

- High: stops a loss on orders now being sold, or changes contribution on the main product or channel by about 5% of price or more.
- Medium: about 1% to 5% of price on the main product or channel, or 5% or more on a smaller one.
- Low: less than that.
- Unknown: no basis to size it, including most fixes to information, trust or search. State the figure needed. In the sort, Unknown sits below High and Medium and above Low. If most of the list is Unknown, say that the order is provisional and ask for the one figure that would settle the most rows.
These cut-offs are working rules, not research findings.

**Reach**
- Wide: most orders or the main channel. Part: one main segment, product or channel. Narrow: the rest.

**Confidence**
- A: owner data, or a plain fault anyone can see by opening the page, such as two policies that disagree or a sum that is wrong.
- B: direct observation plus an official source, independent research from a similar setting, or arithmetic using only displayed prices and rules.
- C: direct observation plus general benchmark, vendor claim or practitioner opinion.
- D: inference without direct support. Goes to "Find out first".

**Effort** S: about a week for one person. M: about a month. L: longer or several teams.

**Cash** Frees, Neutral or Needs.

## Order
Sort by contribution, then reach, then confidence, then effort (smaller first), then cash (Frees first). If two rows still tie, put the reversible one first. Show the ratings so the reader can disagree.
