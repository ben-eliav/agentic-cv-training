# Cloud segmentation research project

[Deep Learning syllabus](../../docs/syllabi/deep.md) · [Companion lesson](../../docs/lessons/05-clouds.md) · Previous: [Oriented detection](04-oriented-detection.md) · Next: [Ordinary-camera video](05-video.md)

## Start here

Start with [the proposal](#1-prepare-and-present-your-proposal). Use approved imagery in
your research workspace. The [worked example](../../docs/reference/WORKED_EXAMPLES.md#deep-learning-and-video)
can help you think through the cost of a wrong mask.

An object detector spends time processing parts of satellite images it cannot see through.
Design a cloud segmentation system that helps decide where the detector should run. Start a new
project from scratch. Your main deliverable is a research proposal you present to the team.
After the review, revise the proposal, run one simple baseline from training through evaluation,
and bring the results back to the team.

## 1. Prepare and present your proposal

Bring a short deck or written proposal with the following sections. Make a recommendation and
explain the evidence behind it.

A product manager (PM) sets priorities for users and makes decisions about how the system
should behave. Your mentor knows the technical options and plays the PM role in this exercise.
Before choosing labels or a dataset, ask your mentor, “What should count as cloud when deciding
where the detector runs?” In a real project, the PM may be unfamiliar with those options or
their effects. Bring example images, explain the benefits and drawbacks of each option, and
recommend one. For thin cloud, masking it can save detector time on low-visibility regions but
may also hide detectable objects.
Keeping it can preserve those detections at the cost of more detector work. Ask your mentor
which tradeoff to prioritize, record the decision, and flag any open assumptions when you present.

| Section | What to show the team |
| --- | --- |
| **Research question** | What should the system predict, and how would the detector use it? Explain the agreed cloud definition and how the system should handle ambiguous pixels or partly covered tiles. Confirm which imagery and bands are available at inference. State a hypothesis you can test. |
| **Papers you read** | Find and read relevant academic papers before the review. For each paper you discuss, link it, summarize what you learned, and name a decision it influenced or a result you would want to verify. List any follow-up reading separately. |
| **Dataset choice** | Find and compare candidate datasets. Explain which you would use for training and evaluation and why. Compare sensors, bands, resolution, scene diversity, mask definitions and quality, and whether you can access and use the data. Identify what differs from the imagery the team expects to process. |
| **Exploratory data analysis (EDA)** | Inspect a real subset before the presentation. Show how many scenes and tiles you inspected, class balance, a histogram of cloud coverage per tile, and images with mask overlays. Include ambiguous or surprising examples and explain how the statistics and examples shaped your plan. |
| **Model and pipeline** | Draw the flow from imagery and preprocessing through the proposed architecture and mask output to the detector decision. Explain your inputs, how the architecture produces a pixel mask, and how you would train it. Compare a simple baseline and two plausible approaches. Explain which you would try first and why. |
| **Benchmark** | Keep tiles from the same scene or related acquisitions in a single split. Explain how you would benchmark each method on the same held-out scenes. Choose pixel metrics and plan plots, such as precision–recall across thresholds or performance by cloud coverage. Explain how you would measure detector work saved after accounting for segmentation runtime, and what labels you would need to measure the effect on detections. |
| **Error analysis** | Plan how you would inspect false positives and false negatives using image, label and prediction overlays. Describe how you would group recurring errors and check which ones hide usable imagery or leave clouds unmasked. Explain what you would change if you saw each pattern. |
| **Research plan** | Order your experiments, identify what data or compute each one needs, and say what result would change your next step. Propose the first baseline run and what it would teach you. |

Show the data statistics and figures you already produced. Mark any benchmark plots or analyses
you intend to produce later as planned. End with the decisions you want the team to help you make.

## 2. Revise after team review

Record feedback from the team, team lead and mentor in a **Revisions** section. For each item,
capture the concern, what you changed or deferred, and why. Share the revised proposal and agree
with your mentor on the baseline, dataset, evaluation and what you will bring back to the team.

## 3. Train, evaluate and present one baseline

After the proposal review, complete one pass through the research loop with the baseline's
published pipeline. Save model changes and tuning ideas for future experiments.

1. **Choose the simplest suitable open-source model.** Use a model with published code for the
   full training and evaluation pipeline. Prefer an implementation that also includes
   visualization tools when the options are otherwise comparable.
2. **Train it on one real dataset you selected.** Keep training under 16 hours on one A100.
   You can use the full dataset if it fits the budget. Otherwise, choose a subset that fits.
3. **Evaluate on held-out scenes.** Plot the metrics from your proposal, such as a
   precision–recall curve or performance by cloud coverage. Compare predictions with ground
   truth using overlays. Show false positives that mask usable imagery and false negatives
   that leave clouds unmasked, and look for recurring conditions in both.
4. **Present the results to the team.** Show the evaluation plots and the false-positive and
   false-negative analysis from this run. Use both to decide what to improve next. Point to
   the plots and error examples that support your proposals, and say how you would measure
   whether each follow-up experiment helped.

Submit the revised proposal with review notes, your results, and steps for reproducing the run.
Include the model code revision, dataset version and split IDs, configuration, and actual
training time.

[Cloud concepts](../../docs/lessons/05-clouds.md) ·
[Segmentation heads](../../docs/reading/dl-segmentation-head.md) ·
[Cloud data](../../docs/reference/DATASETS.md#cloud-segmentation) ·
[Acquisition steps](../../docs/reference/DATASETS.md#acquire-a-working-subset)
