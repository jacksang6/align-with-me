<div align="center">

<img src="assets/hero-banner.jpg" alt="Align With Me — Decision-Tree Alignment Before You Build" width="100%" />

# Align With Me

**One alignment skill for AI coding agents: relentless tree-shaped grilling interviews before a single line of code is written.**

[![License: MIT](https://img.shields.io/badge/License-MIT-1F6BFF.svg)](LICENSE)
[![Companion: mattpocock/skills](https://img.shields.io/badge/Companion-mattpocock%2Fskills-FFC53D.svg)](https://github.com/mattpocock/skills)
[![Works with skills.sh](https://img.shields.io/badge/Agents-skills.sh-111827.svg)](https://skills.sh)
[![Gate Checked](https://img.shields.io/badge/Quality%20Gate-check__skill.py-10B981.svg)](skills/grill-tree/scripts/check_skill.py)

*Stop debugging misunderstood requirements. Run `/align-with-me` to compose `/grill-tree` (decision-tree grilling) + `/domain-modeling` (living ADRs & glossary), or invoke `/grill-tree` standalone.*

</div>

## Why Align With Me?

AI coding agents love to jump straight into writing code on silent assumptions. **Align With Me** flips the workflow:

* **Zero silent assumptions** — Every plan is mapped as a live **decision tree** worked in rounds across the entire unsettled frontier.
* **Four specialized trees, one router** — Design decisions, procedural logic, UI/UX interfaces, and document diffs each walk the exact process they need.
* **Visual decision console for UI/UX** — Never approve vague UI prose. Inspect real rendered captures, numbered evidence marks, and annotate directly on the live page.
* **Deterministic quality gates** — Every confirmed decision lands paired acceptance criteria (`- [ ] C<n>`), a generated function spec, version-ladder snapshots, and automated deployment regression checks.

## How It Works

<div align="center">
<img src="assets/architecture-flow.jpg" alt="SKILL.md Router to Design, Logic, UI/UX, and Doc Trees" width="100%" />
</div>

Every round routes through a single table in `skills/grill-tree/SKILL.md` into one of four branch trees:

| Class | Routes to | Round Preamble | Channel |
| ----- | ----- | ----- | ----- |
| **Role & Trade-off** | `Design Tree` | Alignment table (`Seq`, `Question`, `Decision`) | Question tool |
| **Logic** *(if/then, loops, SQL, state changes)* | `Logic Tree` | Monospace ASCII tree + dual-mode `.xlsx` evidence | Question tool |
| **UI & UX** *(layout, components, flows, states)* | `UI/UX Tree` *(S0 -> S1..S5)* | Live alignment table at top of console | Local Decision Console |
| **Doc** *(wording changes to existing docs)* | `Doc Tree` | File path + section heading + exact `diff` block | Question tool (`Apply / Adjust / Skip`) |

## The Four Branches in Action

### 1. Design Tree — Structured Trade-offs & Shared Decisions

<div align="center">
<img src="assets/branch-design-tree.jpg" alt="Design Tree — Alignment table and probability-sorted trade-off decision card" width="100%" />
</div>

* **Pinned Alignment Table** — Every round opens with the running `(Seq, Question, Decision)` table so settled constraints never drift out of sight.
* **Probability-Sorted Options** — Each branch presents ranked options with `Reason`, concrete `Example`, `Pros` & `Cons`, and paired `Success Criteria` (`- [ ] C<n>`).
* **Built-In Devil's Advocate** — A highlighted **Neutral Challenge** surfaces the strongest counter-argument before you lock in the architecture.

### 2. Logic Tree — Monospace Flow & Dual-Mode Excel Evidence (`gen_xlsx.py`)

<div align="center">
<img src="assets/branch-logic-tree.jpg" alt="Logic Tree — Monospace rule tree paired with verified Excel evidence" width="100%" />
</div>

* **12-Field Monospace Icon Contract** — Procedural rules (`if/then`, loops, ordered first-hit-wins chains, SQL derivations) are never smoothed into prose; every node carries physical table/column names and traceability anchors.
* **Dual-Mode `.xlsx` Evidence** — `gen_xlsx.py` automatically generates real-data workbooks in **Option-Choice mode** (`Candidates`, `Measured`, `Notes`) and **Before/After mode** (`Before`, `After`, `Rows this option writes`).
* **Deterministic Verification** — Edge cases and miss paths are validated against real rows before implementation begins.

### 3. UI/UX Tree — Local Decision Console (`serve_decision.py`)

<div align="center">
<img src="assets/branch-uiux-console.jpg" alt="UI/UX Tree — Local Decision Console with numbered evidence marks and live annotation" width="100%" />
</div>

* **Round 0 Resource Gate** — Confirms baseline screenshots, prototypes, design tokens, and replication mode (`1:1` vs `Adapted`) before authoring a single option.
* **Four Visual Evidence Marks** — Overlays `box`, `move`, `icon`, and `color` annotations directly on real rendered captures, navigated with a keyboard-first (`1-9`, arrows, `Enter`) web console.
* **Live Page Annotation & Alternatives** — Open any variant in a new tab, draw boxes or arrows with captions, hit **Save & Return** to swap the capture back, or trigger **Unsure? Give me a few ways** for 3 production-1:1 alternatives.

### 4. Doc Tree — Surgical Diffs & Section-Scoped Edits

<div align="center">
<img src="assets/branch-doc-tree.jpg" alt="Doc Tree — Exact diff preview with Reason, Pros and Cons, and Apply, Adjust, or Skip actions" width="100%" />
</div>

* **Exact Diffs, Zero Hand-Waving** — Every wording or specification edit shows the target file path, section heading, and line-level red/green diff block.
* **Explicit Trade-off Card** — Pairs each proposed diff with `Reason`, `Pros & Cons`, `Success Criteria`, and a `Neutral Challenge` so prose edits stay as rigorous as code changes.
* **Fast Three-Way Decision** — Accept directly (`Apply`), steer a tweak (`Adjust`), or reject cleanly (`Skip`) without rewriting untouched sections.

## Production-Mirror Artifact Gates (`validate_artifact.py` & `gen_verify_script.py`)

* **Automated Standards Gate** — Audits icon coverage, whitespace-over-dividers, 4-tab collapsed design-time dock, Title Case copy (with version-tag & acronym support), micro-to-medium motion + `prefers-reduced-motion`, design-token consistency, HTML-token append-only baseline growth, wired behaviour, round-close coverage, and version parity.
* **Per-Version Verify Scaffold** — Generates a committed `verify_<version>.py` regression script for every tagged prototype version.

## Installation (30-Second Setup)

### 1. Install the companion dependency (`mattpocock/skills`)

`/grill-tree` hands the confirmed implementation plan to skills from `mattpocock/skills` — install that repo first:

```bash
# Claude Code
claude plugin install mattpocock-skills@claude-plugins-official

# Codex
codex plugin marketplace add mattpocock/skills
codex plugin add mattpocock-skills@mattpocock

# GitHub Copilot (CLI & VS Code)
copilot plugin marketplace add mattpocock/skills
copilot plugin install mattpocock-skills@mattpocock

# Any other agent (Cursor, OpenCode, Devin, Windsurf, Amp, Pi)
npx skills@latest add mattpocock/skills -a <agent>
```

### 2. Install `align-with-me`

```bash
# Claude Code (auto-updating plugin)
claude plugin marketplace add jacksang6/align-with-me
claude plugin install align-with-me@jacksang6

# Any other agent, or editable local files
npx skills@latest add jacksang6/align-with-me -a <agent>
```

When prompted which skills to include, select both **`align-with-me`** and **`grill-tree`**.

### 3. Run `/align-with-me`

Bring a plan, a design, a screenshot, a prototype, or a rough idea. Answer each round, confirm the closing plan, and watch your ADRs, glossary, function spec, and acceptance criteria lock in together. *(Or run `/grill-tree` for the alignment interview alone.)*

## Skills & Dependencies Reference

### Included Skills

* **`align-with-me`** — Orchestrator composing `/grill-tree` + `/domain-modeling` into one alignment session with crisp, plain-language answers.
* **`grill-tree`** — Decision-tree interviewer covering Design, Logic, UI/UX (with local Decision Console), and Doc branches.

### Companion Skills (`mattpocock/skills`)

| Skill | Role in Workflow |
| ----- | ----- |
| `/domain-modeling` | Runs alongside the interview to build the shared glossary and ADRs |
| `/ask-matt` | Invoked at closing (after plan confirmation) to recommend the execution path |
| `/to-spec` | Turns the confirmed plan into an engineering specification |
| `/to-tickets` | Breaks the spec into tracer-bullet implementation tickets |
| `/implement-spec` | Implements the confirmed spec on one integration branch |

## Hacking & Maintainer Checks

Small, composable, and built to be verified mechanically:

* Maintainer rules live in [skills/grill-tree/AGENTS.md](skills/grill-tree/AGENTS.md).
* Run the full regression suite after every change:

```bash
python -B skills/grill-tree/scripts/check_skill.py
# Add --live when Playwright + Chromium are installed for real browser console sweeps
python -B skills/grill-tree/scripts/check_skill.py --live
```

## License

[MIT](LICENSE)