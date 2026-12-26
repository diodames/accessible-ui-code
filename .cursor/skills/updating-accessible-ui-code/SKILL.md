---
name: updating-accessible-ui-code
description: >-
  Updates the accessible-ui-code skill from new accessibility writing discovered
  through Kerning. Use when refreshing the accessibility skill, running the
  weekly Kerning a11y pass, classifying updates/candidates.json, or opening a
  review PR for skill rule changes. Never auto-merge.
disable-model-invocation: true
---

# Update accessible-ui-code from Kerning

Kerning is the discovery layer. This skill stays a compact WCAG 2.2 AA instruction set. Distill durable agent rules. Do not turn `SKILL.md` into a reading list.

Every skill-text change lands as a pull request for a human to merge. Never merge it yourself.

## Files

| File | Role |
| --- | --- |
| `scripts/collect_kerning_a11y.py` | Fetches Kerning JSON and writes unseen a11y candidates |
| `updates/candidates.json` | Latest collector output |
| `updates/seen.json` | Canonical URL ledger |
| `updates/watchlist.md` | Not-yet-actionable standards, support, and tools |
| `CHANGELOG.md` | Dated source URLs for skill edits |
| `SKILL.md` and reference files | The published accessibility skill |

Machine sources, in order:

1. `https://www.kerningdigest.com/api/digest`
2. `https://raw.githubusercontent.com/diodames/Kerning/data/digest.json`
3. `https://raw.githubusercontent.com/diodames/Kerning/data/pool.json`
4. `https://raw.githubusercontent.com/diodames/Kerning/data/days/index.json`

Do not use `https://www.kerningdigest.com/digest.md` as the machine source.

## Workflow

1. Run `python3 scripts/collect_kerning_a11y.py --since-days 21`.
2. Read `updates/candidates.json`. If `count` is 0, recheck `updates/watchlist.md` and stop. A week with no skill-file change is a successful week.
3. For each candidate, fetch the original article. Use Kerning's in-site reader only if the original URL fails.
4. Classify each item as `ignore`, `watch`, or `proposed`. Write the decision and a one-line reason to `updates/seen.json`.
5. Recheck watchlist items whose support or standard status may have changed.
6. Edit skill files only when a durable agent instruction should change.
7. Record skill edits in `CHANGELOG.md` with dates and source URLs.
8. Open a pull request. Do not merge it.

## Classification

- **ignore** — news, hiring, lawsuits, product launches, opinion with no code implication, or a confirmation of a rule the skill already states.
- **watch** — WCAG 3, unpublished EN 301 549 citations, limited browser/AT support, early datasets, WCAG gaps such as haptics.
- **proposed** — a durable instruction the skill is missing or currently gets wrong.

## Editorial rules

- Distill instructions. Do not paste article text, quotes, or reading lists into `SKILL.md`.
- Keep `SKILL.md` under 500 lines. Put extra detail in the existing reference files.
- Prefer WCAG 2.2, APG, HTML, and ARIA when an article disagrees with them.
- A practitioner post can add an anti-pattern, verification step, or library note. It cannot invent a new WCAG claim.
- Confirmations of existing rules update the ledger only.
- The skill remains WCAG 2.2 AA until the standard actually changes.
- Legal explainers can go on the watchlist. Do not turn the skill into legal advice.
- Never claim the skill is "up to date with WCAG" or "compliant."
- Do not add overlays, and do not weaken the never-claim-compliance rules.

## Pull request

The PR body must list:

- sources considered
- sources ignored, with reasons
- proposed rule diffs
- what was not changed

If skill text does not change, still commit ledger and watchlist updates when those files changed. Do not open an empty PR.

## After merge

Installed copies update with `npx skills update`. Do not edit `better-accessibility` or the Muriqui marketing page unless the public skill description changed.
