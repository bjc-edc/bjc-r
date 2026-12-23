# Paper Story

:::{learn}
In this activity, you'll make your own paper creation that uses programmed lights to tell a story.
:::

## Plan Your Project

Brainstorm what story to tell using paper and lights. Use a pencil and sketch what it will look like.

::::{for-you-to-do}
1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Think first on your own and then discuss with a partner:

   - What story do you want to tell? What materials do you need to create your story?
   - Where will the micro:bit go? Where will the copper tape and LEDs go?
   - What pattern will the LEDs display? Will they use an input?

2. Place your micro:bit on a piece of paper and draw in pencil where to place your copper tape and LEDs. Take a look at the tips below for how to add multiple LEDs and how to layer pieces of copper tape. In this drawing, the lines are copper tape placements and the dots are LED locations.

   ```{image} ../../../../sparks/img/U3/L5/paper-sketch.png
   :alt: "pencil drawing of paper of the copper tape paths and LED placement"
   :class: indent
   :width: 250px
   ```

3. Add copper tape and LEDs. Check that your LEDs are placed in the correct orientation (positive leg on the pin side, negative leg on the GND side).

   :::{endnote}
   **Tip:** It's okay to add more than one LED to a piece of copper tape. Note that both LEDs touch the copper tape that's attached to GND.
   :::

   ```{image} ../../../../sparks/img/U3/L5/paper-layout.png
   :alt: "design now with copper tape and LEDs"
   :class: indent
   :width: 250px
   ```
::::

## Create with Code and Paper

After planning, start building your project both in MicroBlocks and out of paper.

:::{for-you-to-do}
4. Write the code that will control the LEDs. In this example, the **A** and **B buttons** are used to control each individual LED, as well as together when both buttons are pressed.

   ```{image} ../../../../sparks/img/U3/L5/paper-code.png
   :alt: "code to control the A and B buttons"
   :class: indent
   :width: 600px
   ```

5. Use paper and any other materials to communicate your story.

   ```{image} ../../../../sparks/img/U3/L5/heart-eyed-emoji.gif
   :alt: "a heart eyed emoji animated with red LEDs underneath each heart"
   :class: indent
   :width: 300px
   ```
:::

## Tips

- **Multiple LEDs, Same Pin**

  It's okay to have multiple LEDs attached to the same copper tape. This type of circuit design is called **parallel circuit**.

  {anchor}`vocab-1`

  :::{vocab}
  :size: full

  \: **Parallel Circuit** and **Series Circuit**

  A **parallel circuit** has multiple branches and allows for easier addition of multiple LEDs. In parallel, the LEDs retain most of their brightness.

  A **series circuit** has all elements in a chain, one after another and makes a complete circle. In series, the more LEDs added, the dimmer they become.
  :::

  In this example, three LEDs are all attached to the same pin. This design works well for LEDs that all use the same code. If you want to control LEDs individually, attach them to separate pins.

  ```{image} ../../../../sparks/img/U3/L5/parallel-circuit.png
  :alt: "two pieces of copper tape attached to the micro:bit with illuminated LEDs"
  :class: indent
  :width: 300px
  ```

- **Multiple LEDs, Different Pins**

  In this example, three LEDs are connected to three different pins. This allows for each LED to be programmed individually.

  ```{image} ../../../../sparks/img/U3/L5/multiple-leds.png
  :alt: "three LEDs each attached to a different pin"
  :class: indent
  :width: 350px
  ```

  <img src="../../../../sparks/img/U3/L5/whale-code.png" alt="a forever loop turning on and off each LED and then pausing" width="200"> <img src="../../../../sparks/img/U3/L5/whale.gif" alt="demo of three LEDs with programming" width="350">

  :::{endnote}
  **Tip:** It's okay to have pieces of copper tape cross over one another. The key is to place something in between the two pieces of copper tape, like paper or clear tape.
  :::

:::{learn}
In this activity, you created a story out of paper and programmed lights.
:::
