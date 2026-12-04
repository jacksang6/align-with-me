# Doc tree (Doc rounds)

## Round preamble

Doc rounds walk the design tree's process too (references/design-tree.md) — the audit line and the criteria discipline apply — as an overlay on the design tree, never instead of it. Above the diff block: the real file path and the section heading the change belongs to.

## Round rules

1. Read the real file first. Copy every removed line exactly.
2. One section per round, unless the user asks to review several sections together. Show it as a diff block: `-` = current text, `+` = proposed text.
3. Under the block: Reason, Pros, Cons and the Success criteria the change must meet (checkbox lines; question-form template, references/question-form.md).
4. Choices in the question tool: Apply, Adjust, Skip.
5. Apply only after the user says yes. Then run the file's gate (`check_skill.py` for skill files).

### Round gates

Tick the Before-showing items before the diff is shown and every item before the round closes. The items verify the rules of this file; they add none.

Before showing (the agent's silent defaults; the user is never asked to confirm them):

- [ ] Real file read first; every removed line copied exactly.
- [ ] Diff block shown with Reason / Pros / Cons and its Success criteria.

Before closing:

- [ ] Applied only after the user said yes; the file's gate ran after applying.
- [ ] The change's paired criterion is a checkbox line (`- [ ] C<n> (<tag>): <criterion> — verify: <method>`), ticked only after the file's gate passed (checkbox contract, references/design-tree.md).
- [ ] One neutral challenge spoken before the user decides (what the new wording breaks; design-tree neutral challenge rule).

## Evidence

The diff is the before/after evidence. The .xlsx rules of the evidence standard (references/question-form.md) do not apply.

## Round closing

Pair each diff proposal with one neutral challenge before the user decides: what the new wording breaks.
