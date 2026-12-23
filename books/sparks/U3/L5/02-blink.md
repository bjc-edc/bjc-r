# Blink

:::{learn}
In this activity, you'll learn how to make your LED light blink.
:::

## micro:bit Set-up

Before writing code in MicroBlocks, set up your micro:bit on a piece of paper. Use two pieces of copper tape to make your connections. One piece of tape will start at **pin 0** and the other will start at **GND**.

:::{for-you-to-do}
1. Place two pieces of copper tape on the micro:bit on a piece of paper.

   ```{image} ../../../../sparks/img/U3/L5/microbit-tape.png
   :alt: "microbit with copper tape prepared"
   :class: indent
   :width: 250px
   ```
:::

## Test Code

Test your set up by adding an LED with the following starting code. Make sure that the positive side of the battery is connected to **pin 0** and the negative side of the LED is connected to **GND**.

:::{for-you-to-do}
2. Add an LED to your copper tape circuit and test that it turns on with this example code.

   ```{image} ../../../../sparks/img/U3/L5/microbit-tape-lighton.png
   :alt: "microbit turns on LED"
   :class: indent
   :width: 450px
   ```

   ```{image} ../../../../sparks/img/U3/L5/led-starter-code.png
   :alt: "forever loop set digital pin to 0"
   :width: 350px
   ```
:::

## Blink Code

After testing that your LED turns on, you'll modify to the code so it blinks on and off. The code from the test uses a block `set digital pin ... to ...` which controls when electrical current is sent into a specified pin. Choose which pin to send current (0, 1, or 2) and whether there should be current (green toggle for on, red toggle for off).

::::{for-you-to-do}
3. Modify the test code to turn the LED on and off.

   ```{image} ../../../../sparks/img/U3/L5/blink-code.png
   :alt: "code blocks for blinking LED"
   :class: indent
   :width: 350px
   ```

4. Test with micro:bit by plugging it into your computer. Click for a video.

   :::{dropdown} Click for a video.
   ```{image} ../../../../sparks/img/U3/L5/blink-2x.gif
   :alt: "blinking LED"
   :class: indent
   :height: 250px
   ```
   :::
::::

:::{if-time}
:open:

Explore other blink patterns. Create custom on-and-off sequences using the `set digital pin` block. Once you have a custom blink pattern, use one of the micro:bit inputs from a previous lab to start turn on your light.
:::

:::{learn}
In this activity, you learned how to make an LED blink with code.
:::
