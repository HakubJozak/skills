# Page patterns

Each pattern is a scene for one chapter. Mix them; a page rarely needs more
than three. Chips sit in captions, at most 3 per chapter.

## 1. Role switcher on a real screen

When: the same screen or rule looks different per role (owner, teacher,
parent). Sketch: a faithful mock of the real screen, in real Czech, with a row
of toggle buttons above it ("Dita, owner of Roztoč", "Tereza, teacher",
"Petra, a parent"). Switching redraws the mock; the parent may get a dead end,
and that is the point. Beside it, the steps that lead to the screen. The
toggle earns its place because it changes something visible, and the page
still reads with the default role.
Source: https://blog.ncase.me/explorable-explanations (interactivity for
systems, not decoration), https://worrydream.com/ExplorableExplanations/

## 2. Sample conversation

When: the feature answers questions or sends messages (Claude connector,
e-mails, notifications). Sketch: four or five real exchanges from the click
test, question right, answer left, and a small grey line under each answer
saying which screen it matches, with a chip only where he might overrule. One exchange shows
a refusal ("Tu mezi vašimi organizacemi nevidím."). A side box lists what
never leaves the system.
Source: https://distill.pub/2017/momentum/ (the figure sits right after the
claim it supports), https://gwern.net/sidenote (notes beside the text)

## 3. Journey steps beside the scene

When: a person goes through an ordered flow. Sketch: a numbered list of 3 to 5
steps, each a short heading in the person's words and one or two sentences
with chips. On wide screens the scene (pattern 1 or 2) sits left and stays put
with `position: sticky`; on a phone the two stack. Numbers only because the
order is real.
Source: https://pudding.cool/process/scrollytelling-sticky/ ,
https://pudding.cool/process/responsive-scrollytelling/

## 4. Strip of key values

When: a rule has a few cases on one axis (how access ends, reminder
schedule, price tiers). Sketch: 3 to 5 columns split by hairlines, not boxed
cards, each with the same parts in the same order: a large key value on top
("at once", "next question", "90 days"), the case name, one sentence. The eye
reads the differences. Two columns on a tablet, one on a phone.
Source: https://faculty.cc.gatech.edu/~stasko/4460/Notes/tufte.pdf (small
multiples)

## 5. Choice, instead of, because

When: technical decisions he might overrule but would never see on a screen.
Sketch: one table, three columns. "Choice" carries the chip, "Instead of"
names the obvious alternative, "Because" is one sentence with the cost if
there is one ("every user then reconnects once"). Only rows he might
disagree with, at most 5; more means the round needs a chapter. Title the
section with what it holds, not "Under the hood".
Source: https://adr.github.io/madr/ (chosen option because …),
https://jacobian.org/2021/jan/30/soccr (alternatives and an unhedged pick)

## 6. Before and after

When: the round changes something that already exists (an e-mail, a page, a
flow). Sketch: two mocks side by side, today on the left, after on the right,
with the changed parts outlined and a two-line caption stating the point. On
a phone they stack, after first. Chips sit in the caption, not on the mock.
Source: https://support.google.com/docs/answer/6033474 (preview with and
without the suggested changes)

## 7. System map with labels in place

When: the reader has to understand how parts work together (mail ingest,
sync, deploy route). Sketch: one inline SVG, nodes named in plain words
("Fio sends the statement", "pairing job"), arrows labelled with what moves.
A node with a call opens the same popover as a chip:
`<g class="c" data-c="F3">…</g>`; the template adds focus, role, Enter/Space
and a `<title>`. The text below walks the nodes in the same order. One map per
page, not per decision.
Source: https://www.mediawiki.org/wiki/Page_Previews (check a term in place,
on hover and focus, without losing your position)

## 8. Who gets what matrix

When: permissions or visibility (roles × data, modules × plans). Sketch: a
table with roles as columns and data as rows, cells as ✓, ✗ or a two-word
condition ("own courses"). The header stays sticky and the first column is
locked; on a phone each role becomes a stacked list. Chips go on the row
labels, not in every cell.
Source: https://www.nngroup.com/articles/mobile-tables/

## 9. Question cards

When: calls only he can make. Sketch: 1 to 4 stacked blocks on a left
hairline, each in the chapter it affects with an `id` the first-screen ask
links to; calls that touch no chapter go in one short closing section. Each is
a question ending in "?", "I'd …, because …", and options with the
recommendation tagged and nothing checked. Include "leave it as is" when that
is a real option. What can wait goes in one line, without controls.
Source: https://raw.githubusercontent.com/rust-lang/rfcs/master/0000-template.md
(unresolved questions split by when they are settled),
https://jacobian.org/2021/jan/30/soccr (do nothing as an option)

## 10. Consent agenda

When: a round report with many small routine items (click-test fixes,
dependency bumps) where he only wants to catch the odd one out. Sketch: group
the items by where he would notice them ("on the course page", "in e-mails",
"invisible"); each group is one sentence with its chips. Flagging a chip is
the dispute; the section's Looks right accepts the rest, and the export names
them. Anything strategic gets a question card instead.
Source: https://mrsc.org/Home/Stay-Informed/MRSC-Insight/August-2021/Streamlining-Meetings-Through-the-Consent-Agenda.aspx ,
https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request
