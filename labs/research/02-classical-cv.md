# Rectify a licence plate and stitch two airborne images

<!-- trainee-navigation -->
[← Previous — Classical CV for plates and airborne imagery](../../docs/lessons/02-classical-cv.md) · [Next → — Machine Learning syllabus](../../docs/syllabi/ml.md)
<!-- /trainee-navigation -->

[CV syllabus](../../docs/syllabi/cv.md) · [Companion lesson](../../docs/lessons/02-classical-cv.md)

## Start here

Use the approved research checkout and the mentor-confirmed [CV fixture subset](../../docs/reference/DATASETS.md#classical-cv-and-lpr-evaluation). Open one annotated plate image and one overlapping pair. Run raw LPR first and inspect the crop coordinates. Bring intermediate overlays and a failure case to the first review. If you get stuck, use the [worked example](../../docs/reference/WORKED_EXAMPLES.md#classical-cv).

## Goal and preparation

Use classical geometry in two existing image-processing tasks. For both, show the intermediate
results that explain how the output was produced, including a failure case.

Read selectively from [the CV syllabus](../../docs/syllabi/cv.md) and
[the practical CV lesson](../../docs/lessons/02-classical-cv.md).
Acquire [the CV/LPR subset](../../docs/reference/DATASETS.md#classical-cv-and-lpr-evaluation) using
[the dataset instructions](../../docs/reference/DATASETS.md#acquire-a-working-subset).

Use the chapters on [Hough voting and projective geometry](../../docs/reading/cv-geometry.md) and [matching and warping](../../docs/reading/cv-matching-motion.md) while working through the two tasks.

## Task 1: rectify a plate before recognition

First run [the supplied raw LPR path](../../docs/reference/COMPONENTS.md#lpr-baseline-and-crop-recognition)
on your subset. Save its output, model hashes and configuration as the comparison baseline.

The detector returns an axis-aligned box, but the plate inside may be tilted or projectively
distorted. Add preprocessing that uses Hough lines to estimate its boundaries, then rectifies it
to a rectangle before recognition. Clarify the integration contract and failure behaviour with product.

Show the input, candidate lines, selected boundaries/corners, transform and resulting crop.
Explain the assumptions and retain failed cases. This stage checks working geometry and sanity;
[part 3](03-evaluation-ml.md) formally evaluates recognition. A straighter-looking plate alone
does not establish an improvement.

## Task 2: stitch two images from one flight

Use two sequential, overlapping airborne images to produce a larger image. Explain the feature
matching and geometric model. Also show an input pair for which reliable stitching is impossible
and explain the failure rather than forcing a plausible output.

Two images are required. Additional images need explicit mentor approval. A full orthomosaic
product and a claim of unmeasured geospatial accuracy are outside this task.

## Submit and explain

Submit bounded MRs with reproducible inputs/configurations and the intermediate visual evidence.
Use the allocated research-agent time to resolve one missing geometric concept, then explain it
independently in the individual session. Keep the saved LPR baseline for the next exercise.

## Handoff to ML

Save per-item IDs, original detector outcomes, raw and processed crop references and fallback reasons. Keep detector misses visible in the original manifest for [paired OCR evaluation](03-evaluation-ml.md).

<!-- trainee-navigation -->
[← Previous — Classical CV for plates and airborne imagery](../../docs/lessons/02-classical-cv.md) · [Next → — Machine Learning syllabus](../../docs/syllabi/ml.md)
<!-- /trainee-navigation -->
