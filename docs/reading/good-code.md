# Writing good code

<!-- trainee-navigation -->
[← Previous — NumPy, Pandas, data contracts and visual exploration](arrays-data.md) · [Next → — Types, decorators, concurrency and interactive experiments](python-tools.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

A teammate reviewing a change should be able to predict what the code does, find where a rule belongs, and check that changing it preserves the rest of the behavior. The same applies to a coding agent working with a limited slice of the repository. Start with names and contracts, then use tests and automated checks to verify the behavior that matters.

<details>
<summary>Jump to a concept</summary>

- [Clean-code fundamentals and the original talks](#clean-code-fundamentals)

- [Make the contract visible](#make-the-contract-visible)

- [Hide complexity behind a small interface](#hide-complexity-behind-a-small-interface)

- [Test the behavior that could break](#test-the-behavior-that-could-break)

- [Software fundamentals in the age of AI](#software-fundamentals-in-the-age-of-ai)

</details>

<a name="clean-code-fundamentals"></a>

## Clean-code fundamentals and the original talks

The original training outline pairs two Uncle Bob talks with the shape-rendering exercise. Use them as the starting point for studying readable code and disciplined improvement. The explanations below apply clean-code principles to this course's Python work. [First original talk](https://youtu.be/7EmboKQH8lM) · [Second original talk](https://youtu.be/2a_ytyt9sf8)

Code is read whenever someone diagnoses a bug, changes a requirement or reviews an implementation. Each unclear name, hidden dependency and duplicated rule adds a question the reader must answer before making a safe change. Good coding practice reduces that investigation. You should be able to follow a normal input through the program and identify where a change belongs.

### Choose names that explain intent

A name should help the reader predict what a value means or what a function does. Compare `d`, `elapsed_time` and `elapsed_seconds`. The last name answers both the meaning and unit questions. Use the same word for the same concept throughout a feature, so a saved annotation does not become a label, record and object without an explained distinction.

Verbs help describe actions, such as `load_annotations` and `save_render`. Predicates such as `is_inside_image` suggest a Boolean answer. A vague name such as `process_data` often signals that the function's responsibility needs more thought. Rename after understanding its callers, then follow those callers to check that the new name fits every use.

### Give each function a coherent job

A function has a coherent job when its steps serve one purpose at a consistent level of detail. A top-level rendering operation might load shapes, draw them and save the image. Each of those steps can have a meaningful contract. Mixing that overview with XML attribute extraction and pixel arithmetic makes the reader switch between workflow and implementation details.

Extract a function when the name explains a meaningful operation, the operation has its own assumptions, or callers need to reuse it. Keep closely related calculations together when splitting them would force the reader to jump between files to understand one formula. Small functions work well when their boundaries explain the program. Function length alone gives little evidence about those boundaries.

Ask what you would need to explain in a function's docstring. If it loads a file, repairs missing values, updates a global cache and draws an image, several independently changing decisions are bundled together. Identify which caller needs each operation before choosing the new boundaries.

### Make arguments and side effects predictable

A call such as `render(shapes, True, False)` makes the reader look up two flags. Named arguments such as `render(shapes, antialias=True, show_labels=False)` expose their meaning. When a flag selects substantially different jobs, consider separate operations with names that describe each job. Several arguments that always travel together may represent a domain object, such as an image's dimensions, but first check whether the same concept already exists in the code.

A side effect changes something outside the returned value. Saving a file, modifying a list supplied by the caller and updating a cache are all side effects. A function named `box_area_px2` is easiest to reason about when it only computes an area. If it also changes the coordinates in place, the next caller sees different data. Make mutation part of the interface when it is needed, and check repeated calls and shared inputs.

### Keep responsibilities together and dependencies explicit

The single-responsibility principle asks which reason would cause a unit to change. In the renderer, an XML grammar change belongs with parsing, a coordinate convention belongs with geometry, and a new output format belongs with image writing. Keeping those decisions in clear places makes a future change easier to locate and review.

A class is useful when related operations maintain meaningful state or invariants over time. A function can express a stateless calculation directly. Before introducing a base class or interface, identify the actual variation callers need to support. For example, two existing output backends may justify a shared drawing interface. Check that callers can use either backend with the same coordinate and error conventions.

### Give each rule one place to change

Duplication becomes costly when two copies express the same business rule and must change together. If the preview and exporter both convert inclusive coordinates, fixing one copy can leave saved results inconsistent with the screen. Put the conversion in a shared operation with a clear contract and test both consumers.

Similar-looking code may implement different rules. A display threshold and an evaluation threshold can have different owners and purposes even if both currently equal 0.5. Understand why the values match before replacing them with one shared setting. An abstraction should make the intended relationship explicit.

### Replace magic numbers with named decisions

A magic number is a literal whose meaning or reason is hidden at its use site. Imagine a labeling application with a preview and an export command. The following illustrative snippets live in different files in the same repository.

```python
# preview.py
def preview_accepts(score):
    return score >= 0.5

# export.py
def export_accepts(score):
    return score >= 0.5
```

The team agrees that preview and export should show the same accepted detections. Someone lowers the preview threshold to `0.3` to inspect weaker predictions and forgets the exporter. A detection scored `0.4` now appears in the UI and disappears from the exported dataset. Each function can pass its own tests while the user's complete workflow loses a record.

First make the policy explicit. If both consumers must agree, load one threshold for the run and pass it to the shared selection operation. If users need different thresholds, give each setting a purpose-specific name and show the difference in the workflow. Naming a constant `THRESHOLD` in two files still leaves two independently editable copies.

```python
def accepts_detection(score: float, minimum_score: float) -> bool:
    return score >= minimum_score

# The application loads this once and supplies it to both consumers.
minimum_score = 0.3
assert accepts_detection(0.4, minimum_score)
```

Include units in names such as `timeout_seconds`, `max_image_width_px` and `retry_delay_ms`. A value of `1000` is hard to review when one library expects seconds and another expects milliseconds. Preserve the conversion at their boundary. Familiar mathematical values can stay beside the formula when their meaning is clear, such as dividing by 2 to calculate a midpoint.

### Make string values part of a defined contract

Magic strings cause similar failures. Imagine a worker that writes `"completed"` into a job record while a dashboard checks for `"complete"`. The job finishes, but the dashboard keeps offering a retry. If retrying creates another output, a spelling disagreement becomes duplicate work.

```python
from enum import StrEnum

class JobStatus(StrEnum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"

stored_status = "completed"
status = JobStatus(stored_status)
assert status == JobStatus.COMPLETED
```

The enum gives Python callers a shared vocabulary, and constructing it at the input boundary rejects unknown values. A frontend in another language also needs the same API schema and a contract check. Trace a value through the writer, saved record, API response and reader before renaming it. If older records contain a previous spelling, define how the reader or a migration handles them. Changing the constant alone leaves those records behind.

This repository already defines concrete meanings for annotation labels and saved records. Consult those definitions before inventing another representation. [Local data and artifact contracts](../DATA_FORMATS.md)

### See how mixed responsibilities spread a change

Consider an illustrative service function named `process_image`. It reads an HTTP upload, decodes image bytes, loads a model, performs inference, filters scores, writes database rows and builds an HTTP response. Adding a command-line batch importer now requires either copying most of that function or manufacturing an HTTP request just to reuse it.

The single-responsibility principle helps identify the sources of change. HTTP request rules change with the API. Model loading changes with the inference backend. Database writes change with storage requirements. Selection rules change with product decisions. When these decisions share a function, changing one requires understanding and testing all the others.

| Boundary | Responsibility | How a caller uses it |
| --- | --- | --- |
| HTTP or command-line adapter | Read arguments and translate errors into the interface's response format. | Pass an image and explicit options to the application operation. |
| Application operation | Coordinate inference, selection and saving for one requested job. | Return a result with its saved identity and outcome. |
| Inference component | Own the model lifecycle and produce detections with a documented coordinate convention. | Receive image data and return detection records. |
| Selection policy | Decide which detections qualify under the supplied rule. | Use the same policy for consumers that promise the same selection. |
| Repository or storage adapter | Save and reload records according to the persistence contract. | Return durable IDs or report a storage failure. |

The application operation still coordinates several steps because completing one job is its responsibility. The boundaries let each step hide its implementation details. Both HTTP and batch entry points can call the same application operation. A selection test can use a few detection records, while an integration test checks that a submitted job can be saved, reloaded and consumed.

Modularity depends on these contracts and dependency directions. Moving a large function into five files still leaves it coupled if every file reads the same mutable globals or imports the HTTP request object. Follow one proposed change through the imports and arguments. A storage change should have a clear place to start, and its effects on callers should be visible in the contract.

### Review a change across the whole workflow

The failures above are representative examples of repository maintenance. To catch the threshold mismatch, submit a detection scored between the old and new thresholds, inspect the preview, export it and reload the exported record. To catch the status mismatch, finish a job and read its persisted status through the dashboard's API. To check a modularity improvement, run the same application behavior through the existing entry point and the new batch caller.

During review, ask which files must change together, which stored values must remain readable and which consumer will reveal a disagreement. These questions turn “clean up the code” into a specific improvement with observable results.

### Use comments and errors to preserve meaning

A comment that says “increment the upper bound” beside `x_max + 1` repeats the expression. Explaining that the source format includes its final pixel preserves the reason for the conversion. Keep comments about assumptions and constraints close to the code that relies on them, and revisit them when the behavior changes.

Errors are part of the interface. An empty annotation list can mean an image was inspected and contains no objects. Returning that list after a failed file read would erase the distinction between successful inspection and missing data. Let the failure reach a caller that can handle it, with enough context to identify the file or record. Catch exceptions where you can recover, add useful context or present the failure to the user.

### Refactor in small steps with observable behavior

Refactoring improves the structure while preserving the agreed behavior. Begin by recording an example that works and a failure case. Rename an unclear variable, extract one coherent operation, or consolidate one duplicated rule, then rerun the relevant checks. Small steps make it easier to find which edit caused a regression.

For a renderer, compare the saved and reopened output as well as the intermediate shape representation. For an input reader, check malformed input and a valid edge case. When the task intentionally changes behavior, write down the new expected result so reviewers can assess the change. The later testing section demonstrates this with a threshold boundary.

### Discuss the talks using your own code

Pause the talks when a principle reminds you of a function you have written. Identify the reader's difficulty, propose a small improvement, and explain how you would verify it. Use these questions with a mentor after working through the examples below.

- Which name currently requires someone to inspect its implementation to understand its meaning?

- If the input file format changes, which functions should change, and what currently couples them to drawing?

- Does any calculation mutate an input or perform file access that its caller might overlook?

- Where do two consumers implement the same rule, and which check would expose disagreement?

- What valid boundary case and failure case would you run after the next refactoring?

## Make the contract visible

Suppose a detection report needs the area of a bounding box. The first version makes the reader decode four positions in a tuple. The second version names the positions and states the coordinate convention and units at the function boundary. Both compute the same area for a valid box.

```python
def area(b):
    return (b[2] - b[0]) * (b[3] - b[1])
```

```python
def box_area_px2(box: tuple[int, int, int, int]) -> int:
    """Return square pixels for a validated (x_min, y_min, x_max, y_max) box.

    The upper bounds are exclusive.
    """
    x_min, y_min, x_max, y_max = box
    width_px = x_max - x_min
    height_px = y_max - y_min
    return width_px * height_px
```

For `(10, 20, 13, 22)`, the box covers columns 10 through 12 and rows 20 through 21, so the area is 6 square pixels. Including both upper bounds would give 12. The signature expects four integers, and the docstring gives their order and meaning. Validate external coordinates where they enter the program so the area calculation can assume the bounds are ordered.

Use names for domain meaning, such as `width_px` and `min_score`. Use docstrings for assumptions callers need, such as coordinate order, units, raised errors and output shape. Use comments for the reason behind a choice, such as a compatibility constraint that explains an otherwise surprising conversion.

## Hide complexity behind a small interface

In the shape renderer, parsing interprets the input format, validation checks the values, and drawing uses validated geometry. A renderer that accepts shapes can work with an XML reader today and another format later. If drawing code reads XML attributes directly, adding a new input format also requires changing how the renderer works.

### Convert a bounding box at the input boundary

Suppose an older annotation file stores the last covered pixel in each direction, while the rest of the program uses exclusive upper bounds. After the reader parses four integers, convert them once where the box enters the program. Keep file parsing and image-bound checks with the reader, which knows the image dimensions and can report which record failed.

```python
def inclusive_box_to_exclusive(
    box: tuple[int, int, int, int],
) -> tuple[int, int, int, int]:
    """Convert inclusive pixel indices in (x_min, y_min, x_max, y_max) order."""
    x_min, y_min, x_max, y_max = box
    if x_max < x_min or y_max < y_min:
        raise ValueError(f"Box bounds are reversed for {box}")
    return x_min, y_min, x_max + 1, y_max + 1
```

| Inclusive input | Expected result | What the case checks |
| --- | --- | --- |
| `(10, 20, 12, 21)` | `(10, 20, 13, 22)`, area 6 | The conversion advances both upper bounds. The resulting crop spans 2 rows and 3 columns. |
| `(10, 20, 10, 20)` | `(10, 20, 11, 21)`, area 1 | Equal inclusive endpoints represent one pixel. |
| `(12, 20, 10, 21)` | `ValueError` | A reversed bound produces an actionable error. The caller can add the record's ID. |

The cropper and `box_area_px2` both take the converted box. When a new reader is added, verify an output from one of those consumers as well as the converted tuple. Derive the expected output by counting pixels by hand so the check can catch an error shared across the implementation.

A **deep module**, in John Ousterhout's terminology, handles substantial work behind a simple interface. For example, an image loader can expose `load_rgb_image(path)` and handle decoding and color conversion internally. Its contract tells callers what array they receive and how a failed read is reported. Callers can use that contract without studying the decoder or coordinating each step themselves. A helper that just forwards the same arguments to a decoder adds a step for the reader while hiding little.

Trace one valid input and one malformed input through the capstone. Identify where each gets interpreted, where invalid geometry is rejected, and which code would change if the input format changed. Try the same reasoning with the existing interactive example. [Code design playground](../playgrounds/design-patterns.html)

## Test the behavior that could break

Suppose a detector should keep scores of at least `0.5`. This rule includes the boundary value itself.

```python
def keep_detection(score: float) -> bool:
    return score >= 0.5

assert not keep_detection(0.49)
assert keep_detection(0.50)
assert keep_detection(0.51)
```

Either of the outer cases executes the return line and contributes to **line coverage**. Both would still pass if someone changed `>=` to `>`. The assertion for `0.50` checks the specific behavior that would regress.

**Mutation testing** temporarily makes small code changes like this and reruns the tests. If an assertion fails, the tests detected that mutation. If the suite still passes, investigate whether a behavior is missing from the tests or the mutation is equivalent under the module's contract. Repeated test runs take time, so try it on a focused module first. An agent can propose a test for a surviving mutation, and a reviewer can check that its expected result matches the intended behavior.

Try the same reasoning on the box converter. Changing `x_max < x_min` to `x_max <= x_min` still rejects reversed coordinates and still accepts the larger valid box. The one-pixel case catches the regression because equal endpoints are valid in the source format.

### Self-check

Suppose a mutation raises the threshold to `0.6`. Which assertions would fail? Would line coverage change?

<details>
<summary>Show answer</summary>

The assertions for `0.50` and `0.51` would fail. The assertion for `0.49` would still pass. The return line is executed in either version, so line coverage is the same when all cases run.

</details>

## Software fundamentals in the age of AI

Matt Pocock talks with Robert C. Martin (Uncle Bob) about keeping software understandable as coding agents make changes. [Watch Uncle Bob on Software Fundamentals in the Age of AI](https://www.youtube.com/watch?v=zcLPGC-tvgk)

### Give agents code they can reason about

Martin describes agents repeatedly fixing bugs and breaking already working behavior as complexity accumulated. Deep modules help because a human or agent can understand a stable contract and its tests without loading every implementation detail. Make permitted dependency directions explicit. For example, a test or import checker can verify that the geometry module stays independent of the drawing library.

### Turn verifiable requirements into automated checks

Skills and `AGENTS.md` explain the project and how to work in it. Repeatable checks in continuous integration (CI) verify specific properties of the delivered code. Keep the written guidance focused on intent, conventions and constraints that a tool cannot infer.

| Check | What it tells you | Example |
| --- | --- | --- |
| Formatters and linters | Formatters apply a consistent layout. Linters flag configured issues in the source. | Ruff can flag an unused import. A behavior test checks the effect of a coordinate conversion. |
| Regression tests | Selected inputs still produce their expected outputs or errors. | A one-pixel annotation produces a one-pixel crop. |
| Coverage and mutation testing | Coverage shows what ran. Mutation testing checks whether assertions detect selected changes in behavior. | A threshold comparison can have full line coverage while a wrong decision at exactly `0.50` goes undetected. |
| Dependency rules | Imports follow the permitted direction between modules. | The file reader can use geometry helpers. An import of the reader from geometry would fail the check. |
| Complexity analysis | Functions with many control-flow paths deserve a closer look. | If one function branches on file format, coordinate convention and drawing backend, inspect whether the decisions belong in separate modules. |

Martin discusses **CRAP** (Change Risk Anti-Patterns), a score that combines cyclomatic complexity, a measure of how many independent control-flow paths a function has, with test coverage. With complexity `C` and coverage `p` expressed as a fraction, the score is `C**2 * (1 - p)**3 + C`. A function with complexity 5 scores 6.6 at 60% coverage and 5 at full coverage. The score helps identify functions to inspect. Martin's preferred thresholds reflect his own experiments.

For this training repo, dependency checks on an agreed boundary and targeted mutation testing on important behavior are promising experiments. Complexity checks on changed functions can guide review. A blanket coverage target would still leave the team responsible for checking whether its assertions capture the intended behavior. [Current repository CI checks](../../.github/workflows/ci.yml)

### Review small changes and judge the result

Give implementation and review distinct responsibilities. A reviewer starting with fresh context can inspect the agreed behavior, changed code and evidence without inheriting the implementer's assumptions. The handoff takes time, so give each role a focused task and pass along the requirements and reproducible checks.

For the box example, give the implementer both coordinate conventions and the expected one-pixel result. Give the reviewer the same contract, the diff and the test command. The reviewer can check the public reader with an unseen input, follow the box to the cropper, and confirm that existing inputs still work.

Correctness, simplicity, maintainability, testability and sound architecture are outcomes to verify. In test-driven development (TDD), you write a failing test for a small behavior, make it pass, then improve the design while tests stay green. Martin allows an agent flexibility in when it writes those tests as long as the delivered behavior and checks meet expectations.

Faster implementation makes it cheaper to try a small change and revise it after feedback. Humans still decide what the software should do, where module boundaries belong and which trade-offs to accept. For example, a human defines which coordinate convention the renderer promises callers. An agent can then implement and test the conversion in a focused change. Junior developers build that judgment by writing, debugging and reviewing code themselves. [Manual Python capstone](../../labs/research/01-python-manual.md)

<!-- trainee-navigation -->
[← Previous — NumPy, Pandas, data contracts and visual exploration](arrays-data.md) · [Next → — Types, decorators, concurrency and interactive experiments](python-tools.md)
<!-- /trainee-navigation -->
