# Lab 5: Follow the Leader

:::{todo}
Mary still needs to review/revise this page. --MF, 5/26/20
:::

Students create scripts in which a sprite follows the mouse around the stage and its position is sensed and followed by a second sprite. They also continue to build experience with control structures for which conditions can be set (e.g., loops and conditionals) without yet formalizing. Resist the urge to "teach" these concepts at the outset; instead, allow students to learn how these work *in context*, applying them to their programs. Students will get lots of experience with loops and conditionals and will codify this learning later.

This lab also solidifies students' understanding of *multiprocessing:* the fact that two sprites can each run its own script in parallel.

Reading the mouse position will be used repeatedly in later units. It's not something to make a fuss about, but if you skip this lab's first page you may spend the time later teaching about mouse coordinates.

## Pacing

The 2 lab pages could be split across 1–2 days (**35–70 minutes**). Expected times to complete follow:

- 15–30 minutes (\<1 class period) on [Sprite Following the Mouse](course:csp/introduction/follow-the-leader/following-sprites)
- 20–40 minutes (\<1 class period) on [Sprite Following a Sprite](course:csp/introduction/follow-the-leader/sprite-interaction)

## Lab Pages

- **Page 1: Sprite Following the Mouse.**

  - **Learning Goals:**

    :::{todo}
    These goals are from last year:

    - Create a second sprite.
    - Set up multiple threads with two different sprites.
    - Use the `forever` block to initiate an action that continues until the script that contains it is stopped.
    - Use the `mouse x` and `mouse y` position blocks from the sensing palette.
    - Control the relative sprite direction with the `point towards` block.
    :::

    - Be comfortable creating multiple sprites and giving them behaviors.
    - Understand how to make a sprite follow the motion of the mouse.
    - Learn how to have a sprite "sense" the location of another sprite and change its behavior accordingly.
    - Build some experience with control blocks such as the `forever` block.

  - **Discussion Questions:**

    - What's the difference between the scripts for the leader and follower sprites?

  - **Tips:**

    - There is a subtle difference between the green flag and the stop button. These two buttons are not exact opposites; don't think "green starts the project and red stops it." The stop button *forcibly* stops all currently running scripts. The green flag doesn't forcibly start all scripts; it merely provides a signal that students *can* use, if they want, as a starting condition for a script. Some projects ignore the green flag entirely, and start in some other way, e.g., by clicking a button-shaped sprite on the stage. You don't have to explain all this to students, but a student might ask why clicking the flag doesn't start all scripts. (Another related possibly confusing point is that the stop button doesn't prevent scripts from starting after it's clicked. Scripts can start in response to clicking a sprite, hitting a keyboard letter, and so on.)
    - **Mathematics Note.** Experimenting with the {var}`mouse x` and {var}`mouse y` sensors can help students get used to the underlying coordinate grid.

- **Page 2: Sprite Following a Sprite.**

  - **Learning Goals:**

    :::{todo}
    These goals are from last year:

    - Use the `repeat until` block to avoid the possibility of an unintended infinite loop.
    - Use the `touching?` predicate block to sense if one sprite is touching another.
    - Use the `think` block to make a sprite "think" something. (Much like `say`, this block makes the sprite display a thought bubble containing the message, as in a cartoon.)
    - Pass messages between sprites with `tell` block.
    :::

    - Understand the distinction between loops that repeat indefinitely and loops that repeat until a condition is met.
    - Gain further experience in sprites "sensing" each other.
    - Learn how to have a sprite `tell` another sprite what to do.
    - Learn how to use the `say` and `think` blocks for creative expression.

  - **Discussion Questions:**

    - What’s the difference between `repeat until` and `forever`?

  - **Tips:**

    - The students may get frustrated seeing the two sprites permanently stuck on each other and unable to move. You may have to help them realize that before the chase starts, the two sprites must be separated by some distance and a brief pause must be introduced.

      ```{image} ../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L5p2-PuppySeparation.png
      :alt: "Code to separate sprites: go to x:(-200) y:(-50); wait(1) secs and go to x:(200) y:(-50); wait(1) secs"
      :class: indent
      :height: 80px
      ```

    - The ![touching ()?](../../../../img/blocks/touching.png) block is much faster than the ![touching (color)?](../../../../img/blocks/touching-color.png) block in Snap!. Encourage students to use the former if necessary.

    - ```{image} ../../../../img/1-introduction/simpledialogue-going-to-lunch.png
      :alt: "Simple dialogue about going to lunch"
      :class: imageRight
      :width: 350px
      ```

      This page has a conversation in Haitian Creole, Russian, English, and Spanish. Make sure students understand that they are to *make up their own conversation*. The point of this example is to show that students can use whatever language(s) they like in their programs. Watch for students who have become so used to "doing what the book says" that they get stuck trying to copy this text. Encourage them to use their own creativity!

## Solutions

The [Unit 1 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-1-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).

## Correlation with 2020 AP CS Principles Framework

:::{div}
:class: apStandards

### Essential Knowledge:

- **CRD-2.B.2:** A *code segment* refers to a collection of program statements that are part of a program.

- **AAP-2.B.2:** A *code statement* is a part of program code that expresses an action to be carried out.

- **AAP-2.B.6:** Sequential statements execute in the order they appear in the code segment.

- **AAP-2.K.3:** The exam reference sheet provides

  ```text
  REPEAT UNTIL(condition)
  {
   <block of statements>
  }
  ```

  in which the code in `block of statements` is repeated until the Boolean expression `condition` evaluates to `true`.

- **AAP-2.K.4:** In `REPEAT UNTIL(condition)` iteration, an infinite loop occurs when the ending condition will never evaluate to `true`.

- **AAP-2.K.5:** In `REPEAT UNTIL(condition)` iteration, if the conditional evaluates to `true` initially, the loop body is not executed at all, due to the condition being checked before the loop.
:::
