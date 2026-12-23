# Making a Kaleidoscope

:::{learn}
**In this project,** you will build an app that lets you draw like a kaleidoscope.

```{image} ../../../../img/1-introduction/topic1-kaleidoscope.gif
:alt: "Kaleidoscope Activity"
:class: indent
```
:::

One sprite is following the mouse. Three other sprites are reflecting the movement of that sprite in slightly different ways.

::::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U2-Kaleidoscope"</span>![Create a new project called U2-Kaleidoscope](../../../../img/icons/new-project-called.png)
   :::

2. ```{image} ../../../../img/2-complexity/draggable-check-box.png
   :alt: "draggable box checked"
   :class: imageRight
   ```

   First, create and test code to make the first sprite follow the mouse and draw a line tracing its path.

   1. Use an *event* to trigger the kaleidoscope behavior so that users don't have to open each sprite and click each script to start the drawing.
   2. Make the sprite draw only when the mouse is down (You'll need to uncheck the "draggable" box so Snap!&nbsp;doesn't think you are trying to drag the sprite when you click.)

   ::::{endnote}
   :::{dropdown} Need a reminder?
   You learned how to make the sprite follow the mouse in [Unit 1 Lab 5 Page 1: Sprite Following the Mouse](../../1-introduction/5-follow-the-leader/1-following-sprites.md). You learned how to detect an event on [Unit 1 Lab 1 Page 1: Programming a Game](../../1-introduction/1-building-an-app/1-start-your-first-snap-app.md). And you learned how draw only when the mouse is down by using `if else` with `mouse down?` in [Unit 2 Lab 3 Page 1: What's a Predicate?](../3-predicates/1-what-is-predicate.md).
   :::
   ::::

3. Create a second sprite that mirrors the movement of the first one.

   :::::{endnote}
   One way to create the second sprite is to duplicate the first one and modify it. Right-click the sprite-button in the sprite corral (in the lower right of the Snap! window), and select "duplicate" from the context menu that appears. The new sprite will have the same scripts as the original, which is why duplication is easier than creating new sprites from scratch.

   ::::{dropdown} Need a hint about making the second sprite mirror the first one?
   You'll want the second sprite *either* to go to the same *x*-position and the inverse *y*-position *or* to go to the inverse *x*-position and the same *y*-position.

   :::{dropdown} Need another hint?
   Use ![(-1) × (mouse x)](../../../../img/2-complexity/inverse-mouse-x.png) inside ![go to x: () y: ()](../../../../img/blocks/go-to-x-y.png).
   :::
   ::::
   :::::

4. Test your code and debug any problems.

   :::{endnote}
   You may wish to use an event (such a pressing the "c" key) to tell the program to clear the stage and stop all scripts. This will make testing and debugging easier.
   :::

5. Create two more sprites that mirror the two you have.

   :::{endnote}
   If your second sprite mirrored the first horizontally, then the third and fourth sprites should mirror those vertically, and vice versa.
   :::
::::::

::::{if-time}
6. Experiment with some of the following ideas, or make up your own changes to the kaleidoscope.

   - Change the pens:

     :::{sidenote}
     :size: big

     You learned about `set pen color` and `set pen size` on [Unit 1 Lab 3 Page 1: Exploring Motion](../../1-introduction/3-drawing/1-exploring-motion.md).
     :::

     - Add some colors.
     - Adjust the pen sizes.

   - Create more sprites:

     - Add new sprites that use `mouse x` as the *y* input and `mouse y` as the *x* input.
     - Add new sprites that are shifted some distance away from another sprite.

   - Create variations of your own.
::::
