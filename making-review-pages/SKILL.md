---
name: making-review-pages
description: Use when building an HTML page or artifact that asks Jakub for a verdict on a design, spec, plan, round report or set of proposed calls, rulings or open questions. Also use when an existing review page reads as a list of codes and sections he cannot follow quickly.
---

# Making review pages

A review page tells one story about what changes for the people involved.
Decisions sit in it as footnote chips he can open, flag or ignore. He should
grasp the change in one read and answer in a few clicks, without the ledger.

- Visual candidates (logos, layouts): a pick page, every candidate shown, nothing pre-selected.
- Comments pinned to an existing page or running app: the `sticky-notes` skill.
- Confidential client material (Enerfis) never goes into an artifact.

Copy `references/chips-verdicts.html`; pick scenes from `references/patterns.md`.

## 1. Find the shape in the subject, not in the decision list

| Subject is | Page shape | Example |
|---|---|---|
| Someone doing something | Their journey, step by step | Dita connects Claude: sign in, approve, ask |
| Roles seeing different things | A real screen with a role switcher | The approval page as owner, teacher, parent |
| A system working | One diagram, labels in place | Fio mail → pairing job → charge marked paid |
| A change to something that exists | Before and after, side by side | The payment e-mail today and with the QR code |
| Rules over time | A strip of key values | Access ends: at once, next question, 90 days |
| Who gets what | A matrix | Portal: distributor, cinema, lab × which licences they see |

1. Write 3 to 6 chapters, each heading saying what happens in his words.
2. A chapter is a scene, not a paragraph about a scene: the real screen, chat
   or e-mail, with real Czech strings and test-data names. A caption says only
   what the scene cannot show. No process narration, test counts or file lists.
3. Add a chip only where he might overrule the call, at most 3 per chapter.
   Everything else stays in the ledger.
4. Calls he might overrule that show on no screen: one "choice, instead of,
   because" table, at most 5 rows. More rows means the round needs a chapter.
5. Calls only he can make: question cards in the chapter they affect. Cards
   that touch no chapter (deploy day) go in one short closing section.

## 2. The first screen

Before the first scroll he sees:
- `<h1>`: the outcome in plain words ("Parents can pay by QR code").
- One sentence on what changes and for whom, one on where it stands ("Built
  on main at a1b2c3d, not deployed").
- The ask, linking each card by id: "I need 2 answers and a Looks right or
  Change on 3 short chapters, about 3 minutes."
- The main scene, or a crop of it.

No status badges or how-to paragraph: the chips explain themselves on click.

## 3. Codes are footnotes

A code appears only as a chip after the sentence it backs: never a heading,
a sentence subject or a list. Page, then popover; no third level. Every chip has a `DECISIONS` entry
(rule, why; `yours: "<date>"` for calls he already made). Define a new term in
the sentence that uses it, or don't coin it.

Before, one card per call:
```
MC22 · Consent scope                                 [OK] [Change] [Drop]
What: consent page lists scopes per role.  Why: R10, R1.
```
After, part of the chapter "Dita lets Claude read her kroužky":
```
┌ Claude žádá o přístup k organizaci Roztoč ──────────────┐
│ Claude bude moci číst: kurzy, přihlášky, docházku.      │
│ Nic nezmění ani nesmaže.           [Povolit] [Zrušit]   │
└─────────────────────────────────────────────────────────┘
She approves on a page that lists only what her role can read [MC22]
                                       ( ) Looks right  ( ) Change
```

## 4. Verdicts

Three kinds; nothing else asks for input:
- One Looks right / Change per chapter, with a note. Looks right accepts the
  chapter's chips, and the export names them.
- Any chip: "Flag: I disagree" plus a note. A note without the flag is a
  comment, exported separately.
- Question cards: a question ending in "?", "I'd …, because …", options with
  the recommendation tagged, nothing pre-checked. Unanswered exports as "runs
  on <recommendation>", matching kickoff-feature.

The bar holds Approve as built (only when built), Copy Markdown, Reset and a
tally. The export must make sense pasted into a fresh session.

## 5. Look

- Boldness once, on the main scene; hairlines elsewhere. No app to mirror:
  take direction from `frontend-design`.
- Mocks of a real app inline its webfonts (base64 `@font-face`), because picks
  made on a fallback font mislead. No other network call.

## Checklist before publishing

```
[ ] First screen: outcome h1, what + where it stands, the ask with links, the scene
[ ] Chapters follow a story or system; each shows a scene; ≤3 chips each
[ ] No code in a heading or as a subject; no dotted-outline (missing) chip
[ ] KEY changed to one unique to this page
[ ] Opened at 1920 and 390: no sideways scroll, popover clear of the bar
[ ] Export read back once: it makes sense without the page
```

## Common mistakes

| Mistake | Fix |
|---|---|
| "Rulings already made" section | Dashed chips (`yours`) where they take effect |
| Twenty routine fixes as twenty rows | Grouped by where he would notice them, one sentence each |
