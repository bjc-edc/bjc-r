# Hexadecimal Representation

:::{todo}
BH: SCRAP.
:::

:::{todo}
This page has a lot of commented out text that should be read over and removed or moved. --MF, 12/18/17
:::

Typing long strings of ones and zeros is inconvenient and prone to error. A more efficient method is to use *hexadecimal* (base 16). *One* hex digit represents any whole number between 0 an 15. So eight digits of binary can be translated into two digits of hexadecimal, which is much easier and much less error-prone for humans.

:::{comment}
Mary should fix up the CSS in these tables some day. --MF, 12/18/17
:::

:::{div}
:class: bjc-table byte center

<table>
<tr><th colspan="12" scope="colgroup" align="center">Eight bits in base two...</th></tr>
<tr><th scope="col">2<sup>7</sup></th><th scope="col">2<sup>6</sup></th><th scope="col">2<sup>5</sup></th><th scope="col">2<sup>4</sup></th><th scope="col">2<sup>3</sup></th><th scope="col">2<sup>2</sup></th><th scope="col">2<sup>1</sup></th><th scope="col">2<sup>0</sup></th></tr>
<tr><td>128s place</td><td>64s place</td><td>32s place</td><td>16s place</td><td>eights place</td><td>fours place</td><td>twos place</td><td>ones place</td></tr>
<tr><th colspan="8" scope="colgroup" align="center">...is two digits in base 16.</th></tr>
<tr><th colspan="4" scope="col">16<sup>1</sup></th><th colspan="4" scope="col">16<sup>0</sup></th></tr>
<tr><td colspan="4">sixteens place</td><td colspan="4">ones place</td></tr>
</table>
:::

:::{div}
:class: bjc-table byte center

<table>
<tr><th colspan="8" scope="colgroup" align="center">For example: 121<sub>10</sub> = 01111001<sub>2</sub> = 79<sub>16</sub></th></tr>
<tr><th scope="col">0</th><th scope="col">1</th><th scope="col">1</th><th scope="col">1</th><th scope="col">1</th><th scope="col">0</th><th scope="col">0</th><th scope="col">1</th></tr>
<tr><td colspan="4">7</td><td colspan="4">9</td></tr>
</table>
:::

::::{sidenote}
:size: big

Place value notation uses only one digit in each place. We need to represent 0 through 15, and we have digits for 0-9, so we choose A-F for the remaining values:

:::{div}
:class: bjc-table byte

| 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- |
| A | B | C | D | E | F |
:::
::::

In&nbsp;**base 16**, there are sixteen digits (0-9 and A-F), and each place is worth&nbsp;*sixteen*&nbsp;times the place to its right.&nbsp;One hex digit has 16 possible values, the equivalent of four binary digits (bits).

```{image} ../../../../../img/4-internet/hex-places.jpg
:alt: "place values in hexadecimal 3B7: 3 256's 11 16's 7 1's"
:class: indent noshadow
```

:::{comment}
Mary, you reduced this katex with a style tag (not proper CSS) because you couldn't figure out how to make it work with CSS. Fix this later. --MF, 12/18/17
:::

This stands for $3 \times 256 + 11\times 16 +7\times 1$ or 951.

:::{for-you-to-do}
1. ```{image} ../../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Watch this Hexadecimal and Binary Timer Snap! program run. The top row counts in binary, the middle in decimal, the bottom in hex. Write a description of the hex counter's behavior.

   ```{image} ../../../../../img/4-internet/hex-timer-preview.gif
   :alt: "Hexadecimal timer"
   :class: indent
   ```
:::

## Reading Hexadecimal

::::{endnote}
**Base 16** uses **powers of sixteen** instead of powers of two or ten. Place values in hexadecimal represent the units place (16{sup}`0` = 1), the sixteens place (16{sup}`1` = 16), the two hundred fifty-sixes place (16{sup}`2` = 256), the four thousand ninety-sixes place (16{sup}`3` = 4096), etc. So, for example:

:::{div}
:class: center

3B{sub}`16` &nbsp; = &nbsp; 3 × 16{sup}`1` &nbsp;+&nbsp; 11 × 16{sup}`0` &nbsp; = &nbsp; 48 &nbsp;+&nbsp; 11 &nbsp; = &nbsp; 59{sub}`10`
:::
::::

:::::{take-note}
To translate from hexadecimal (for example, 7B3{sub}`16`) to base 10, **first, write the digits on paper. Then write out the hexadecimal place values**: start at the right with 1, then write 16 in the next place to the left, then write 256 (which is 16{sup}`2`), and so on. *Each new place will be worth 16 times the one to its right.*

::::{sidenote}
Remember: A-F cover the digits after 9:

:::{div}
:class: bjc-table byte

| 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- |
| A | B | C | D | E | F |
:::
::::

:::{div}
:class: bjc-table byte indent

<table>
<tr><th scope="col">7</th><th scope="col">B</th><th scope="col">3</th></tr>
<tr><td>256</td><td>16</td><td>1</td></tr>
<tr><td colspan="3"><img src="../../../../../img/8-recursive-reporters/r-to-l.png" alt="right-to-left arrow" class="noshadow"></td></tr>
</table>
:::

So, 7B3{sub}`16` = (7 × 256) + (11 × 16) + (3 × 1) = 1792 + 176 + 3 = 1971{sub}`10`.
:::::

::::{for-you-to-do}
2. :::{sidenote}
   :size: big

   FF{sub}`16`\
   = (15 × 16{sup}`1` + 15 × 16{sup}`0`){sub}`10`\
   = (15 × 16 + 15){sub}`10`\
   = 255{sub}`10`
   :::

3. Translate these hexadecimal numerals into base 10 notation:

   1. AF{sub}`16`
   2. 5D{sub}`16`
   3. 18{sub}`16`
   4. 3E8{sub}`16`

   :::{endnote}
   A numeral such as 11 means *eleven* in the usual decimal notation, or *three* if it is a binary numeral, or *seventeen* in hexadecimal notation. The only way you know that the "18" in part (c) above doesn't mean *eighteen* is that subscript "16" means hexadecimal.
   :::
::::

## Writing Hexadecimal

::::{take-note}
To translate from base 10 (for example, 299{sub}`10`) to base 16, **first write out the hexadecimal place values** by *multiplying by 16 moving left from the units place* until you get to a value larger than your number (4096 for this example). **Then think**, "My number is smaller than 4096, so I leave that place blank. But I can subtract two hundred fifty-six once, so I write a 1 there, and there's 43 left. Now, I can subtract two sixteens, and there's 11 left. And 11 is B in hex."

:::{div}
:class: bjc-table remainders indent

<table>
<tr><td>299</td></tr>
<tr><td>43</td></tr>
<tr><td>11</td></tr>
<tr><td>0</td></tr>
</table>
:::

:::{div}
:class: bjc-table byte

<table>
<tr><td colspan="4"><img src="../../../../../img/8-recursive-reporters/r-to-l.png" alt="right-to-left arrow" class="indent noshadow"></td></tr>
<tr><th scope="col">4096</th><th scope="col">256</th><th scope="col">16</th><th scope="col">1</th></tr>
<tr><td></td><td>1</td><td>2</td><td>B</td></tr>
</table>
:::

Now, read the number off: 12B{sub}`16` = 299{sub}`10`.
::::

:::{for-you-to-do}
3. Translate these **decimal numerals** to **hexadecimal** notation:

   1. 59
   2. 144
   3. 229
   4. 316
:::

Notice that the algorithms for converting between binary and decimal are the same as the algorithms for converting between hexadecimal and decimal. These algorithms can be used to convert to and from *any* base.

:::{if-time}
4. ```{image} ../../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   This algorithm runs into a problem after base 36. What's the problem and what's the solution?

5. Convert 299{sub}`10` to base 7.
:::

:::{todo}
In the future, consider moving [8.3.3](../../../8-recursive-reporters/2-base-conversion/1-binary-conversion.md) and [8.3.4](../../../8-recursive-reporters/2-base-conversion/2-base-conversion.md) here as TIF and removing from 8.3. --MF, 12/1/17
:::
