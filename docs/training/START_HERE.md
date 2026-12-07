# Start here

Welcome to our team! So glad to have you here with us, there are a few things we need you to
know and know how to do before you will start helping us beat all the bad guys and save
humanity.

If you’ve written code in a university course, you have enough to get started.

## First, get a place to work

For starters, you will need a pod to work on. What is a pod? How do you create one? Why do you
even need one? All of that will be explained in the [workspace setup
guide](../../labs/research/00-installations.md).

## 1 · Development

After you have everything set up, we will start by making sure you have a good baseline for how
decent code should look like by writing Python code with your actual fingers - yes! you will
type code, I know! so exotic. don't worry, we won't make you do it ever again unless our evil AI
overlords will make us do it.

So we will start with the fundamentals of good code writing in [Uncle Bob's Clean Code
lessons](https://www.youtube.com/watch?v=7EmboKQH8lM). You will learn about design patterns,
magic strings, good naming, what makes code good - readable, zero-shot understandability, single
functionality, modularity and [what all of those fancy words actually mean in
practice](../lessons/01-development.md#writing-code-someone-else-can-read). And then you will
draw pandas! so exciting! [Try the panda exercise.](../../labs/research/01-python-manual.md)

Once you've shown your Python to your mentor, it's the coding assistant's turn. You'll
[try the team's favorite ways of working with it](../reference/SKILLS_STAGE1.md). Ask it how
it would test your code, then try one of its suggestions and see what it catches.

Then you'll work on the app we use to mark things in images. Imagine trying to fit a box
around a long object that's pointing diagonally across a photo. Rotate the box and it fits
more closely. That helps when several objects are close together. You'll [give people a few
more ways to draw around things](../../labs/research/01-polygons.md), then [put a model behind
the app](../../labs/research/01b-sam2-service.md) so it can suggest an outline they can edit.
You'll set up that first service yourself and follow a request from the picture to the saved
outline. The [Development syllabus](../syllabi/development.md) has the full sequence.

## 2 · Computer Vision

Ever tried to read a license plate in a photo taken from the side? You can tilt your head,
but the computer has to work with the picture it got. You'll look for the edges of the plate
and [stretch it back into a rectangle](../../labs/research/02-classical-cv.md#task-1-rectify-a-plate-before-recognition).
Save what the plate reader could read before you changed anything. We'll want that in a minute.

Next, [make one picture out of two photos from the same flight](../../labs/research/02-classical-cv.md#task-2-stitch-two-images-from-one-flight).
Pick a spot you can see in both photos. How would your code figure out that it's the same place
when it looks a little different in each one? Bring a pair that lines up and a pair that gives
you trouble. Being able to point at where it went wrong is part of the exercise. The [Computer
Vision syllabus](../syllabi/cv.md) has the geometry, reading and videos for both jobs.

## 3 · Machine Learning

Remember that plate you straightened? It looks better. Great. Can the reader actually get more
plates right? [Put the two versions side by side](../../labs/research/03-evaluation-ml.md#task-1-did-plate-rectification-help)
on the same fresh examples, including the awkward ones. If the original does better on a kind
of image your change was meant to help, that's worth finding out now.

Then you'll train two small models. One looks at a few frames of the same object and [decides
whether it's moving](../../labs/research/03-evaluation-ml.md#task-2-classify-tracklet-motion).
The other learns [when to trust a box the detector drew](../../labs/research/03-evaluation-ml.md#task-3-rescore-frozen-detections).
Compare each model to a simpler approach and pick a mistake you'd want to show a teammate.
What did the model see, and what did it miss? The [Machine Learning syllabus](../syllabi/ml.md)
is where you'll find the tools for answering that fairly.

## 4 · Deep Learning

Remember the diagonal boxes from Development? This time, [get a detector to draw those boxes
for you](../../labs/research/04-oriented-detection.md). Try it on a crowded satellite image and
see when the angle makes a difference. You'll also [propose a way to spot clouds in satellite
images](../../labs/research/04-clouds.md). If a cloud covers half the picture, where would you
ask the detector to look? The proposal is your chance to say how you'd test your answer.

Then down to earth. Take ten seconds of video from an ordinary camera. Is there a road? Are we
indoors or outdoors? Is there only sky? [Build something that can answer those questions](../../labs/research/05-video.md)
and show it a clip it hasn't seen before. You'll also [get one model to help label a batch of
frames](../../labs/research/05b-rabbitmq-sam3-detector.md), check a sample of its labels, then
use the batch to train another model. What happens if the work stops halfway through? You'll
make it pick up where it left off.

For the [handover](../../labs/research/06-handover.md), give a teammate a notebook they can run
with a new clip in a clean workspace. Watch what happens when they're the one pressing Run.
The [Deep Learning syllabus](../syllabi/deep.md) has the readings, videos and exercises for the
whole stage.

## Plan your time

Want to see the whole course before you start? The [training index](../TRAINING_INDEX.md)
puts all four syllabi and the study and viewing estimates on one page. When you're figuring
out what to do this week, use the [practical work and exercise index](EXERCISE_INDEX.md).
It shows what to do in order, what to hand in and where to leave time for mentor feedback.

## Learn as you go

If a lab sends you looking for the idea behind a step, open the [chapter index](../reading/chapter-index.md)
or the videos in your syllabus. If you can already explain the idea and work through a fresh
example, go spend that time on something new. Stuck? [Ask the coding assistant to walk through
an example](../reference/RESEARCH_WITH_AGENTS.md#when-you-get-stuck), then try one yourself and
see if the explanation holds up. Use the team's approved tools and models for team code and
data. Each exercise tells you which parts to do by hand.

Ask your mentor if you're missing access or examples. The [setup guides](../setup/README.md)
help you get unstuck, the [dataset catalog](../reference/DATASETS.md) tells you what each
exercise uses, and the [local demo](../reference/BASELINE.md) gives you a place to rehearse.

## When you're ready to show your work

You'll have two mentor conversations per stage. Bring one result you checked, one thing you can
explain in your own words and a question you'd like to work through together. That weird case
you almost left out of the demo? Bring it along. Try a fresh input and reopen anything you
saved before you share it. The [mentor session guide](../mentor/READING_AND_SESSIONS.md#two-conversations-for-each-part)
explains what you'll cover.
