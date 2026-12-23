# Make It Move

:::{learn}
In this activity, you'll learn about servo motors, how to connect one to your micro:bit, and use MicroBlocks to control its movement.
:::

## Collect Materials

:::{for-you-to-do}
```{image} ../../../../sparks/img/U3/L4/l4-materials.png
:alt: "assorted materials for the activity"
:class: imageRight noshadow
:height: 250px
```

1. ```{image} ../../../../img/icons/gather-materials.png
   :alt: "Gather Materials"
   :class: noshadow
   ```

   - micro:bit and USB cable
   - Servo motor
   - Servo support board for connecting the servo motor (such as a Crazy Circuits Bit Board or a basic:bit board)
   - Phillips head <img src="../../../../sparks/img/U3/L4/32px-Screw_Head_-_Phillips.svg.png" alt="Phillips head (circle with a plus sign in it)" height="32"> screwdriver (only needed if you have a basic:bit board)
   - Craft supplies (see [Lab 2 Activity 2: Building Your Pet)](../L2/02-building-your-pet.md)
:::

## Get Started

Motors are one way to add movement to your projects. There are many different types of motors, including one called a *servo motor.*

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Servo Motor**

A **servo motor** (or just **servo**) provides position control, so it can be told to move into an exact spot. Its position can be selected from 0 to 180 degrees.
:::

::::::{for-you-to-do}
2. Connect your micro:bit to your servo support board and connect your servo to the servo support board:

   - :::::{dropdown} Connection instructions for the Crazy Circuits Bit Board
     ::::{div}
     :class: list-lower-alpha

     1. :::{sidenote}
        :size: big

        The direction you plug things in matters!

        - The LEDs on the micro:bit should be facing out when plugged into the Bit Board.
        - The orange (lightest) servo wire should be farthest from the micro:bit board and the brown (darkest) servo wire should be closest to the micro:bit board.
        - If you are using the battery pack, the red wire should be plugged in to the "+" side and the black wire should be plugged in to the "-" side.
        :::

        Insert your micro:bit into the Bit Board, pins facing down as shown in the diagram below. (As always, use the micro USB cable to connect the micro:bit to your computer.)

     2. Connect a servo to the pins on the Bit Board, making note of which servo number you connect to (0, 1, 13, 14, or 15). (The image shows two servos attached, but you only need one.)
     ::::

     ```{image} ../../../../sparks/img/U3/L4/servo-setup.png
     :alt: "labeled diagram on how to set up microbit with Bit Board"
     :class: indent noshadow
     :width: 500px
     ```
     :::::

   - ::::{dropdown} Connection instructions for the basic:bit board
     1. :::{sidenote}
        :size: big

        The direction you plug things in matters!

        - The LEDs on the micro:bit should be facing out and the basic:bit logo should be facing out.
        - The orange (lightest) servo wire should be connected to the numbered pin (0, 1, or 2) and the brown (darkest) servo wire should be connected to the ground (G) pin.
        - If you are using the battery pack, the red wire should be plugged in to the "+" side as usual.
        :::

        Use the screws provided to connect your basic:bit board to the micro:bit as shown in the diagram below. (As always, use the micro USB cable to connect the micro:bit to your computer.)

     2. Connect a servo to the pins on the basic:bit board, making note of which servo number you connect to (0, 1, or 2).

     ```{image} ../../../../sparks/img/U3/L4/basic-bit-attached.jpg
     :alt: "diagram showing how to set up microbit with basic:bit Board"
     :class: indent noshadow
     ```
     ::::

3. Add the servo library in MicroBlocks by pressing "Add Library," selecting "Servo" (toward the bottom of the list), and pressing "Open."

   ```{image} ../../../../sparks/img/U3/L4/servo-library.jpg
   :alt: "Servo library showing in palette"
   :class: indent
   ```

   You should see a "Servo" block menu appear at the bottom of the palette on the left of the MicroBlocks screen (as shown here).
::::::

## Add Movement

```{image} ../../../../sparks/img/U3/L4/90-degrees.png
:alt: "cartesian coordinates with 0 degrees, 90 degrees, and -90 degrees labeled"
:class: imageRight
:width: 350px
```

You can control the servo motor by using the servo motor blocks. After adding the servo library, you'll have the following blocks available:

```{image} ../../../../sparks/img/U3/L4/servo.png
:alt: "servo blocks, including set servo position, set servo speed, and stop servo"
:class: indent
:width: 450px
```

- `set servo to degrees` moves the servo arm to a particular position in degrees. The range of -90 to 90 degrees is equivalent to 180 degrees. Be sure to address the right servo (check your Bit Board to see which port your servo is connected to, and use the chart as reference for determining servo position in degrees).

- `set servo to speed` determines the speed at which the servo moves. The speed range is from 0 to 100, and the sign (positive or negative) determines the direction it turns.

- `stop servo` stops the servo's movements.

  :::{endnote}
  Each block asks to specify the servo number. You must use the number shown near the pins that your servo is connected to.
  :::

:::{for-you-to-do}
4. Make your servo move using at least two blocks.
:::

In this example, the servo motor moves twice with a `wait` block to add a pause between movements. This script starts by pressing the A button.

```{image} ../../../../sparks/img/U3/L4/servo-1.png
:alt: "code blocks that include set servo to degrees blocks and wait blocks"
:class: indent
:width: 450px
```

## Add Another Type of Movement

There are many ways to make a servo move: big or small, quick or slow, with pauses or rapid succession, the choice is yours!

:::{for-you-to-do}
5. Create a second servo movement.
:::

This example uses the B button to reset the servo's position.

```{image} ../../../../sparks/img/U3/L4/servo-2.png
:alt: "reset the position of the servo arm after the first movement"
:class: indent
:width: 450px
```

:::{if-time}
:open:

Now that you've made two different movements with your servo, consider making something more complex using different micro:bit [inputs](../L2/02-building-your-pet.md). Or add more than one servo to your Bit Board to control multiple motors simultaneously.
:::

:::{learn}
In this activity, you learned how to connect a servo motor to your micro:bit and make it move in MicroBlocks.
:::
