# Sprite Following a Sprite

:::{todo}
Brian, the solution file needs to be updated for the new version of TELL (see [relevant piazza post](https://piazza.com/class/h8yx482idav52y?cid=1733)), and the problem that includes TELL (the solutions appear to use broadcast instead). --MF, 11/6/17
:::

:::{learn}
**On this page,** you will change the script so that the sprites don't move forever, but only until they touch.
:::

:::::{for-you-to-do}
1. Change **Follower**'s code to point towards **Leader** only until it is touching **Leader**. (The following instructions show how.)

   1. Select **Follower** by clicking its button below the stage.

   2. Replace the `forever` block with a `repeat until` block.

   3. Drag ![touching ()?](../../../../img/blocks/touching.png) into the hexagonal space in the `repeat until` block. Set it to repeat until it is `touching` **Leader**.

      ::::{endnote}
      :::{dropdown} Click for a video of this code being built.
      ![Animation of changing Follower's code to point towards Leader only until it is touching Leader. The original script is: when 'greenflag' clicked { forever { point towards (Leader) } } The Control palette is open, and the programmer scrolls down and drags out the 'repeat until' block. The programmer moves 'point towards (Leader)' from 'forever' into 'repeat until' and returns 'forever' to the palette. They then change to the 'Sensing palette', drag 'touching (mouse-pointer)?' into the input slot of 'repeat until', and select 'Leader' from the 'touching?' input slot drop-down menu. The resulting script is: when 'greenflag' clicked { repeat until (touching (Leader)) { point towards (Leader) } }](../../../../img/1-introduction/replacing-code.gif)
      :::
      ::::

2. Do the same for **Leader**. Change its code to follow your mouse only until it is `touching` **Follower**.

3. Test your program to see if it does what you want:

   - When you click <img src="../../../../img/1-introduction/green-flag_button.png" alt="green-flag button" height="1.6em">, **Leader** (the gray one) should follow your mouse and **Follower** should keep turning to face **Leader**.
   - If you bring **Leader** close enough to touch **Follower**, both sprites should stop moving.

4. So far, **Follower** *points* toward **Leader**, but doesn't *move* toward it.

   1. Add a line of code to **Follower**'s script so that it chases **Leader**. Here's the idea:

      :::{sidenote}
      Fill the input slot in the `move` block with a small number so **Follower** doesn't catch **Leader** too quickly.
      :::

      ```{image} ../../../../img/1-introduction/move-tiny.png
      :alt: "when green flag clicked: repeat until (touching (Leader)?) { point towards (Leader) move () steps ← Comment: Type a small value in this empty input slot. }"
      :class: indent
      ```

   2. What happens if the sprites are already touching? That is, what happens if you drag one sprite on top of the other and then click the green flag? Why?

      {ap-standard}`AAP-2.K.5`

   3. Experiment. What happens if the input to `move` is 0?

      {ap-standard}`AAP-2.K.4`

   {anchor}`vocab-1`

   :::{vocab}
   :size: full

   \: **Infinite Loop**

   When a program keeps running forever, that's called an **infinite loop**.
   :::
:::::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

{ap-standard}`AAP-2.K.3`

::::{sidenote}
:size: big

:::{div}
:class: pseudop

The language used on the AP Exam doesn't allow spaces in names of inputs (such as {var}`number of fish`) or in programmer-defined procedures (such as `mouse y`, which isn't built into their language). So this example translates them to `numFish` and `MouseY()`.
:::

:::{div}
:class: pseudop

The reason for the `()` or box after `MouseY` is that `MouseY()` is a procedure call even though it doesn't take any inputs.
:::
::::

The script

```{image} ../../../../img/1-introduction/example-repeat-until.png
:alt: "repeat until (mouse y < 0) {say (number of fish)}"
:class: indent
```

would be written as

:::{div}
:class: pre-container indent

```text
REPEAT UNTIL(mouseY() < 0)
{
    DISPLAY(numFish)
}
```
:::

or ![a gray rounded rectangle containing all of the following: on the first line, first the words 'REPEAT UNTIL' in all caps and then a smaller gray rounded rectangle containing 'mouseY () < 0' and on the second line, a white rounded rectangle with a smaller white rounded rectangle inside that contains first the word 'DISPLAY' in all caps and then a smaller white rectangle containing 'numFish'](../../../../img/1-introduction/repeat-until-blocktran.png)

Remember, you don't need to learn to write the made-up language used on the AP exam. You just have to be able to read and answer questions about it.
:::::

::::{for-you-to-do}
5. Test your program a few times. ![Pair Programming Swap](../../../../img/icons/pair-programming-swap.png)

6. Right now, when the sprites meet, they just stop. Make them have a conversation when they stop. You can do that by adding code like this to **Leader**'s script. Make up your own conversation. You can use any language you can type. Here's an example using several languages.

   :::{sidenote}
   :size: big

   **Leader** does things itself. It also tells **Follower** what to do and when to do it. This code puts **Leader** in charge of **Follower**.
   :::

   {anchor}`vocab-2`

   :::{vocab}
   \: **Code Segment**

   {ap-standard}`CRD-2.B.2, AAP-2.B.2, AAP-2.B.6`

   A **code segment** is a sequence of connected instructions that carry out a purposeful action, such as the one pictured on the left, which animates a conversation. The instructions in the code segment are carried out in order, from top to bottom.
   :::

   ![partial script of a conversation between two sprites: ‘move(.5) steps say (¡Hello!) for (2) secs tell (Follower) to (say (Hola!) for (2) secs) say (Ou vle manje yon bagay?) for (2) secs think (Would you like something to eat?) for (2) secs tell (Follower) to (say (Спасибо. Я очень голоден.) for (2) secs; think (Thank you. I’m very hungry.) for (2) secs) glide (1) secs to x: (200) y: (30) tell (Follower) to (glide (1) secs to x: (200) y: (30))](../../../../img/1-introduction/simpledialogue-going-to-lunch.png)

:::{endnote}
To prevent the two sprites from being stuck to each other unable to move, the sprites will need some space between them and some time apart before the chase starts. Blocks such as these may help.

```{image} ../../../../img/1-introduction/U1L5p2-PuppySeparation_1.png
:alt: "go to x:(-200) y:(-50); wait (1) secs"
:class: indent
```

```{image} ../../../../img/1-introduction/U1L5p2-PuppySeparation_2.png
:alt: "go to x:(200) y:(-50); wait (1) secs"
:class: indent
```
:::

![Save your work](../../../../img/icons/save-now.png)
::::

::::{if-time}
7. Give the sprites costumes.

   :::{endnote}
   You can use a picture from the Internet by dragging the picture into the Snap! window.
   :::

8. Change the background on the stage.

   :::{endnote}
   There are instructions in the If There Is Time section on [Unit 1 Lab 2 Page 3: Customizing and Debugging](../2-gossip-and-greet/3-customizing.md).
   :::
::::

:::::{for-you-to-do}
9. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.K.4"

   When the code below is executed, how many times will the sprite move 10 steps?

   ```{image} ../../../../img/1-introduction/1-5-2-less-than.png
   :alt: "point in direction (90); go to x:(0) y:(0); repeat until ((x position)<(0)) {move (10) steps}"
   :class: indent
   ```

   :::{choice} 0 times
   `Repeat until` repeats until the condition is *true*, not until it's false.
   :::

   :::{choice} 1 time
   The code says `<`, not `>`.
   :::

   :::{choice} 10 times
   The sprite moves more than ten times because the x position will always be greater than zero.
   :::

   :::{choice} Forever
   :correct:

   Correct! The x position will never be less than zero, so the sprite will continue to move in 10-step increments.
   :::
   ::::

10. {anchor}`self-check-2`

    ::::{self-check}
    :standard: "AAP-2.K.5"

    When the code below is executed, how many times does the sprite move 10 steps?

    ```{image} ../../../../img/1-introduction/1-5-2-greater-than.png
    :alt: "point in direction (90); go to x:(100) y:(0); repeat until ((x position)>(0)) {move (10) steps}"
    :class: indent
    ```

    :::{choice} 0 times
    :correct:

    Correct! The sprite starts at an x position greater than zero, so the sprite won’t move at all.
    :::

    :::{choice} 1 time
    `Repeat until` tests its condition before running the enclosed script.
    :::

    :::{choice} 10 times
    The sprite does not move because it starts at an x position greater than zero.
    :::

    :::{choice} Forever
    The sprite does not move because it starts at an x position greater than zero.
    :::
    ::::
:::::
