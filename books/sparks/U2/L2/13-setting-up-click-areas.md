# Setting Up Your Click Areas

:::{learn}
In this activity, you will create a predicate expression to check whether the mouse is in your click area(s).
:::

{anchor}`vocab-1`

::::{vocab}
\: **Predicate**

A **predicate** is a hexagon-shaped reporter that asks a true/false question.

:::{endnote}
You learned about predicates in [Unit 1 Lab 6 Activity 2: L33t Text](../../U1/L6/02-l33t-text.md).
:::
::::

When the user clicks the stage, your program should check whether the mouse is in any of your click areas. You can use ![mouse x](../../../../img/blocks/mouse-x.png) and ![mouse y](../../../../img/blocks/mouse-y.png) from the "Sensing" palette to check.

The following example *predicate* expression checks if the *x* position of the mouse is between -80 and -240 and also if the the *y* position is between 180 and 60. That is, it tests whether the mouse is in the yellow section of the stage shown in the picture of the stage shown below.

```{image} ../../../../sparks/img/U2/lab02/example-predicate.png
:alt: "(-80 > mouse x > -240) and (180 > mouse y > 60)"
:class: indent
```

```{image} ../../../../sparks/img/U2/lab02/xy-grid-show-click-area2.png
:alt: "picture of Snap! stage with area between x=-80 and x=-240 and between y=180 and y=60 highlighted on top of 'XY Grid' stage Background"
:class: indent noshadow
```

Whenever the user clicks the stage, you can use an predicate expression like this to test whether they clicked in one of your click areas and use the result to decide whether to perform an action (such as an animation or sound).

:::::{for-you-to-do}
1. Choose one of the click areas you already defined, and build a predicate expression that reports `true` only when the mouse is in your click area.

   ::::{endnote}
   If you click the right-facing triangle in an inequality block, can can compare multiple values in the same block.

   ```{image} ../../../../sparks/img/U2/lab02/greater-than-arrowhead-circled.png
   :alt: "> block with a circle around the right-facing triangle"
   :class: indent
   ```

   <span style="font-size:20px;">→</span> ![() > () > ()](../../../../img/blocks/greater-than-expanded.png)

   :::{dropdown} Click for a tip about checking your predicate.
   You can check if your predicate is working by creating a script that makes the sprite follow your mouse around the stage and say `true` when your mouse is within the click area defined by your expression and `false` when it isn't. For example:

   ```{image} ../../../../sparks/img/U2/lab02/predicate-check-code.png
   :alt: "forever { go to x: (mouse x) y: (mouse y) say () }"
   :class: indent
   ```

   Here's what it might look like with a predicate expression inside the `say` block:

   ```{image} ../../../../sparks/img/U2/lab02/predicate-check-code-example.png
   :alt: "forever { go to x: (mouse x) y: (mouse y) say ((-80 > mouse x > -240) and (180 > mouse y > 60)) }"
   :class: indent
   ```
   :::
   ::::

2. ![Now Is a Good Time to Save](../../../../img/icons/save-now.png)
:::::

:::{if-time}
:open:

3. Create additional predicate expressions for other click areas.
:::

:::{learn}
In this activity, you designed a predicate expression that checks whether the mouse is inside your click area.
:::
