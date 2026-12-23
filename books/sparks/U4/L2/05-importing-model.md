# Importing Your ML Model

:::{learn}
In this activity, you'll integrate the training data into Snap!.
:::

:::{todo}
I wonder about maybe including some sample code snippets - 3 examples: moving a sprite, saying something or making a sound when it sees a sprite, and... something else? -JK 1/21/26

TODO: I still need to work through this project using the text below to make sure it covers everything clearly. --MF, 1/14/26
:::

## Add Your Model to a Project

::::{for-you-to-do}
1. [![Click here to load this file. Then save it to your Snap! account.](../../../../img/icons/load-save.png)](snap:sparks/prog/U4/lab02/teachable-machine.xml&editMode)

2. :::{sidenote}
   :size: big

   You need Snap! to enable JavaScript (another programming language hidden behind the scenes) for this project to work correctly.
   :::

   Enable JavaScript extensions under the Snap! settings menu.

   ```{image} ../../../../sparks/img/U4/lab02/js-extensions.png
   :alt: "image of Snap! settings menu with 'JavaScript extensions' selected"
   :class: indent
   ```

3. In Snap!, locate the script shown below, paste in the model URL you copied at the end of the last activity, and click the script to load the model.

   ```{image} ../../../../sparks/img/U4/lab02/load-model-script.png
   :alt: "set (URL) to (PASTE URL HERE) report (Load Model (URL)) script has attached comment: Paste the URL from Teachable Machine into the first block. Make sure 'JavaScript extensions' is enabled (under settings gear above). Click on this stack to run it."
   :class: indent
   ```

   :::{endnote}
   You should see the text "Model loaded successfully" next to the script. If instead you see a green box with JavaScript code inside it, go back and check that you have enabled JavaScript extensions.
   :::
::::

## Looking at the Code

:::{todo}
TODO: consider what level of detail we want to do this code review at since it is JS. Also need to work through this text more carefully for middle school. --MF, 1/14/26
:::

:::{sidenote}
If you look inside these blocks, you’ll see JavaScript code.
:::

:::{todo}
still to do: `PredictionTable` (and image) need to be renamed with space. Also rename all blocks without caps and replace images and XML. --MF, 1/14/26
:::

- ![Load Model (URL)](../../../../sparks/img/U4/lab02/load-model.png) reads in the classifier model you just built using Teachable Machine.

  :::{todo}
  TODO: consider adding more webcam support. --MF, 1/14/26
  :::

  :::{todo}
  TODO: consider how to address concept of probabilities. Draft at right. --MF, 1/14/26
  :::

- ![predict](../../../../sparks/img/U4/lab02/predict.png) uses inputs from the video and uses the model to get the probabilities of the video input being from each class of images.

{anchor}`vocab-1`

:::{vocab}
:size: full

A **probability** is a measure of how likely an event is to happen. Probability is described using a number from 0 (impossible) to 1 (certain). For example, you might calculate the chance of flipping a coin and getting heads: the probability is 1/2 or 0.5, which is 50%.
:::

:::{sidenote}
:size: big

If "Predict" doesn't turn on your webcam, run the following video block (in Sensing palette) and enable video:

![video (snap) on (Stage)](../../../../sparks/img/U4/lab02/video-snap-on-stage.png)
:::

The ![predict](../../../../sparks/img/U4/lab02/predict.png) block puts the information in two useful lists:

- ![prediction table](../../../../sparks/img/U4/lab02/predictiontable.png) is a table where each row contains a class name and the likelihood that the model thinks this its the right class
- ![prediction](../../../../sparks/img/U4/lab02/prediction.png) is a list of just the probabilities

When you run the ![predict](../../../../sparks/img/U4/lab02/predict.png) block, the video will turn on and the model's guesses about what the camera is seeing (the probabilities of it being from each class) will populate on the Snap! stage (you can turn off one or both lists by going to Variables and unchecking them).

:::{for-you-to-do}
4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) For your model, what would you set as a “high enough” probability that shows you’re identifying the correct class?
:::

:::{if-time}
:open:

5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) If you add up all the probabilities at any moment, what will you get?
:::

:::{learn}
In this activity, you imported your trained model into Snap!.
:::
