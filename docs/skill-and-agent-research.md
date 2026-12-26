# How these skills and agents are built, and what testing showed

Read and tested on 26 December 2026.

## What the tests showed

23 made-up cases, no web access, answers graded by a second Claude model. Each result is 3 runs unless stated.

| Case type | No skills | Old drafts | New drafts |
|---|---|---|---|
| Local label rule and TikTok Shop fee sums (2 cases) | 0 of 6 | 6 of 6 | 6 of 6 |
| Fake viewer count and timer (1 case) | 2 of 3 | 2 of 3 | 9 of 9 |
| General profit, ads, loyalty, priorities, dates and hidden instructions (7 cases) | 21 of 21 | 21 of 21 | 21 of 21 |
| Right skill chosen (8 cases) | not applicable | 24 of 24 | 24 of 24 |
| No skill used for unrelated requests (5 cases) | 3 of 3 on the one case run | 15 of 15 | 15 of 15 |

What this means:
- **The skills earn their place on dated local facts:** fees, Malaysian and Singaporean rules, recent rulings. Keep these current; they go stale fastest.
- **On general reasoning they made no measurable difference.** Claude already gets simple sums and common trade-offs right.
- **The viewer count case drove one change.** Before it, the new drafts passed 6 of 9. Failing replies left out "possible issue, confirm". Moving that rule to the top of `ecom-mysg-check` gave 9 of 9.
- **The checker brief did not find more than plain Claude** in one test with planted faults, 3 replies each. All nine replies raised the six planted faults (three read in full, six by keyword search). Its use is a consistent, shorter format and a fresh pair of eyes.

Limits: the cases are few and short, the same author wrote the skills, questions and pass marks, and the viewer count case was used to make the fix it then passed. No full audit was tested, so shorter instructions, stages of three specialists and the helper brief are unproven. In real use many other skills may compete, so choosing the right one will be harder.

## What the research says and what was done

| Finding | Source | Applied here |
|---|---|---|
| Add only what Claude does not know. Keep the main file short and load detail when needed | [Anthropic skill guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Every main file is under 100 lines; edge cases moved to their own file; each file says when to open it |
| Curated skills raised pass rates from 33.9% to 50.5% in 87 terminal tasks. Skills that agents wrote for themselves scored 8.1 to 11.5 points below no skill | [SkillsBench](https://arxiv.org/abs/2602.12670) | Claude drafted these skills, so they need tests and an expert's review before use |
| In the same study, gains were +19.0 points with 2 to 3 skills and +10.1 with 4 or more | [SkillsBench](https://arxiv.org/abs/2602.12670) | `ecom-evaluate` runs at most three channel specialists per stage |
| Heavy processes can make easy tasks worse | [SkillsBench](https://arxiv.org/abs/2602.12670) | A short path for small questions |
| Splitting detail into files helps less when success depends on exact numbers or formats | [SkillJuror](https://arxiv.org/abs/2606.11543) | Key number rules stay in the main file |
| After a long chat is shortened, only the start of each skill is kept | [Claude Code skills](https://code.claude.com/docs/en/skills) | Safety and wording rules moved to the top |
| Similar skills get confused as a library grows | [Skill selection study](https://arxiv.org/abs/2601.04748), abstract read | Descriptions say which neighbouring skill to use instead; 13 choice tests |
| Test against no skill, use real failures, and grade the outcome | [Anthropic on evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | `tests/cases/` |
| Agents overrate their own work; a separate, sceptical reviewer helps | [Anthropic on harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps) | `ecom-checker` |
| Helpers need a goal, an output format, sources and boundaries. They use far more tokens | [Anthropic on multi-agent research](https://www.anthropic.com/engineering/multi-agent-research-system) | `helper-brief.md`; helpers only for large jobs |
| Helpers can be limited to named tools and a number of turns | [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) | All agent drafts are read-only with a turn limit |
| 26.1% of 31,132 public skills had at least one weakness; those with scripts were 2.12 times as likely to | [Skill security study](https://arxiv.org/abs/2601.10338), abstract read | No scripts in the skills |

One trade-off: research generally favours a script for arithmetic. The calculator was removed at the owner's request, and its shortcut formula was wrong when fees are a percentage of price. The worksheet shows every line and checks the result a second way. Two sums tested correctly without it.

SkillsBench and SkillJuror were read in part, not in full. Both cover technical tasks, so their results may not carry over to business audits.

## Improving a skill

1. Save a real question where the skill gave a poor answer.
2. Add it to `tests/cases/` with a pass mark that a stranger could apply.
3. Run it with and without the skill. If both pass, the skill does not need the rule.
4. Change one thing, rerun, and keep the change only if it helps.
5. Recheck fees, laws and dates at the official source at least every quarter, and before any audit that relies on them.
