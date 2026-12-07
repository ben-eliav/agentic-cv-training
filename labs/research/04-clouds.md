# Cloud segmentation research project

An object detector spends time processing parts of satellite images it cannot see through.
Design a cloud segmentation system that helps decide where the detector should run. Start a new
project from scratch. Your main deliverable is a research proposal you present to the team.
After the review, revise it and implement one small part on real data.

## 1. Prepare and present your proposal

Bring a short deck or written proposal with the following sections. Make a recommendation and
explain the evidence behind it.

| Section | What to show the team |
| --- | --- |
| **Research question** | What should the system predict, and how would the detector use it? Define what counts as cloud and what to do with ambiguous pixels or partly covered tiles. Confirm which imagery and bands are available at inference. State a hypothesis you can test. |
| **Papers you read** | Find and read relevant academic papers before the review. For each paper you discuss, link it, summarize what you learned, and name a decision it influenced or a result you would want to verify. List any follow-up reading separately. |
| **Dataset choice** | Find and compare candidate datasets. Explain which you would use for training and evaluation and why. Compare sensors, bands, resolution, scene diversity, mask definitions and quality, and whether you can access and use the data. Identify what differs from the imagery the team expects to process. |
| **Exploratory data analysis (EDA)** | Inspect a real subset before the presentation. Show how many scenes and tiles you inspected, class balance, a histogram of cloud coverage per tile, and images with mask overlays. Include ambiguous or surprising examples and explain how the statistics and examples shaped your plan. |
| **Model and pipeline** | Draw the flow from imagery and preprocessing through the proposed architecture and mask output to the detector decision. Explain your inputs, how the architecture produces a pixel mask, and how you would train it. Compare a simple baseline and two plausible approaches. Explain which you would try first and why. |
| **Benchmark** | Keep tiles from the same scene or related acquisitions in a single split. Explain how you would benchmark each method on the same held-out scenes. Choose pixel metrics and plan plots, such as precision–recall across thresholds or performance by cloud coverage. Explain how you would measure detector work saved after accounting for segmentation runtime, and what labels you would need to measure the effect on detections. |
| **Error analysis** | Plan how you would inspect false positives and false negatives using image, label and prediction overlays. Describe how you would group recurring errors and check which ones hide usable imagery or leave clouds unmasked. Explain what you would change if you saw each pattern. |
| **Research plan** | Order your experiments, identify what data or compute each one needs, and say what result would change your next step. Propose the smallest experiment you could run after the review and what it would teach you. |

Show the data statistics and figures you already produced. Mark any benchmark plots or analyses
you intend to produce later as planned. End with the decisions you want the team to help you make.

## 2. Revise after team review

Record feedback from the team, team lead and mentor in a **Revisions** section. For each item,
capture the concern, what you changed or deferred, and why. Share the revised proposal and agree
with your mentor which part you will implement, how you will check it, and what you will show.

## 3. Build and demo a small proof of concept

Use a small real subset of a dataset you chose. Implement one runnable piece of the revised plan.
This could be an initial model on a few scenes or a standalone component, such as a
mask-to-tile decision evaluated on annotated imagery. Pick a scope that fits your time budget.

Demonstrate an input, the output, and one measured check tied to the proposal. Show a failure
case or a limitation you observed. If you fit or tune a model, evaluate it on held-out scenes.
Submit the revised proposal with review notes, your code or notebook, the dataset version and
subset IDs, and the command or steps needed to reproduce the demo.

[Cloud concepts](../../docs/lessons/05-clouds.md) ·
[Segmentation heads](../../docs/reading/dl-segmentation-head.md) ·
[Data acquisition](../../docs/DATASETS.md#cloud-segmentation)
