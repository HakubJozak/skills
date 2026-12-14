---
name: kickoff-feature
description: Use when Jakub asks to start, draft, implement or "kick off" a feature, round or slice of work in one of his projects (Kroužítko, Portal, Hub, rozapp, …), especially when the ask is short ("implement R4", "do the roster round", "use a workflow for X") and the usual process is implied rather than spelled out
---

# Kickoff feature

## Overview

Jakub's short asks carry a standing process. The build runs it end to end
without waiting for him: design with recommended picks, implement in
worktrees, review adversarially, click-test with personas, fix, log, report
with a review page he can overrule from. He is often away while it runs.

Core principle: **never block on a call you can recommend; never skip a
stage because the ask did not name it.**

## The kickoff brief

Fill every slot before spawning anything. A slot that does not apply gets
"n/a — why", not silence.

```
Round:      <name>  ledger docs/<ROUND>-LEDGER.md  plan docs/PLAN-<ROUND>.md (round-wide, one section per slice)
Scope:      slice <n>: <requirement ids> — out of scope: <ids left for a later slice>
Rulings:    <ids> run on the RECOMMENDED option; verdict page for overrides
Orchestration: Workflow (user opted in) | Agent fan-out | inline
Worktrees:  <repo>-worktrees/<slug> on <branch>, TEST_DB_SUFFIX=_<slug>, tmux WORKTREES, own port (check `ss -ltn`)
Agents:     design opus+frontend-design · implement opus · review opus · personas sonnet · mechanical haiku
Gate:       the repo CLAUDE.md's CI gate, run in the worktree, quoted in the report
Click test: personas <names> × goals, browser daemon :8977, round 2 after the fix wave
Delivery:   repo rule (Kroužítko: main, push after green · CloudKDM: PR, no test plan)
Docs:       plan + ledger log + CLAUDE.md doc map row; archive when the round closes
Report:     review page (presenting-designs-for-review) + ≤10-line reply + memory
```

## Stages

| # | stage | who | output |
|---|-------|-----|--------|
| 1 | Scout inline: ledger, repo CLAUDE.md doc map, the code the slice touches, DESIGN decisions | main loop | the brief above |
| 2 | Design: one designer per requirement, `frontend-design:frontend-design` invoked for any UI; a second, fresh opus critiques against the code; designer revises | opus | `docs/PLAN-<ROUND>.md` in the repo's plan format (rulings table, flow diagram, files, tasks with tests, copy keys, click-test goals) |
| 3 | Rulings: every open call gets options + recommended + why; the build runs the recommendation, marked provisional in the ledger | main loop | ledger "Open calls" + Log line |
| 4 | Implement: one worktree per independent task, tests first, no mocks, small conventional commits | opus | green task branches |
| 5 | Review loop: fresh reviewer gets the diff, not your conclusions → fix → re-review until no important finding | opus | findings table |
| 6 | Gate + merge per the repo rule; schema regenerated; dev server migrated, sidekiq restarted, tailwind rebuilt | main loop or one opus agent | merged tip |
| 7 | Persona click tests on the live dev app: COMMON brief + one brief per persona, in character, report format below | sonnet | `report-<persona>.md` |
| 8 | QA ruling: controller sorts findings (bug / taste / test-data drift) → opus fix wave → personas re-check round 2 | main loop + opus + sonnet | ledger F-items |
| 9 | Report: review page for verdicts, ledger log, memory update, short reply | main loop | link + reply |

## Persona click tests

- Headless browser daemon, driven with curl (`POST /<persona>/{goto,snapshot,click,fill,…}`);
  never the Playwright MCP or the desktop Chrome. Start it in tmux WORKTREES if :8977 is down.
- `COMMON.md`: environment, seeded people, mail via mailcatcher, daemon commands, the report shape.
  One brief per persona: who they are, what they know, 3–7 goals in order, the start URL, the viewport.
- Personas are users: they do not read code, do not edit files, never trigger native dialogs.
- Report: score /10, goals table ✅/⚠️/❌, friction (where, expected, happened, severity),
  copy that read wrong (exact string → suggestion), reproducible bugs, what worked, three worst things.
- Dev sign-in sends 5 mails per address per hour: give each persona its own address.
- Round 2 re-runs the failed goals only, after the fix wave.

## Report to Jakub

- Decisions he may overrule → `presenting-designs-for-review` page (pills OK / Change / Drop,
  notes, export Markdown, localStorage, offline). Never a chat list of questions.
- Visual candidates → all of them on a pick page; he picks, you never pre-select.
- Reply ≤ 10 lines: what merged (sha), gate result verbatim if anything failed, click-test
  scores, what is left for him. No praise, no narration.
- Save what the round taught to memory (rulings he made, gotchas), one file per fact.

## Common mistakes

| mistake | fix |
|---------|-----|
| Asking Jakub to settle an open call before coding | Recommend, run it, put it on the verdict page |
| "Browser verification" by one agent clicking around | Personas with briefs and the report format, then round 2 |
| One code review and done | Review → fix → re-review until no important finding remains |
| Opening a PR on a main-only repo, or merging a PR repo yourself | Read the repo's delivery rule in its CLAUDE.md / memory |
| Tasks listed in the ledger instead of a plan | Plan doc holds tasks; ledger holds rulings, deviations, log |
| UI built without the design skill | Invoke `frontend-design:frontend-design` in every design/implement agent that touches a screen |
| Spawning Fable subagents for routine work | opus implement/review, sonnet personas/exploration, haiku mechanical |
| Claiming green from `bin/rails test` alone | Repo gate incl. system tests after a tailwind build |
