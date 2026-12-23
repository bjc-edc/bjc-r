# Responding to Events

:::{learn}
In this activity, you will make your project interactive by making the code respond to user events.
:::

So far, your animation has only played when you (the programmer) click the script. You can use *events* to tell the the computer to run your code when something happens (such as when the user clicks something).

{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Event**

An **event** is something that happens, such as clicking on a sprite, pressing a key, or clicking the green flag button (![green-flag button](../../../../img/sys/button-green-flag.png)) that tells the computer to do something.
:::

In Snap!, blocks that look like this can be used to detect an event:

```{image} ../../../../img/blocks/when-i-am-clicked.png
:alt: "when i am (clicked)"
:class: indent
```

```{image} ../../../../img/blocks/when-green-flag-clicked-full-size.png
:alt: "when 'green flag' clicked"
:class: indent
```

```{image} ../../../../img/blocks/when-space-key-pressed.png
:alt: "when (space) key pressed"
:class: indent
```

Event blocks go only on top of a script (as a way to tell the script to start), so Snap! programmers call them "hat blocks."

## Revisiting Your Plan

::::{for-you-to-do}
:::{sidenote}
:size: big

The green flag button in the top right corner of the Snap! window is one way for the user of your interactive project to start the program.
:::

1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Revisit your plan for the animation in your interactive project. What user action (such as clicking a sprite, pressing a key, or clicking the green flag (![green flag button](../../../../img/sys/button-green-flag.png)) will make your animation(s) happen?
::::

## Adding Hat Blocks to Make Your Code Respond to Events

:::::{for-you-to-do}
2. Add the hat block that you want at the top of the code for your animation.

   ::::{endnote}
   :::{dropdown} Which hat block should you choose?
   - The <img src="../../../../img/blocks/when-space-key-pressed.png" alt="when (space) key pressed" class="hatblock"> block runs the attached code whenever the key selected in the block's dropdown menu is pressed.

   - The <img src="../../../../img/blocks/when-green-flag-clicked-full-size.png" alt="when &#x27;green flag&#x27; clicked" class="hatblock"> block runs the attached code whenever the green flag button (![green flag button](../../../../img/sys/button-green-flag.png)) is clicked.

   - The pronoun "I" in <img src="../../../../img/blocks/when-i-am-clicked.png" alt="when i am (clicked)" class="hatblock"> refers to the sprite that you currently have selected. Whenever the action selected in the block's dropdown menu is performed on that sprite (such as when it is clicked, pressed, dropped, etc.), this block runs its attached code.

     ```{image} ../../../../sparks/img/U2/lab02/when-i-am-clicked-menu-open.png
     :alt: "When I am (clicked) block with the menu open showing 8 choices: clicked, pressed, dropped, mouse-entered, mouse-departed, scrolled-up, scrolled-down, stopped"
     :class: indent
     ```
   :::
   ::::

3. Check that your animation works as you want it to.

4. If you have more than one animation, add additional hat blocks to make them run. For example:

   ```{image} ../../../../sparks/img/U2/lab02/when-clicked-spin.png
   :alt: "when I am (clicked) { spin in a circle }"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab02/when-departed-fade.png
   :alt: "when I am (mouse-departed) { fade away }"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U2/lab02/when-entered-clear-effects.png
   :alt: "when I am (mouse-entered) { clear graphic effects }"
   :class: indent
   ```

5. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::::

:::::{take-it-further}
::::{div}
:class: list-upper-alpha

1. Experiment with other hat blocks:

   - The <img src="../../../../img/blocks/when-i-receive.png" alt="when I receive ()" class="hatblock"> block works together with ![broadcast ()](../../../../img/blocks/broadcast.png). You can put the `broadcast` block anywhere in your code and set it to broadcast any message you like. When that message is broadcast, any `when I receive` block that has that message selected will run its attached code.

   - :::{sidenote}
     :size: big

     You learned about predicates in [Unit 1 Lab 6 Activity 2: L33t Text](../../U1/L6/02-l33t-text.md).
     :::

     The <img src="../../../../img/blocks/when-predicate-input.png" alt="when ()" class="hatblock"> takes a predicate expression (true/false statement) as input and will run its attached code when that predicate is true. For example:

     ```{image} ../../../../sparks/img/U2/lab02/when-touching-mouse.png
     :alt: "when (touching (mouse-pointer) ?)"
     :class: indent
     ```

     ```{image} ../../../../sparks/img/U2/lab02/when-xgt0.png
     :alt: "when (x position > 0)"
     :class: indent
     ```
::::
:::::

:::{learn}
In this activity, you used events to tell your animations when to run so the user has an interactive experience.
:::
