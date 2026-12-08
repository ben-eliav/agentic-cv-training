# Stage 1 · Practice the Matt Pocock skills

<!-- trainee-navigation -->
[← Previous — Stage 1 · Draw pandas with Python](../../labs/research/01-python-manual.md) · [Next → — Add polygons and oriented boxes to the labeling application](../../labs/research/01-polygons.md)
<!-- /trainee-navigation -->

The required collection is **Matt Pocock's engineering/productivity skills**.
A skill supplies instructions, not tools, permissions, dependencies or proof that code works.

Start after the [Python exercise review](../../labs/research/01-python-manual.md#submit-and-demonstrate).
Run the activation experiment with [OMP connected to the team model](../setup/GETTING_STARTED_INTERNAL.md#omp-and-the-local-llm) in your devbox.
If skill discovery or tool calling fails, record the blocker.

## Scope and time

Within the existing six-hour workspace and Development preparation allocation, reserve about 75 minutes for installation, catalog
orientation and one activation experiment. A 30-minute mentor teach-back stays inside an existing meeting
after the manual Python review and OMP setup. Spread deeper practice across the existing agent-work, skills,
review and research assignments; do not add another course or require reading every full skill.

1. Skim **names and descriptions** of the entire pinned collection in the [catalog](MATT_POCOCK_CATALOG.md).
   Recognize the stable engineering/productivity set; identify misc, in-progress and deprecated
   entries as such. Do not read all bodies or install everything merely to browse descriptions.
2. Read the selected entry instructions below and their relevant references, on demand, before use.
3. Demonstrate a small coherent workflow, then reuse the remaining skills in later assignments.
   The mentor samples understanding; there is no requirement to execute every skill in this lab.

## Focused practice

| Skill / family | Required understanding and exercise |
|---|---|
| `setup-matt-pocock-skills` | Configure the approved GitLab or local-file tracker and documentation paths once. Check those settings rather than assuming GitHub access. |
| `ask-matt` (Ask Matt Pocock) | Route three scenarios to a suitable workflow; explain why a tiny fix does not need the largest flow. |
| `grill-me`, `grill-with-docs`, `grilling` | Compare a standalone interview, a repo-aware interview with glossary/ADRs, and the reusable interview primitive. Try a bounded ambiguous request; distinguish facts to inspect from decisions to ask the human. |
| `wayfinder` | Explain how a large uncertain project becomes linked decision tickets. Make a small decision map for the current assignment and explain when to stop mapping and create a buildable spec. No separate project is required. |
| `to-spec` | Turn the decisions from the interview into agreed behavior, scope and acceptance checks. Write one requirement for reopening an edited rectangle after an app restart. |
| `to-tickets` | Split the spec into small changes that can each be demonstrated. Link each ticket to the spec and mark which work blocks it. Older material calls this step `to-issues`. |
| `implement` | Implement one agreed ticket from the labeling assignment. Show the bounded diff and a check that saves an edited rectangle, restarts the app and reloads the edit by ID. Use a small fixture for the regression test. |
| `implement-spec` | Walk through the whole spec's tickets. Show which tickets can start before others finish, why export waits for saved edits, and how the work comes together on one integration branch. If OMP cannot run subagents, use `implement` one ticket at a time in dependency order. |
| `code-review` | Pin a comparison commit and review requirements fidelity separately from coding standards. Check one plausible but unsupported finding against the actual diff and runtime path. A reviewer assertion is not evidence. |
| `retro` | Use the completed session's trace to propose one environment improvement: navigation, a deterministic check or a justified standard. Verify what failed and avoid adding generic rules that would not prevent it. |
| `teach` and a code walkthrough | Use `teach` to understand when a NumPy operation makes a copy. Ask the agent to explain the actual label-save path, then predict and check what happens on a new input. |
| `writing-for-agents` | Draft an `AGENTS.md` instruction that tells the agent when to read the [data format guide](DATA_FORMATS.md) and which save-and-reload check to run. |

Use the catalog links for exact pinned entry files. Current names are `ask-matt`, `implement`
and `code-review`; do not invent an `implement-code-review` command. For older names/variants,
check the pinned [upstream deprecation note](https://github.com/mattpocock/skills/blob/5beb35b040e3de97e54fa9e386d7e42d15c295c2/skills/deprecated/README.md) before substituting anything.
The catalog descriptions are discovery metadata; entry instructions govern the actual exercise.

## Closed-network installation

The mentor prepares an approved complete snapshot of [the upstream repository](https://github.com/mattpocock/skills/blob/5beb35b040e3de97e54fa9e386d7e42d15c295c2/README.md)
at revision `5beb35b040e3de97e54fa9e386d7e42d15c295c2`, including support files, plugin metadata where needed, license and a file-hash
inventory. Read the entry files to discover dependencies between skills; include those dependencies
in a selected installation. For example, grilling and writing/review disciplines may be referenced
by another skill. Keep relative reference files intact.

Install through the actual approved client's supported local plugin/skill mechanism. The upstream
README lists public installers, but those are not closed-network commands. Do not run public npx,
marketplace auto-updates or fetch examples internally. Python packages still use the approved uv
and Artifactory workflow; uv is not a skill installer. Choose one installation mechanism per client
so the same skills are not discovered twice. Do not overwrite existing skills without comparing
versions. Course examples under `.agents/skills/` are separate from the upstream collection.

Run setup in the approved teaching copy, choosing local files or the internal tracker as agreed.
In a fresh session verify discovery, invocation and the exact loaded path/revision. Copying files
is not activation evidence. Record BLOCKED with owner if the client cannot load the bundle.
Upstream workflows can write tickets, commit or delegate: configure teaching destinations and use
only actions authorized for the exercise. Unsupported tools/subagents must be reported, not faked.

## Teach-back and evidence

Bring one requirement from the labeling assignment and trace it from the spec through the ticket
and diff to the test result. Spend 5 minutes on skills, tools and invocation, 10 on the workflow
and its artifacts, 10 on an incorrect choice or unsupported claim, and 5 on the pinned revision,
activation evidence and when to proceed without a skill. Record the source revision, catalog
orientation, selected full reads, loaded trace, sanitized artifacts and remaining blocked checks.

## Required practice inside existing assignments

The following rows define the required practice for the current route. Perform them on the
current assignment. These planning caps replace work already in the named allocations; they do
not add hours to the current syllabus.

| Selected practice | Where and time already allocated | One acceptance artifact |
|---|---|---|
| Context practice: compare broad versus selected context on the same tiny, unresolved task, with the same starting commit/model and acceptance example | Up to 45 minutes of week 2's two-hour research-with-agent slot, replacing another agent-method exercise | Two session summaries with correctness, one unsupported claim checked, and available counters; no causal performance claim |
| Skill practice: ask-matt routing, a bounded product interview, one requirement through spec/ticket/implementation, then retro | Up to 60 minutes within the 24-hour labeling assignment, replacing its ordinary planning/handoff work | A linked requirement/ticket/diff/evidence trace and one justified improvement; explanations of wayfinder and whole-spec orchestration need no separate project |
| Review practice: review one existing MR against its pinned base and check one plausible finding with a counterexample | Up to 45 minutes within the 24-hour labeling assignment, replacing its normal MR review | A checked review finding, relevant test result and bounded diff |

No separate repair project, mandatory skill rewrite or additional capstone is required by these
references. Internal skill/MCP discovery, success,
failure and fallback remain part of Development's readiness checks; unavailable tools are
marked BLOCKED with an owner. Do not repeat their walkthrough for each worksheet. The optional
Torch example is used only if assigned. Read selected skill bodies when needed, not all at setup.
If the approved local model exceeds a practice cap, narrow the example with the mentor and record
the limitation; do not consume a separate standalone lab budget silently.

Recommended extras, not another mandatory deep-reading list: `diagnosing-bugs` for a reproducible
failure, `tdd` for behavioral feedback, `handoff` for transfer, and `wait-what` when an explanation
is unclear. Explain why one of these would help your actual task.

The course specifies installation and verification; it does not claim the collection is installed
or activated in the team's internal client.

<!-- trainee-navigation -->
[← Previous — Stage 1 · Draw pandas with Python](../../labs/research/01-python-manual.md) · [Next → — Add polygons and oriented boxes to the labeling application](../../labs/research/01-polygons.md)
<!-- /trainee-navigation -->
