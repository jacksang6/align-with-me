# Logic tree (Logic rounds)

The design tree settles _decisions_ (choose A or B). A second tree settles **procedural logic** — anything that runs as steps: pipelines, scripts, calculations, derivations, branching behavior, state changes, update flows, batch jobs, workflows, migration routines. The test: if it contains an if/then, a loop, an ordered sequence of steps, or a state change, it is procedural logic and goes on the logic tree — when in doubt, tree it. Prose is banned for procedural logic; render it as an explicit tree.

## Round preamble

Logic rounds walk the design tree's process (references/design-tree.md) — frontier discipline, round mechanics, paired criteria — as an overlay on the design tree, never instead of it. The message body carries three pieces: the logic tree itself (one ```text fence, the icon contract below), a markdown decision table, and a real xlsx attachment produced by scripts/gen_xlsx.py — never a hand-built file (evidence standard: references/question-form.md).

## Round rules

### Logic scan — draft the tree yourself

Building the logic tree is your job. The user describes in prose; you extract. Walking the branches of an existing tree is not the skill working — the tree must first exist, and drafting it is always yours, in every round, from the user's own words.

**When**: before round 1, and again after every user reply. Scan ALL input — the opening message, every answer, every side remark ("oh, and if X fails, just skip it"), every attached document.

**What counts as a procedural fragment** (draft a node for each):

- a conditional rule (if / then / unless / only when / otherwise)
- an iteration (each / every / loop / retry / until)
- an ordered sequence (first / then / after that / before)
- a state change (create / submit / queue / move / delete / publish)
- a calculation or derivation (any value computed from other values)
- a hand-off between actors or systems (A does X, then B does Y)

**How**: for every fragment, draft the node card(s) — id, trigger as a precise predicate, action, output, cost, one real firing example — and present them as node confirmations (confirm / change / kill) in the same round. Never ask "should we build a logic tree?" or "what are the steps?": hand over draft nodes. A casual fragment gets the same card as a headline feature. A fragment you cannot yet state as trigger/action/output is drafted as a split candidate with the unknown named — not skipped, not smoothed into prose.

**Draft skeleton exception**: alongside the logic-tree audit line you may show a draft skeleton of the tree, every node marked pending and attached to the question that will settle it. It is never submitted for approval, and every node still gets its individual card confirmation — the skeleton previews, it does not pre-confirm.

**Visible**: every round opens with the logic-tree audit line (round format in references/design-tree.md, Round mechanics). A round with no procedural logic in the input writes that explicitly — the audit line is the audit trail that nothing was missed.

**Full-artifact rule**: any SQL, code, config, command, or prompt cited in a node, a criterion, or a test is quoted in full — no `...` elision, no half statements. Too long for the card → verbatim into the doc anchor, and the card links it.

**Executable-SQL rule** (when a node or criterion contains SQL): every SQL statement in a node, criterion, or test is executable as written against the real schema —

- FROM / JOIN / INTO name **physical tables**: the real table names as they exist in the database — never a logical name, an alias standing in for a table, or a CTE shorthand.
- Columns are **physical column names** of those tables, as landed/declared in the target store; business labels appear only as explicit `AS` output renames, never in place of the physical name.
- A table or column that does not exist yet is a **named unknown**: written as an explicit placeholder tied to the node that will create or confirm it, and asked about when it blocks — an invented plausible-sounding name is a violation.
- The full statement comes first; per-clause commentary follows if needed. Fragments ("and the rest of the columns") and pseudo-SQL are violations.

### Node rules

- Every node has a unique id (L1, L1.1, L1.1.1...) and renders in the **icon field contract** (drawing grammar, below). Trigger / action (logic step) / output (📤) are the core trio: if a node cannot state all three, it is not understood yet — split it until it can.
- The tree states its **entry** (what event or input range kicks it off) and its **exit** (what is produced once the whole tree has run, including the total written).
- A node must be falsifiable: given an input, the tree says exactly which branch fires and what comes out.
- **No guessed attributions.** Every leaf must be a deterministic rule grounded in a mechanism fact (a real table, a real check) — never a "probably / likely / some kind of" cause. Where data contradicts the extraction, don't soften it into a plausible story: add an explicit exception node that flags for human investigation.
- **State the cost and the order.** Cost lives in ⏱️ Estimated time (<IO cost> in parentheses); where order matters (first hit wins), the `↓ miss` connector writes the evaluation order explicitly.
- **Branches vs sequences are drawn differently — and arrows live on the structure, not in the text.** Mutually exclusive cases are tree branches (├─ └─). Plain sequences connect with `↓`. Ordered decision chains connect with `↓ miss` — first-hit-wins only; never label a plain sequence or a failure as miss (failures live in the 🚨 Fail field, pointing at their 🚪 exit). Never glue hit/miss arrows into the sentence text — the sequence must read off the connector lines alone.

### Three confirmation stages

Align node by node, then review the assembled tree — three stages:

1. **Node walk.** Every rule in the tree is confirmed with the user individually — one node per confirmation: present the node's icon-contract block (all twelve fields with real values) plus its real-data example, and get an explicit confirm / change / kill. Only confirmed nodes may be drawn into the tree; never show a partially unconfirmed tree and ask "is this right?". Confirming a node confirms its block's `acceptance` items — all enter the criteria checklist together, each numbered item as its own C<n>. A blanket reply never substitutes for a presented node: any node whose block the user has not seen is presented and confirmed first, even when the user instructs you to skip ahead — the skip request goes on the answer-back checklist with a named delivery point. Container nodes (loop heads, chain containers) may be confirmed together with their first child, but the block must state the container's trigger and iteration predicate explicitly.
2. **Layered assembly.** Build the tree layer by layer out of confirmed nodes: layer N+1 is drawn only from nodes whose upstream is confirmed. When the user changes a node, "downstream" is positional: in an ordered chain (first hit wins), every later check is downstream of an earlier one, because its effective input is "the earlier checks missed". Mark all downstream nodes as awaiting re-confirmation and re-walk them in order.
3. **Final review.** When the last node is confirmed, assemble the final tree and present the complete tree for one review — order, branches-vs-sequences drawing, cross-node consistency, entry/exit closure — and get the user's explicit approval before freeze. This final review is the **only** permitted whole-tree presentation: it is legal precisely because every node in it is already individually confirmed, and it never licenses showing unconfirmed nodes in tree form. Any change raised at final review re-opens the affected nodes and everything positionally downstream; after the re-walk, the assembled tree goes through the final review **again** before freeze. Freezing stamps **traceability anchors**: every node's doc anchor (the node card / ADR / column comment that records it) is filled at freeze; its code anchor is recorded as a planned location (planned file / module / function, or TBD + plan while implementation hasn't started) and backfilled as soon as the implementing code lands, at which point the anchor sweep is re-verified. The implementing code carries a comment citing the node id (e.g. `// L2.2.1 — see logic tree`), and the doc records the node id — so tree, code, and docs trace to each other in both directions. If implementation later moves a node's location, update the anchor on the tree in the same change. Freezing a tree whose implementation changes a system's outputs (a behavior change or a greenfield artifact) also freezes its result-diff verification spec (Result-diff verification standard below).

### Result-diff verification standard

A confirmed tree whose implementation changes a system's outputs — changing an existing system's behavior or producing a new artifact — does not close on node confirmations alone: the change is verified from the system's result outputs, by a formalized verification spec the user can re-check by hand against two raw output sets. The spec is drafted while the writing nodes are confirmed (every allowed column traces to the node that writes or derives it), confirmed as its own ask, and frozen at freeze (stage 3 above). Implementation lands only against the frozen spec; an equation that fails after implementation re-opens the responsible node (traceability anchors). **Trigger test (judged on the confirmed tree's content)**: a node that documents behavior the system already has never triggers, no matter the session's purpose; a node that prescribes behavior to be implemented — its code anchor is a planned location for code to be written or changed — triggers. Whether a drafted node documents the present or prescribes a change is settled at its confirmation (the node card states which it does); an unsettled one defaults to trigger. A tree whose every node documents existing behavior never enters this standard. An announced future change that drafts no node and confirms no decision is recorded as one line on the answer-back checklist, its delivery point being the round or session that will design it — it never triggers the standard here. The spec has four parts; every rule is a hard rule, no discretion:

1. **Declared blast radius.** Before implementation the spec declares, as one statement the user confirms: (a) the changed files (the module files); (b) the output artifacts touched; (c) which columns of which artifacts are allowed to change; (d) which columns of which artifacts must not change. Allowed columns are the direct columns — their values enter the artifact from outside it (source or input data), written by a changed node — plus the cascading columns: values derived inside the artifact from other output columns through a declared derivation, even when a changed node also writes them; each cascading column cites its derivation node and names its parent column (a multi-source derivation names every parent; cascade consistency checks against the named parent). Outside the declaration nothing may change; inside it, change is allowed, never required. For a greenfield artifact the allowed set is every column of the declared schema and the unchanged set is empty. This declaration is the basis of the whole verification: it names every equation's subject.
2. **Alignment protocol.** R⁻ = a Before run of the unchanged baseline; R⁺ = an After run of the implemented tree, same source and same run environment. The spec declares the alignment key — the column set whose multiset identifies a row — and the pairing rule before the three steps run: row-count equality → key-multiset equality → row-to-row alignment. Any failed step is FAIL and the comparison never proceeds on a broken alignment: every remaining step and equation is reported `NOT EVALUATED - alignment failed` (no per-column verdicts, nonzero exit), never double-FAILed and never silently skipped. The spec names the run window and the executor for both runs: R⁻ executes against the unchanged baseline before the change lands on it (or reads a preserved baseline artifact); R⁺ executes after the implemented tree lands.
3. **Equation set (E1…En).** One numbered set per spec, instantiated from the family pool below — the set carries every family the change can violate, and each unused family gets one line stating why it does not apply; every equation cites the node(s) whose behavior it verifies and is a hard equation with a PASS/FAIL verdict:
   - structure — row count, key multiset, column names and order all equal;
   - untouched artifacts — zero diff on every artifact whose producing code did not change;
   - anchor — an artifact the tree rebuilds equals its reference artifact cell-for-cell;
   - unchanged set — zero diff on every column outside the declared blast radius;
   - attribution — every observed diff falls inside the declared blast radius;
   - cascade consistency — a cascading column diffs only on rows where its direct column diffed;
   - conservation — a redistribution changes the distribution, never the totals (per-group sums, grouped by the column the spec names, equal before and after);
   - flow zero-sum — a re-partition between groups sums to zero per unit; the per-group detail is the business-visible flow;
   - value domain — allocated or computed values respect their declared domain (e.g. integrality) and every derived column equals its declared derivation (the single-sided form of cascade consistency);
   - degenerate cases — an empty group yields an empty artifact and no error (runtime behavior verified as a test case, not by the output diff); a degenerate configuration equals the direct path (the baseline behavior with no redistribution applied) cell-for-cell; the spec may name further degenerate shapes it relies on (e.g. a single-member group whose sole weight is 1.0 reproduces the pool total exactly).
4. **Cell-wise exact-equality semantics.** Zero diff means every cell's value is exactly equal: no tolerance, no rounding; values compare exactly as written in the two output sets, with no type coercion (representation-exact: `42` and `42.0` are a diff); missing-value markers compare equal and a non-missing value never equals a missing one — the spec names its marker set (the empty cell and the output store's null marker at minimum); sums are exact.

**Two-sided verdict.** Both sides verify, never one: the changed side is verified by the behavior equations (anchor, conservation, zero-sum, cascade consistency); the unchanged side — every untouched artifact and every column outside the blast radius — is verified by exact-equality zero-diff equations. Record-level identity of the unchanged side is a hard assertion, never "not looked at"; in degraded mode the unchanged side verifies through its gates, never by silence.

**Layered verification of the changed columns**: the anchor equation proves a rebuilt artifact is exactly the behavior it replaces; conservation and zero-sum prove the totals did not move; attribution plus cascade consistency proves a cascading column diffs only on rows where its named parent column diffed — the pattern, not the values; the values ride the derivation clause of value domain.

**Equation failure and the re-open loop**: an equation's FAIL names its responsible node — the node(s) the failing equation cites (cascade consistency and the derivation clause of value domain point at the cascading column's declared derivation node; a direct-column equation points at the node writing that column). The responsible node re-opens: its status becomes 🔁 awaiting re-confirmation, its positional downstream re-opens with it (the stage 2 rule applied at implementation time — every node whose confirmed input changes re-walks in order; a chain-end node re-walks alone), and several failing equations citing one node re-open it once. The tree re-walks, re-assembles, and goes through final review again before re-freeze; the fix lands against the same frozen spec, the carrier runs a fresh R⁺ against the repaired build, and the round closes only when every equation passes.

**Execution carrier**: one deterministic verify script runs every equation and reports each verdict with diff detail — artifact, column, affected-row count, at most 10 example rows (structure and conservation equations report per-column or per-group rows in place of the single column). The script is evidence of the run, never a substitute for the spec: the user can re-verify from the two raw output sets with the same equations by hand. An alignment failure and any equation FAIL both exit nonzero.

**Degraded path (no Before run)**: a greenfield output or an artifact never produced before states the degradation in the spec (same duty as the degraded path in references/question-form.md); the equation set reduces to the post-state families (structure, conservation, flow zero-sum, value domain, degenerate cases). Each retained family is instantiated single-sided against the values the spec declares: structure equals the declared schema and shape, conservation equals the declared pool totals per the grouping the spec names, flow zero-sum measures against the in-run reference state the spec names, value domain and degenerate cases read as declared; a family clause that still references the Before side follows its gate. The Before-side equations — the families defined by an R⁻ diff (untouched artifacts, anchor, unchanged set, attribution, cascade consistency) — become named external gates, each one line: gate name, what it verifies once a baseline exists, what blocks it now, the release condition (a baseline appears and the equation enters the set); a gate line also serves as the unused-family line when the family is fully deferred. The alignment protocol is declared for the future comparison: the spec names the key it will align on when a baseline appears — when the artifact has no natural key, the named key may be a synthetic one (e.g. a row number) added for that purpose. The carrier prints a degraded header, runs no alignment steps, and reports the gates, not verdicts, for the deferred equations.

**No observable output**: a confirmed change with no persisted artifact (an in-memory state change alone) does not produce the output-diff spec — its freeze states this test-case exemption in one line, and the verification rides the node-level checks instead (every logic-tree node maps to a mechanical check or test case — the design tree's final-acceptance rule). A change that later gains an observable output enters this standard at that round.

### Logic tree icon contract (icon field contract — drawing grammar)

To keep the tree's shape stable across runs, every logic tree follows this drawing grammar: one ```text fence — monospace is what makes the alignment work; never re-render it as free markdown (proportional fonts destroy it). The tree is a zero-translation preview of the artifacts it freezes into (node cards, constants, or equivalent artifacts where one exists). A tree's language follows the session language.

**Layout rules**:

1. Task line: `├─ 📌 <Level> <Task name>` with the name column fixed width and the status column starting at a fixed offset (generous gap) — statuses align vertically across branches.
2. Body lines: guide column + 4 spaces prefix; field icons all start at the same column; the last node's guide column is a space placeholder.
3. Connectors: see the branches-vs-sequences rule above (├─/└─ mutually exclusive branches, `↓` plain sequence, `↓ miss` first-hit chains only).
4. Multi-condition logic marks AND / OR explicitly; mixed conditions group with parentheses; 🧪 verify items default to AND (every item must pass).

**Field contract per node — fixed order, one icon per field**:

| Icon | Field | Content |
|---|---|---|
| 📌 | Task line | Level id + task name + status |
| 🎯 | Trigger | Trigger condition (AND/OR combinations explicit; precise predicate, vague qualifiers banned) |
| 🗄️ | Data source | Exact tables this node operates on, one per line, each `schema.table_name` with its role (`-- read` / `-- read/write`); non-data nodes write `none (reason)` |
| 🧮 | Logic | Steps 1, 2, 3; full SQL hangs under its step, indented inside the branch |
| 🔎 | Filter | Filter 1/2/3… one per line + AND/OR between filters (isomorphic to the node card's Filter field where one exists); if none, write "none (reason)" |
| 🔑 | Join key | 1, 2, 3…; every key must cite its source: key column written as `[col]`, source written as `-- table: <fully qualified physical table name>`; in-memory key `-- source: L<n> output (shape)`; if none, write "none (reason)" |
| 📤 | Output | Data shape (exact rows / counts where applicable) |
| 🧪 | Acceptance criteria | Checkbox items, **one item per line** (`- [ ] <criterion> — verify: <method>`; box rule: the checkbox contract in references/design-tree.md); each item is a deterministic criterion + verification method (command/query/reconciliation); each item enters the Criteria checklist as its own C<n> once confirmed; cross-node criteria go into the checklist only |
| 🧾 | Evidence | The concrete artifact the AI must issue to prove this node's work complete — command output, screenshot, file path, diff, query result set |
| 🚨 | Fail | Failure handling: retry / degrade / raise → points at 🚪 Exit |
| ⏱️ | Estimated time | `<duration> (<IO cost>)` — duration is the primary information, IO in parentheses; placed after Fail as the node's closer |
| 🚪 | Exit | [exit A/B/C] explicit closure; separate exit for contradictions |

**Status labels**: ✅ user-confirmed / ⏳ pending / 🚧 blocked (reason) / 🔁 awaiting re-confirmation (downstream nodes after an upstream change, and re-opened responsible nodes after an equation failure) / ❌ rejected.

Skeleton (placeholders are legal ONLY inside this skeleton and draft skeletons; every name, field, and value in confirmations and explanations comes from the task's real data):

```text
[entry]<what event / input range kicks the tree off>
│
├─ 📌 L1 <Task name>          ⏳ pending
│    🎯 Trigger: <precise predicate — data, no vague qualifiers>
│    🗄️ Data source:
│       1. <schema.table_name> -- read
│    🧮 Logic:
│       1. <step>
│       2. <step>
│       3. SQL as follows:
│          <full executable SQL — physical table + column names, plain syntax>
│    🔎 Filter:
│       Filter 1: <[column] predicate>
│       Filter 2: <[column] predicate>
│       Between: AND
│    🔑 Join key:
│       1. <purpose> key: ([col], [col]) -- table: <physical_schema.table>
│       2. <purpose> key: [col] -- source: L1 output (shape)   ← in-memory key, cites the upstream Level
│    📤 Output: <data shape — exact rows / counts>
│    🧪 Acceptance criteria:
│       - [ ] <deterministic criterion — verify: <method>>
│       - [ ] <deterministic criterion — verify: <method>>
│    🧾 Evidence: <artifact the AI issues to prove completion>
│    🚨 Fail: <failure handling: retry / degrade / raise → 🚪 exit>
│    ⏱️ Estimated time: ~<duration> (<IO cost>)
│   ↓
│
└─ 📌 L2 <Task name>          ⏳ pending
     🎯 Trigger: L1 completed
     🗄️ Data source: <schema.table_name> -- read/write
     🧮 Logic:
        1. <step>
     🔎 Filter: <…>
     🔑 Join key:
        1. <purpose> key: [col] -- table: <physical_schema.table>
     📤 Output: <data shape>
     🧪 Acceptance criteria:
        - [ ] <criterion — verify: <method>>
        - [ ] <criterion — verify: <method>>
     🧾 Evidence: <artifact the AI issues to prove completion>
     🚨 Fail: reconciliation mismatch = a contradiction that should not happen → human investigation → 🚪[exit C: separate exit for contradictions]
     ⏱️ Estimated time: ~<duration> (<IO cost>)
     ……🚪[exit B: <tree-exit closure — total produced, how it is counted>]
```

### Node confirmation (one question per node; a layer may share one round)

The ask wraps the node's icon-contract block (status ⏳ pending — the deliverable; no decision-table template, no per-node .xlsx) in the round template (references/question-form.md): ❓ names the node, 💡 carries the block with its real firing example, 📊 lists confirm / change / kill probability-sorted, ➡️ recommends one; Pros/Cons state what confirming locks in (downstream nodes unlock, acceptance items enter the criteria checklist) against what change/kill re-opens (downstream re-confirmation, criteria withdrawn). Nodes in the same layer, whose upstream is already confirmed, may be asked in one round as numbered items; each item is still confirmed or changed on its own. The ask uses the round framing (numbered item in the round, the answer-back checklist, the agreed-list restatement) and the Explanation protocol's plain-language and real-data rules (references/question-form.md). The block carries all twelve fields with real values (a not-yet-existing table or column stays a named unknown tied to the Level that will create it), plus:

- real firing example: <one real row or row-set from the task's data that makes this node fire, with real values>
- acceptance (checkbox items, one per line):
  - [ ] <deterministic criterion — given <input>, the node fires and produces exactly <output>; verify: <test/check>>
  - [ ] <next criterion — verify: <method>>
- evidence: <the concrete artifact the AI will issue when this node's work is done — command output, screenshot, file path, diff, query result set>
- code anchor: <planned file / module / function — TBD until the design settles; backfilled when the implementing code lands>
- doc anchor: <node card / ADR / column comment / doc section where this node will be recorded>

- The question block follows the round template in references/question-form.md (probability-sorted options).
- Novice mode: every table column and every domain term gets a one-line plain-language note backed by a real example, so a non-expert can decide without outside knowledge.

### Round gates

Tick every item before the round launches and again before it closes. The items verify the rules of this file; they add none.

Before showing (the agent's silent defaults; the user is never asked to confirm them):

- [ ] Logic scan ran on all input (every message, side remark, attachment); a round with none writes the zero explicitly.
- [ ] Every procedural fragment drafted as a node card; no "should we build a tree?" ask.
- [ ] Every node states trigger / action / output; no vague qualifiers, no guessed attributions.
- [ ] Every node's acceptance items are checkbox lines, each with its verify method; no box is ticked before its verify ran (checkbox contract, references/design-tree.md).
- [ ] SQL and cited artifacts quoted in full, executable, physical names.

Before closing:

- [ ] One node = one confirmation; no partially unconfirmed tree shown (the draft skeleton excepted).
- [ ] Every node downstream of a change marked 🔁 and re-walked in order.
- [ ] Freeze only after final review; traceability anchors stamped; the .xlsx comes from scripts/gen_xlsx.py only.
- [ ] A tree whose implementation changes a system's outputs (a behavior change or a greenfield artifact) closes with a frozen result-diff verification spec (declared blast radius, alignment protocol with its declared key, equation set, exact-equality semantics with its declared marker set) plus its execution carrier; a change with no observable output states the test-case exemption instead of the spec; an equation failure re-opens the responsible node.

## Evidence

- Every node that fires on data carries a real-data example of itself firing (same no-fabrication standard as references/question-form.md).
- The round's .xlsx comes from scripts/gen_xlsx.py per the manifest contract; a hand-built file is banned.
- Everything else follows the shared evidence standard in references/question-form.md.

## Round closing

The logic tree closes under the design tree's closing contract — paired acceptance criteria, the five-category coverage sweep, and session closing (references/design-tree.md). A frozen tree carries its traceability anchors (Three confirmation stages, stage 3); if implementation later moves a node's location, update the anchor on the tree in the same change.
