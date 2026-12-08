# Development in a research monorepo

<!-- trainee-navigation -->
[← Previous — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md) · [Next → — Original shape-rendering exercise](../reading/legacy-shape-rendering.md)
<!-- /trainee-navigation -->

[Development syllabus](../syllabi/development.md) · [Workspace setup](../../labs/research/00-installations.md) · [Manual Python](../../labs/research/01-python-manual.md) · [Labeling](../../labs/research/01-polygons.md) · [First SAM2 service](../../labs/research/01b-sam2-service.md)

This short lesson supplements that route; reading completion is optional when understanding is demonstrated.

Read Python functions, imports, exceptions, context managers, iterators, mutation and classes.
Use meaningful type hints; annotations do not enforce input validity at runtime. Know a practical
decorator, dataclass and enum, not every decorator API by memory. For concurrency distinguish
bounded I/O concurrency, CPU work and vectorized library work; benchmark the real operation.
A blanket retry around an existing retry layer multiplies attempts and can duplicate side effects.

For NumPy explain shape, axis, dtype, broadcasting and views versus copies. A view may mutate its
parent; a result of the expected shape can still carry the wrong meaning. For Pandas explain joins,
key uniqueness and missing values. Two duplicate rows per key on both sides can produce four rows.
Use an independent small oracle rather than copying the implementation into a test.

Understand React/TypeScript, the Python API, persistence, error semantics and downstream consumers.
Follow one input through the current call path. A README or ADR may be stale; a directory name is
not proof of an active implementation. Ask what the product owner means and how success will be
judged before treating an agent-generated plan as a specification.

[AGENTS](../../AGENTS.md) contains project constraints; an ADR records a decision; a skill provides a conditional
workflow; MCP exposes tools. A skill present on disk may not have loaded. Check a successful trace,
a negative trigger and failure behavior. Tool output is data, not authority to export a dataset.
Keep context bounded, verify installed APIs and read the semantic diff yourself.

Submit one reviewable change with reproducible commands, commit, input ID and observed output.
An initial green smoke suite is a baseline, not proof of scientific correctness. Do not turn
service failures into plausible empty results. Distinguish observed code, executed paths, inferred
requirements and unverified integration. See [ENGINEERING.md](../reference/ENGINEERING.md) and [AGENT_WORK.md](../reference/AGENT_WORK.md) for deeper examples.

Self-check: predict a join with duplicate keys, explain a mutated view, and trace a request through
its actual boundaries. Use the agent to learn the concept, then explain a new input without it.

## Writing code someone else can read

Start with Robert “Uncle Bob” Martin's Clean Code videos,
[lesson 1](https://www.youtube.com/watch?v=7EmboKQH8lM) and
[lesson 2](https://www.youtube.com/watch?v=2a_ytyt9sf8). Then try these ideas in your panda renderer.

- **Naming.** A reader seeing `parse_shape` for the first time can guess what it does. Give
  inputs names that say what they mean or which units they use, such as `radius_px`.
- **Magic strings.** A literal like `"circle"` is part of the input format. If several modules
  repeat it, put that rule in the parser so fixing or extending it has one obvious home.
- **Single responsibility and modularity.** Give parsing, geometry and drawing different jobs.
  If the input format changes, you should be able to see where to make the change and test that
  part on its own.
- **Design patterns.** A pattern is a reusable way to organize code for a recurring problem.
  If you keep adding shapes and the selection code gets hard to follow, a lookup from shape names
  to drawing functions can give you one place to extend it. The
  [design patterns playground](../playgrounds/design-patterns.html) has more examples.

Ask someone to skim a function and tell you what it does. If you have to explain three unrelated
jobs before they can follow it, see if you can split it or give it a better name.

<!-- trainee-navigation -->
[← Previous — Guided setup in the internal network](../setup/GETTING_STARTED_INTERNAL.md) · [Next → — Original shape-rendering exercise](../reading/legacy-shape-rendering.md)
<!-- /trainee-navigation -->
