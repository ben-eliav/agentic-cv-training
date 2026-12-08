# 1 · Development

<!-- trainee-navigation -->
[← Previous — Stage 0 · Set up your workspace](../../labs/research/00-installations.md) · [Next → — Development course videos and reading](../reading/development.md)
<!-- /trainee-navigation -->

[Training index](../TRAINING_INDEX.md)

Start by writing Python a teammate can read and change. Then use the same ideas to add a new
way to mark objects in pictures and build a small service the app can call for help. You'll also
practice asking the coding assistant for help and checking its work.

## Topics and local reading

| Topic | Reading in this repository | Apply and explain |
|---|---|---|
| Environment, Linux, Git and containers | [Linux, Git, containers and Python foundations](../reading/development-foundations.md) | Use your devbox to explain where code runs, which Python runs it and where files are saved. |
| Python, modularity and data contracts | [Linux, Git, containers and Python foundations](../reading/development-foundations.md); [NumPy, Pandas, data contracts and visual exploration](../reading/arrays-data.md) | Complete the manual shape-rendering capstone; trace parsing, geometry and rendering. |
| Readable code and verification | [Writing good code](../reading/good-code.md) | Explain a function's contract, where a rule belongs, and which test would catch a regression. |
| Advanced Python and concurrency | [Types, decorators, concurrency and interactive experiments](../reading/python-tools.md) | Use type hints and explain decorators, caching, queues and workload-dependent parallelism. |
| Services, HTTP, SQL and integration | [HTTP, SQL, services and application boundaries](../reading/development-interfaces.md) | Add polygons, then build and deploy the first SAM2 service and minimal CI/CD by hand. |
| Agent workflows and evidence | [HTTP, SQL, services and application boundaries](../reading/development-interfaces.md) | Practice the selected Matt Pocock skills and check the agent’s claims yourself. |

## Practical work

Once you've finished [Stage 0 workspace setup](../../labs/research/00-installations.md), start the Development work.

1. [Prepare Python, the debugger and the local model connection](../setup/GETTING_STARTED_INTERNAL.md#stage-1-prepare-for-development).
2. [Draw pandas with Python](../../labs/research/01-python-manual.md) and review your code with your mentor.
3. [Practice the Matt Pocock skills](../reference/SKILLS_STAGE1.md).
4. [Add polygons and oriented boxes](../../labs/research/01-polygons.md).
5. [Build and deploy the first SAM2 service by hand](../../labs/research/01b-sam2-service.md).

Companion lesson: [Development in a research monorepo](../lessons/01-development.md). After SAM2, start [classical CV](cv.md).

## Viewing and study

Recommended first-pass study: 10–14 h; viewing/reflection: 3–5 h. These ranges are estimates, not hard caps or measured course runtimes. Record actual effort and deepen unfamiliar subjects.
See [course videos](../reading/development.md#videos-and-course-selection).

## Mentor conversations

Session 1: brief foundations check, then manual code review and an unseen input. Session 2: service/data boundaries, state and failure recovery; later agent/skill use after the manual boundary. The mentor may ask theory questions throughout.

The mentor continues using the existing theory questions. Understanding is assessed, not reading completion.

<!-- trainee-navigation -->
[← Previous — Stage 0 · Set up your workspace](../../labs/research/00-installations.md) · [Next → — Development course videos and reading](../reading/development.md)
<!-- /trainee-navigation -->
