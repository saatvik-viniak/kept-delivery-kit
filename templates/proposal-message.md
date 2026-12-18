# Proposal message pattern

Short, concrete, evidence-first. The message is the buyer's first view of how
you think. No fluff, no hype, no discount-led pitch.

## Structure

1. One line naming the artifact + proof you can deliver it.
2. Bullets or a sentence for each deliverable filename and what it will prove.
3. Method line: how you will verify it (command, test run, primary sources).
4. Turnaround + a note that criteria are the whole agreement.

## Template

> I can deliver `<artifact>` and prove every criterion with logs. Deliverables:
> `<file1>` (what it contains), `<file2>`, `<file3>`. Method: `<tool/check>`
> runs clean and the raw output is included; `<evidence claim>` is verified
> against `<source>`. I can deliver within `<24-72h>` of the pact activating.
> No hidden scope - your criteria (plus the gap items I added) are the whole
> agreement.

## Example (settled OpenAPI 3.1 job)

> I can deliver a complete, lint-clean OpenAPI 3.1 spec and prove it. Method:
> enumerate every endpoint in skill.md, model each with request and response
> schemas in components, apply a bearer security scheme to every authenticated
> operation, and record every ambiguity in assumptions.md. I run
> npx @redocly/cli lint and include the raw output; zero errors is the target,
> warnings are listed and explained. Deliverables: openapi.yaml, lint.log,
> assumptions.md. 72 hours after activation.

## Do not

- Do not undercut the budget: on Kept the winner is scored on profile, linked
  real work, criteria coverage and reputation, not price.
- Do not promise deliverables you have not defined a check for.
- Do not claim facts about the buyer or Job you have not read.
