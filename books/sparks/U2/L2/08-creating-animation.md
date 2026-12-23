# Creating an Animation

:::{learn}
In this activity, you will add an animation to your project.
:::

::::::::{for-you-to-do}
1. Choose at least one of your animation ideas to build now, and then click the matching link below and follow the instructions. (You will tell your program when to show your animation later. For now, you can just click the script to test it.)

   :::{todo}
   Explain 4 'hidden' costume options: "can rotate," "only face left/right," "don't rotate," and "draggable"
   :::

   :::::{div}
   :class: narrower

   ::::{dropdown} Changing the Sprite Costume or Stage Background with Code...
   :::{sidenote}
   :size: big

   The `switch to costume` block changes the sprite costume to the one you select in the block's dropdown menu. The `next costume` block changes the sprite costume to the next one on the list of costumes. Both blocks also work for changing stage backgrounds.
   :::

   :::{div}
   :class: list-lower-alpha

   1. If you haven't already, add the costumes (or backgrounds) that you want to switch between.
   2. Experiment with the <img src="../../../../img/blocks/switch-to-costume.png" alt="switch to costume ()" class="nopadtb"> or ![next costume](../../../../img/blocks/next-costume.png) blocks (in the "Looks" palette) to understand how they work.
   3. Use `switch to costume` or `next costume` to create an animation.
   :::
   ::::
   :::::

   :::::::{div}
   :class: narrower

   ::::::{dropdown} Making a Sprite Move, Change Size, or Turn...
   :::::{div}
   :class: list-lower-alpha

   1. Experiment with the blocks that apply to the animation style you are looking for so you understand what they do:

      - To change sprite **size**, try these blocks in the "Looks" palette: ![change size by (10)](../../../../img/blocks/change-size.png) ![set size to (100) %](../../../../img/blocks/set-size.png)

      - To **turn** your sprites, try these blocks in the "Motion" palette: ![turn ↻ (15) degrees](../../../../img/blocks/turn-right-15.png) ![turn ↺ (15) degrees](../../../../img/blocks/turn-left-15.png) ![point in direction (90)](../../../../img/blocks/point-in-direction-90-full-size.png)

      - To **move** sprites, there are many options. Try these blocks in the "Motion" palette first: ![move (10) steps](../../../../img/blocks/move-10-steps-full-size.png) ![glide (1) secs to x: (0) y: (0)](../../../../img/blocks/glide.png)

        ::::{endnote}
        :::{dropdown} What are *x* and *y* coordinates in Snap!?
        Locations on the Snap! stage (the white rectangle where sprites perform their scripts) are specified by **coordinates**. The center of the stage is (0, 0). The left edge is *x* = -240; the right edge is *x* = 240. The bottom and top are *y* = -180 and *y* = 180.

        ```{image} ../../../../img/1-introduction/xy-grid.png
        :alt: "Snap! coordinate plane with labels"
        :class: indent
        ```
        :::
        ::::

        :::{todo}
        Maybe add: goto random, goto xy, change by x, change by y, set x too and set y to.
        :::

   2. To **check** the *x* or *y* position, direction, or size of your sprite, click the checkbox in the palette next to the reporter for the information you want. The value of that reporter will be displayed on the stage until you uncheck that box.

      ```{image} ../../../../sparks/img/U2/lab02/watcher-looks.png
      :alt: "screenshot of checkbox next to 'size' reporter in 'Looks' palette"
      :class: indent
      ```

      ```{image} ../../../../sparks/img/U2/lab02/watchers-motion.png
      :alt: "screenshot of checkboxes next to 'x position', 'y position', and 'direction' reporters in 'Motions' palette"
      :class: indent
      ```

      ```{image} ../../../../sparks/img/U2/lab02/watchers-stage.png
      :alt: "screenshot of 'x position' and 'size' reporters appearing on Snap! stage"
      :class: indent noshadow
      ```

   3. You'll probably want to **repeat** the movement (by using `repeat` or `forever`) and to include a pause (by using `wait`) so the animation doesn't happen too quickly.

      ```{image} ../../../../img/blocks/repeat-10.png
      :alt: "repeat (10)"
      :class: indent
      ```

      ```{image} ../../../../img/blocks/forever-full-size.png
      :alt: "forever"
      :class: indent
      ```

      ```{image} ../../../../img/blocks/wait-1-secs.png
      :alt: "wait (1) secs"
      :class: indent
      ```

   4. You can use these blocks to **reset** the size, rotation, or position of your sprite:

      ```{image} ../../../../img/blocks/set-size.png
      :alt: "set size to (100) %"
      :class: indent
      ```

      ```{image} ../../../../img/blocks/point-in-direction-90-full-size.png
      :alt: "point in direction (90)"
      :class: indent
      ```

      ```{image} ../../../../img/blocks/go-to-x-y-0-0-full-size.png
      :alt: "go to x: (0) y: (0)"
      :class: indent
      ```
   :::::
   ::::::
   :::::::

   ::::::{div}
   :class: narrower

   :::::{dropdown} Making a Sprite Talk or Think...
   ::::{div}
   :class: list-lower-alpha

   1. To add speech or thought bubbles, use some of these blocks from the "Looks" palette:

      ```{image} ../../../../img/blocks/say-Hello.png
      :alt: "say ('Hello!')"
      :class: indent
      ```

      ```{image} ../../../../img/blocks/say-Hello!-for-2-secs-full-size.png
      :alt: "say ('Hello!') for (2) secs"
      :class: indent
      ```

      ```{image} ../../../../img/blocks/think-Hmm....png
      :alt: "think ('Hmmm...')"
      :class: indent
      ```

      ```{image} ../../../../img/blocks/think-Hmm...-for-2-secs-full-size.png
      :alt: "think ('Hmmm...') for (2) secs"
      :class: indent
      ```

      :::{endnote}
      If you want the text to disappear after a while, use a block with "`for () secs`" on the end. If you want the text to stay, use a block without it.
      :::

   2. To remove any previous thought or speech bubbles, use `say` or `think` with a blank input slot: ![say ()](../../../../img/blocks/say-empty-full-size.png) ![think ()](../../../../img/blocks/think-empty.png)
   ::::
   :::::
   ::::::

   :::::{div}
   :class: narrower

   ::::{dropdown} Creating Special Effects...
   :::{div}
   :class: list-lower-alpha

   1. To **add** special effects, use one of these blocks from the "Looks" palette and experiment with the inputs to get the effect you want:

      ```{image} ../../../../img/blocks/change-effect.png
      :alt: "change (ghost) effect by (25)"
      :class: indent
      ```

      ```{image} ../../../../img/blocks/set-effect.png
      :alt: "set (ghost) effect to (0)"
      :class: indent
      ```

   2. To **check** the level of an effect, choose the effect from the dropdown menu of the ![(ghost) effect](../../../../img/blocks/effect.png) block, and then click the block to report the level (100 is all the way on; 0 is off).

   3. To **reset one** effect, use the ![set (ghost) effect to (0)](../../../../img/blocks/set-effect.png) block (with the effect you are resetting in the first input slot and 0 in the second input slot).

   4. To **reset all** effects, use the ![clear graphics effects](../../../../img/blocks/clear-effects.png) block.
   :::
   ::::
   :::::

   :::::{div}
   :class: narrower

   ::::{dropdown} Making a Sprite Turn Toward or Follow Something...
   :::{div}
   :class: list-lower-alpha

   1. To make the sprite **turn or move toward** something (such as the mouse pointer, a random position, the center of the stage, or another sprite), use one of these blocks from the "Motion" palette, and set the input slot to tell the sprite where to point or where to go: ![go to (mouse-pointer)](../../../../img/blocks/goto-mouse.png) ![point towards (mouse-pointer)](../../../../img/blocks/point-towards-mouse.png)

   2. If you want the movement to **repeat** forever or for a certain number of times, use one of these blocks:

      ```{image} ../../../../img/blocks/forever-full-size.png
      :alt: "forever"
      :class: indent
      ```

      ```{image} ../../../../img/blocks/repeat-10.png
      :alt: "repeat (10)"
      :class: indent
      ```

   3. To **slow down** the movement, use the ![wait (1) secs](../../../../img/blocks/wait-1-secs.png) block inside the `repeat` or `for` block to slow it down.

   4. To **reset** position of your sprite, use this block: ![go to x: (0) y: (0)](../../../../img/blocks/go-to-x-y-0-0-full-size.png)
   :::
   ::::
   :::::

   :::::{div}
   :class: narrower

   ::::{dropdown} Making a Sprite Leave a Path as It Moves...
   :::{div}
   :class: list-lower-alpha

   1. To make a sprite **trace a path** as is moves, use the ![pen down](../../../../img/blocks/pen-down-full-size.png) block in the "Pen" palette.
   2. To **stop** a sprite from leaving a path, use the ![pen up](../../../../img/blocks/pen-up-full-size.png) block.
   3. To **clear** all the marks on the stage, use ![clear](../../../../img/blocks/clear-full-size.png) block.
   4. To change the style of path drawn, use these blocks: ![set pen color to (magenta color shown)](../../../../img/blocks/set-pen-color-full-size.png) ![set pen size to (1)](../../../../img/blocks/set-pen-size-full-size.png)
   :::
   ::::
   :::::

2. Try out your animation(s) and adjust them until they work the way you want them to.

3. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
::::::::

::::{if-time}
4. Add additional animations to your project.

5. :::{sidenote}
   You learned about creating command blocks in [Unit 2 Lab 1 Activity 3: Programming Styles](../L1/03-programming-styles.md).
   :::

   Create command blocks to name your different animations so you can reuse them without rewriting them.

   ```{image} ../../../../sparks/img/U2/lab02/animation-spin.png
   :alt: "spin in a circle: repeat (36) { turn ↻ (10) degrees wait (0.1) secs }"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab02/animation-fade.png
   :alt: "fade away: repeat (10) { change (ghost) effect by (10) wait (0.2) secs }"
   :class: indent
   ```

6. Take photos of an object (such as a figurine) in different positions in front of a white wall, import them as costumes, and animate anything you want!
::::

:::{learn}
In this activity, you used animation to bring your project to life.
:::
