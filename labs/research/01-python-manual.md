# Stage 1 · Draw pandas with Python

<!-- trainee-navigation -->
[← Previous — Original shape-rendering exercise](../../docs/reading/legacy-shape-rendering.md) · [Next → — Stage 1 · Practice the Matt Pocock skills](../../docs/reference/SKILLS_STAGE1.md)
<!-- /trainee-navigation -->

[Development syllabus](../../docs/syllabi/development.md) · [Companion lesson](../../docs/lessons/01-development.md)

## Start here

Use the assigned Python workspace in your pod. Open the inline XML from the [handout](../../docs/reading/legacy-shape-rendering.md) and ask the mentor for any separate panda fixtures. Save and reopen one render as your first check. Bring one valid and one malformed input to review. Bring your code and drawings to your mentor for review. If you get stuck, use the [worked example](../../docs/reference/WORKED_EXAMPLES.md#python-modularity).

## Goal and starting point

Build the parser and renderer specified in [the original Shape Rendering handout](../../docs/reading/legacy-shape-rendering.md).
The point is to practise readable, modular Python and understand the code you write.
Allow about three working days: 24 hours including review.

Use the XML grammar and expected drawings in the handout, including the panda examples.

## How to work

Work in your own pod through VS Code with Python/uv, Artifactory, interpreter and debugger ready.
Use [the internal setup guide](../../docs/setup/GETTING_STARTED_INTERNAL.md) if needed.

Write, debug and refactor the code yourself. You can ask OMP for a hint or an explanation,
for example, “What belongs in a parser?” Keep AI code completion off and write the
implementation, tests and review fixes yourself. Ask your mentor or check the docs when
you need clarification.

As you implement, keep parsing, validation, geometry/data representation and drawing responsibilities
clear. Prefer small, well-named units with explicit interfaces and useful errors. There is no need
to introduce abstractions that do not help the exercise.
See [Writing good code](../../docs/reading/good-code.md) for examples of what to put in an interface
and how to test a boundary case.

## Submit and demonstrate

Use the submission steps below. In the pod, write the drawing to an image file and preview it in VS Code or Jupyter. Record the command and path so the mentor can reopen it.

Submit the required code and drawings with a short run instruction. At review:

- Run representative valid input and malformed input from the original specification.
- Trace one input through the modules and explain one design choice.
- Make a small change yourself, then address the agreed review corrections manually.

Review covers modularity, readability and correctness. No model-training or agent-use report is
required. After review, move on to [Matt Pocock skills](../../docs/reference/SKILLS_STAGE1.md).

<!-- trainee-navigation -->
[← Previous — Original shape-rendering exercise](../../docs/reading/legacy-shape-rendering.md) · [Next → — Stage 1 · Practice the Matt Pocock skills](../../docs/reference/SKILLS_STAGE1.md)
<!-- /trainee-navigation -->
