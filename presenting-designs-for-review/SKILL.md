---
name: presenting-designs-for-review
description: Use when a design document, spec, or list of proposed calls, rulings or options needs the user's verdict and is shown as an artifact or page instead of in chat
---

# Presenting designs for review

## Overview

A review page is read slowly, one call at a time, and the reader decides as
they go. It is not a status summary. The "short and compressed, single-line
rows" rule for summary artifacts does not apply to it: each call gets the
room a reviewer needs to judge it without opening the design doc.

## Page contract

Top to bottom:

1. Header: name, one line on what and why, one line on how to use the page.
2. Today → target diagram (`<pre>` ASCII or SVG).
3. Scope: goals, non-goals, anti-goals. One line each.
4. Rulings the user already made, by id.
5. One section per call, in the design doc's order (contract below).
6. Constraints, then what is left to the builder. Bullets.
7. Overall: approve checkbox plus a note field.
8. Sticky bottom bar: export button, reset, tally of verdicts.

## Call section contract

Each call is its own section made of these parts, in this order:

- Title row: id, short imperative title, verdict pills OK / Change / Drop
  on the right of the same row.
- What: one to three sentences naming the concrete change (files, hosts,
  commands, names).
- Why: two to four sentences on the reason and what breaks without it.
  Name the ruling ids it rests on.
- One mechanism block when the call touches more than two components or has
  an order: Steps (ordered list), Map or Flow or Before · after (`<pre>`
  diagram), or a table.
- Keeps / Changes lists when the call rewrites something that exists.
- Note field.

Diagram triggers: a request path, a host and path map, a secrets flow, a
before and after wire format, a deploy route, an ordered sequence of work.

## Controls

- Pills and notes keyed by call id in `localStorage`, read and write in
  try/catch.
- Export copies Markdown: `Approved: yes/no`, a table `| # | verdict | note |`,
  the overall note. Clipboard write with a select-the-text fallback.
- Offline, no network calls.

## Common mistakes

| Mistake | Fix |
|---------|-----|
| One table row per call with what, why and how in one cell | Split into the fields above, one section per call |
| One diagram at the top only | Every call with more than two components gets its own |
| Verdict pills in a far column | Pills sit in the call's title row |
| Why written as a label ("R10, R1") | A sentence that says what the ruling demands |
