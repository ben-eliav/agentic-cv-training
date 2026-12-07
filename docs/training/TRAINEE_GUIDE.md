# Trainee guide — syllabus at a glance

When an idea is unclear, try the [agent explanation and teach-back routine](../reference/RESEARCH_WITH_AGENTS.md#when-you-get-stuck), then bring any remaining gap to your mentor.

[Training index](../TRAINING_INDEX.md) · [Start here](START_HERE.md) · [Mentor scheduling](../mentor/CURRICULUM.md) · [Dataset catalog](../reference/DATASETS.md)

## Order and working rules

Set up your VS Code, devbox and OMP in [Stage 0](../../labs/research/00-installations.md).
In Development, prepare Python, connect OMP to the team model and write the Shape Rendering code.
Use OMP for questions about concepts. After review, try the selected Matt Pocock skills.

Then complete labeling, polygons and oriented boxes and the first SAM2 service. Build that first service and its
minimal GitLab build/push/deploy pipeline by hand: Dockerfile, image, registry push, OpenShift
Deployment/Service/Route, logs and verification. ChatGPT explanations and illustrative examples,
documentation and mentor guidance are allowed; you assemble, run and explain the work yourself.

Continue through CV, ML, DL/video and handover in the order below. Agent assistance is expected
outside the explicitly manual work. Review its diffs, check its claims against executed evidence
and explain your own decisions. Use only approved internal models for internal data/code.
The later RabbitMQ/SAM3 exercise may use the agent.

## Study, lectures and viewing

Use the [training index](../TRAINING_INDEX.md) to enter Development or CV, ML & Deep Learning. Each of the four syllabi links to its readings, videos, exercises and mentor conversations.

**The reading is for you, not a required completion checklist.** If you understand the concepts
and can answer the mentor's questions and explain an unseen example yourself, you can skip known
material. Theory, videos and learning with your agent remain significant parts of onboarding.
Use the reading during the exercises to deepen the ideas behind your choices.

| Part | Suggested study | Suggested viewing/reflection |
|---|---:|---:|
| [Development](../syllabi/development.md) | 10–14 h | 3–5 h |
| [CV](../syllabi/cv.md) | 12–18 h | 8–12 h |
| [ML](../syllabi/ml.md) | 14–22 h | 3–5 h |
| [DL](../syllabi/deep.md) | 16–26 h | 18–28 h |
| **Total first-pass range** | **52–80 h** | **32–50 h** |

Adjust these estimates with your mentor based on prior knowledge and how much of each course you watch.

## Mentor sessions and corrections

Use one foundations/application conversation and one deeper conversation for each of the four
parts. The mentor continues asking theory questions from the existing material, including
derivations, failure cases and gotchas. Only the first session starts with a quick basic check.
Explain a new example yourself, without the agent answering for you. Bring concise evidence from
your exercise and an unresolved question. A gap triggers targeted study and a follow-up check.

Eight suggested 45-minute conversations use 6 h contact. Reserve another 2 h from the existing
8 h contact allocation for targeted product/code review and final handover, with 4 h mentor
preparation separately. Schedule extra time explicitly when needed. The exercise table already
includes 26 h feedback corrections; do not double-count them as new implementation time.

## Completion

Show working outputs on a new input, persistence/checkpoint reload where relevant and a concise
MR with scope-specific evidence. Distinguish observed, inferred, unverified and blocked claims.
Use the linked original Python handout and acquire data using the dataset guide. The owner supplies
internal paths, permissions, approved model assets and any original SAM handout;
do not invent missing specifications or treat a synthetic local smoke as internal deployment.
