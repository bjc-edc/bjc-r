# Building Your ML Project

:::{learn}
In this activity, you'll complete your AI project!
:::

:::{todo}
TODO: Do we need to have them set up the camera as we probably did in U1L4? --MF, 1/14/26
:::

:::::{for-you-to-do}
1. Build your project!

   ::::{endnote}
   One approach is have the program trigger different events depending on which image class is detected. Another is to use the probabilities directly in your code (For example, you could use it as the position, rotation amount, or volume.)

   :::{comment}
   from [go.edc.org/Snap-teachable-machine-sample](http://go.edc.org/Snap-teachable-machine-sample)
   :::

   You may find it helpful to review the Snap! project from the example video shown on Activity 1 or to review this example code that uses the model's prediction to decide whether to move the sprite up, to the right, or back to the lower left.

   :::{dropdown} this example code
   ![when (space) key pressed; repeat until (key (x) pressed?) {if (item (3) of (Prediction) > .9) {go to x: (-200) y: (-140)}; change x by (2 × item (2) of (Prediction)); change y by (2 × item (1) of (Prediction))}](../../../../sparks/img/U4/lab02/teachable-machine-code.png)
   :::
   ::::

2. Test your project with different input images, or have someone else test it out.

3. If needed, make improvements. You can even go back to Teachable Machine and re-train your model and get a new URL if you need to and have time.
:::::

:::{learn}
In this activity, you built a simple project to control the program by having the program detect images in front of the camera.
:::
