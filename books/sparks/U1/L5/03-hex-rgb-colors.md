# Hexadecimal Numerals and RGB Colors

:::{todo}
Consider splitting this into three pages. Also add more depth and interest to the first section. --MF, 1/11/23
:::

:::{learn}
In this activity, you will learn another number system commonly used by computer programmers.
:::

## An Easier Computer Number System to Type

:::{sidenote}
:size: big

The prefix *hexa*- means "six" like the word hexagon (a polygon with 6 sides), and since decimal is a base 10 system, hexadecimal is a base 16 system.
:::

You've learned about decimal numerals (the base 10 system with ten digits, 0-9, that uses powers of ten for place values) and binary numerals (the base 2 system with two digits, 0 and 1, that uses powers of two for place values).

Another common number system used with computers is hexadecimal...

{anchor}`vocab-1`

::::::{vocab}
:size: full

\: **Hexadecimal Numerals**

::::{sidenote}
:size: big

The letters A-F are used for the values 10-15:

:::{div}
:class: bjc-table byte indent

| 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- |
| A | B | C | D | E | F |
:::
::::

A **hexadecimal numeral** is part of the base 16 system.

In base 16, there are sixteen digits (0-9 and A-F), and each place is worth sixteen times as much as the place to its right.

:::::{endnote}
::::{dropdown} For example, consider the hexadecimal numeral 2D9...
:::{div}
:class: indent bordered-table three-col

2

D

9

256s place

16s place

1s place
:::

We can figure out the decimal equivalent by adding up the 2 two-hundred-fifty-sixes, the D (that is, 13) sixteens, and the 9 ones: (2 × 256) + (13 × 16) + (9 × 1) = 729. You could write it in Snap! like this:

```{image} ../../../../sparks/img/U1/lab05/729-hex-reporting.png
:alt: "(((2 × 256) + (13 × 16)) + (9 × 1) reporting 729"
:class: indent
```
::::
:::::
::::::

::::::{for-you-to-do}
1. ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Find the decimal representation for these hexadecimal numerals:

   1. C0
   2. 96
   3. 3F

   :::::{endnote}
   ::::{dropdown} Need help reading hexadecimal?
   ```{image} ../../../../img/4-internet/hex-places.jpg
   :alt: "place values in hexadecimal 3B7: 3 256's 11 16's 7 1's"
   :class: imageRight
   ```

   **Base 16** uses **powers of sixteen** instead of powers of two or ten. Place values in hexadecimal represent the units place (16{sup}`0` = 1), the sixteens place (16{sup}`1` = 16), the two-hundred-fifty-sixes place (16{sup}`2` = 256), etc. So, for example:

   :::{div}
   :class: center

   3B7{sub}`16` &nbsp; = &nbsp; 3 × 16{sup}`2` &nbsp;+&nbsp; 11 × 16{sup}`1` &nbsp;+&nbsp; 7 × 16{sup}`0` &nbsp; = &nbsp; 768 &nbsp;+&nbsp; 176 &nbsp;+&nbsp; 7 &nbsp; = &nbsp; 951{sub}`10`
   :::
   ::::
   :::::
::::::

## Hexadecimal vs. Binary

Computers store information in binary as on and off signals (ones and zeros), but for computer programmers, typing long strings of ones and zeros is inconvenient and prone to typos. Hexadecimal (also known as "hex") numbers require less typing and are easier to type correctly.

Since 16 is a power of 2 (2{sup}`4` = 16), 4 bits fit inside one hex digit. For example, the binary numeral 1101 is (1 × 8) + (1 × 4) + (0 × 2) + (0 × 1) = 13 in decimal or just D in hex.

:::{for-you-to-do}
2. Watch this counter. The top row shows binary, the middle shows decimal, and the bottom shows hex.

   ```{image} ../../../../img/4-internet/hex-timer-preview.gif
   :alt: "Hexadecimal timer"
   :class: indent
   ```
:::

::::{if-time}
:open:

3. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)Write a description of the counter's behavior.

4. Find the hexadecimal representation for these decimal numerals:

   :::{comment}
   2F{sub}`16`, B9{sub}`16`, 112{sub}`16`
   :::

   1. 47
   2. 185
   3. 290
::::

:::::{for-you-to-do}
5. Use the Snap! blocks ![binary of hex ()](../../../../sparks/img/U1/lab05/bin-of-hex.png) and ![hex of binary ()](../../../../sparks/img/U1/lab05/hex-of-bin.png) in your "Numbers Bits Electricity" project to check your work on the problems above.

   ::::{endnote}
   :::{dropdown} Click for a hint about using Snap! to check your work with hex.
   You will need to nest the binary and hex conversion blocks above with the ![binary of decimal ()](../../../../sparks/img/U1/lab05/bin-of-dec.png) and ![decimal of binary ()](../../../../sparks/img/U1/lab05/dec-of-bin.png) blocks in order to get from hex to decimal.
   :::

   :::{dropdown} Why do the input slots to `binary of hex` and `hex of binary` have different shapes?
   Snap! uses the shape of the input slot to tell Snap! and the programmer what kind of inputs are expected.

   - A **round** slot means that the input should be a **number**, such as: <img src="../../../../sparks/img/U1/lab04/rgb-pixel-empty.png" alt="RGB pixel, red: (85) green: (170) blue: (255)" class="inline-block">
   - A **picture of a list** means that the input should be a **list**, such as: <img src="../../../../sparks/img/U1/lab04/draw-pixel.png" alt="draw pixel &#x27;list input slot&#x27;" class="inline-block">
   - A **long rectangular slot** means that the input should be a **text**, such as: <img src="../../../../sparks/img/U1/lab01/fancy.png" alt="fancy ()" class="inline-block">
   - A **short rectangular slot** slot means that the input can be ***anything***, such as: <img src="../../../../img/blocks/join()().png" alt="join" class="inline-block">

   While ![binary of decimal ()](../../../../sparks/img/U1/lab05/bin-of-dec.png), ![decimal of binary ()](../../../../sparks/img/U1/lab05/dec-of-bin.png), and ![hex of binary ()](../../../../sparks/img/U1/lab05/hex-of-bin.png) all take digits 0-9 as input (or just 0 and 1), the ![binary of hex ()](../../../../sparks/img/U1/lab05/bin-of-hex.png) block takes numbers *that can include letters as digits*, so that block needs an a more flexible slot for the hex input to allow for numbers that might include letters as digits.
   :::
   ::::
:::::

## Hexadecimal and RGB Colors

The three color values of RGB pixels each range from 0 to 255 because eight bits are used for each of the three colors and 2{sup}`8` = 256. But in hexadecimal, 16{sup}`2` = 256, so it only takes two hex digits to represent each of the RGB color values (0 to 255 in decimal is 00 to FF in hex).

As you've seen, if all three color values are as bright as possible, we see white, and if they are as dark as possible, we see black. Instead of writing (255, 255, 255) for white and (0, 0, 0) for black, we often use hex notation: FFFFFF and 000000.

Also <span style="color:#8000FF;">(128, 0, 255) = 8000FF</span> is the color is purple: some red (128 = 80{sub}`16`) and as much blue as possible (255 = FF{sub}`16`), but no green at all (0 = 00{sub}`16`). And <span class="color-swatch" style="background-color: #FF7F00"></span> this color is red 255, green 127, and blue 0, which is <span class="color-swatch" style="background-color: #FF7F00"></span> FF7F00 in hex.

:::{for-you-to-do}
6. Represent these colors in hex notation:

   1. <span class="color-swatch" style="background-color: #0A78FF"></span>(10, 120, 255)
   2. <span class="color-swatch" style="background-color: #DC0ADC"></span>(220, 10, 220)
   3. <span class="color-swatch" style="background-color: #3CFF3C"></span>(60, 255, 60)
:::

:::{if-time}
:open:

7. Learn more about hex notation for RGB colors:

   - Explore this RGB/HEX color converter: [http://hex.colorrrs.com/](http://hex.colorrrs.com/)
   - Play with this [Interactive Color Wheel](http://www.mathsisfun.com/numbers/color-wheel-interactive.html)
   - Read more about [RGB colors and hexadecimal notation](http://www.mathsisfun.com/hexadecimal-decimal-colors.html).
:::

:::{learn}
In this activity, you learned about hexadecimal notation, how it relates to binary, and how it is used to represent RGB color values.
:::
