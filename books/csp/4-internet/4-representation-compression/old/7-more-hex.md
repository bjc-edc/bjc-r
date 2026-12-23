# More About Hexadecimal

:::{todo}
BH: SCRAP. Two pages on... hexadecimal??
:::

:::{todo}
There is commented out content on this page that probably could be removed. --MF, 2/26/18
:::

We can pack four bits (binary digits) into one hexadecimal digit because 16 is a power of two (16 = 2{sup}`4`). So, a group of four bits represents a value between 0 and 15, and one hex digit also represents values from 0-15 (using 0-9 and A-F). This makes it easier to translate between binary and hex than between other bases.

Hexadecimal is an abstraction over binary: we use hexadecimal to abbreviate binary in a more readable way.

::::{sidenote}
You can create a table like this whenever you need one.

:::{div}
:class: bjc-table byte center

| binary | hex |
| --- | --- |
| 0000{sub}`2` | 0{sub}`16` |
| 0001{sub}`2` | 1{sub}`16` |
| 0010{sub}`2` | 2{sub}`16` |
| 0011{sub}`2` | 3{sub}`16` |
| 0100{sub}`2` | 4{sub}`16` |
| 0101{sub}`2` | 5{sub}`16` |
| 0110{sub}`2` | 6{sub}`16` |
| 0111{sub}`2` | 7{sub}`16` |
| 1000{sub}`2` | 8{sub}`16` |
| 1001{sub}`2` | 9{sub}`16` |
| 1010{sub}`2` | A{sub}`16` |
| 1011{sub}`2` | B{sub}`16` |
| 1100{sub}`2` | C{sub}`16` |
| 1101{sub}`2` | D{sub}`16` |
| 1110{sub}`2` | E{sub}`16` |
| 1111{sub}`2` | F{sub}`16` |
:::
::::

## Translating between Binary and Hex

:::{take-note}
To translate a binary numeral (for example, 1101011101{sub}`2`) to hexadecimal, **start by splitting it into groups of four bits**, from right to left (like this: <span class="blue">11</span> <span class="red">0101</span> <span class="darkgreen">1101</span>).

Then **determine the value of each group and write the corresponding hex digit** (look it up on the table at right).

For example: <span class="blue">11</span>{sub}`2` = <span class="blue">3</span>{sub}`16`, <span class="red">0101</span>{sub}`2` = <span class="red">5</span>{sub}`16`, and <span class="darkgreen">1101</span> = <span class="darkgreen">D</span>{sub}`16`. So, 1101011101{sub}`2` = 35D{sub}`16`.
:::

:::{for-you-to-do}
1. Translate these **binary numerals** to **hexadecimal** notation:

   1. 111011{sub}`2`
   2. 1101111{sub}`2`
   3. 10110001{sub}`2`
:::

:::{take-note}
To translate a hex numeral (like 4E1{sub}`16`) to binary, **write each hex digit as a group of four bits** (including any leading zeros).

For example: <span class="blue">4</span>{sub}`16` = <span class="blue">0100</span>{sub}`2`, <span class="red">E</span>{sub}`16` = <span class="red">1110</span>{sub}`2`, and <span class="darkgreen">1{sub}`16`</span> = <span class="darkgreen">0001</span>{sub}`2`. So, 4E1{sub}`16` = 010011100001{sub}`2` or just 10011100001{sub}`2` because we can drop the leading zero once the digits are all in their places.
:::

::::{for-you-to-do}
:::{sidenote}
:size: big

In practice, you rarely change number bases by hand, except of course on the AP exam. Once you understand the basic principles of these representations, it's perfectly fine to use a [Binary to Decimal to Hexadecimal Converter](https://www.mathsisfun.com/binary-decimal-hexadecimal-converter.html).
:::

2. Translate these **hexadecimal numerals** to **binary** notation:

   1. 18{sub}`16`
   2. 5D{sub}`16`
   3. F8{sub}`16`
::::

## Hexadecimal Colors

:::{vocab}
A **pixel** is a single dot of color on the computer screen. It's short for "picture element."
:::

Computers have several ways of representing color depending on the purpose. For example, three-color **RGB** (red, green, blue) is used for screen display, and four-color **CMYK** (cyan, magenta, yellow, black) is used for printing. On a computer screen, each **pixel** that makes up a picture is assigned an RGB color code that defined by the intensity of red, green, and blue in that color. These three color intensities each range from 0 to 255 (one byte is used for each of the three colors), which is 00 to FF in hex notation.

If <span style="color:#8000FF;"> (R, G, B) = (128, 0, 255), the color is purple: some red and as much blue as possible, but no green at all.</span> If all three colors are as bright as possible (all are 255), we see white; if they are as dark as possible (all are 0), we see black. Instead of writing (255, 255, 255) for white and (128, 0, 255) for purple, we often use hex notation: FFFFFF and 8000FF. And <span style="color:#FF7F00;"> this color is red 255, green 127, and blue 0</span>, which is <span style="color:#FF7F00;">FF7F00</span> in hex.

:::{endnote}
[Learn more about color codes.](7-more-hex.md#hint-color-codes)

{anchor}`hint-color-codes`

Sometimes a fourth number is used to represent the color *transparency,* like the ghost effect you used in your very first BJC project on [Unit 1 Lab 1 Page 3: Make It a Game](../../../1-introduction/1-building-an-app/4-keeping-score.md).

**RGB works well for *lights***, such as the tiny lights (pixels) in your computer screen, so it is great for computers. But it's not good for printers: no combination of Red, Green and Blue sprayed on paper would quite make black, zero of each would leave the paper white (not black), and artists know that mixing red and green paint does not make yellow (but that's how you make yellow with light: FFFF00). **Ink or paint colors are measured in *CMYK***: Cyan, Magenta, Yellow, and Black. And some colors such as brown and brick-red (darker than pure red) are hard to figure out in RGB units, even for display in lights. Another color system is called **HSB**, for *hue, saturation, brightness.*

Snap!'s system is similar to HSB. "Pen color" is hue (location on the rainbow), and "pen shade" is more or less saturation (zero means black, 100 means full rainbow color).
:::

:::{for-you-to-do}
3. Represent these colors in hex notation:

   1. <span style="color:#0095EB;">red 0, green 149, and blue 235</span>
   2. <span style="color:#805A00;">red 128, green 90, and blue 0</span>
   3. <span style="color:#A30054;">red 163, green 0, and blue 84</span>

4. Predict what this RGB color will look like based on its values: red 145, green 0, blue 226.

5. Predict what this *hex* RGB color will look like: 04FF61.

6. Another way to represent colors is by their names. For example, the color <span style="color:Indigo;">4B0082 is called Indigo</span> and the color <span style="color:SaddleBrown;">8B4513 is called SaddleBrown</span>. Compare these two representations (hex RGB codes vs. color names) in terms of: space required, ease of understanding, and ease of use.

7. Why do we use binary, decimal, *and* hexadecimal? Why not just one?

8. In earlier units, we used abstraction to describe creating custom blocks and abstract data types. Here, we use abstraction to talk about hexadecimal vs. binary. How can abstraction describe these very different things? What do these things have in common?
:::

:::{if-time}
9. Explore this RGB/HEX color converter: [http://hex.colorrrs.com/](http://hex.colorrrs.com/)
10. Play with this [Interactive Color Wheel](http://www.mathsisfun.com/numbers/color-wheel-interactive.html)
11. Read more about [RGB colors and hexadecimal notation](http://www.mathsisfun.com/hexadecimal-decimal-colors.html).
:::

:::{todo}
They have not seen the Libraries page referenced in this TIF. --MF, 6/13/19
:::

:::::{take-it-further}
::::{div}
:class: list-upper-alpha

1. :::{sidenote}
   As in all Snap! blocks, the numeric input slots take values represented in *base 10* (not hex). Each color component has a value between 0 and 255.
   :::

   Load the Snap! RGB library into one of your projects to explore RGB color further. In the File menu, choose "Libraries..." and then choose "Set RGB or HSV pen color" as shown on the [Libraries](../../../6-computers/1-abstraction/04-software-libraries.md) page.\
   This will give you a new "Pen" block: ![set pen color to r: (255) g: (0) b: (0)](../../../../../img/4-internet/set-pen-color-RGB.png)

   ```{image} ../../../../../img/6-computers/libraries-pen.png
   :alt: "Snap! 'Import library' dialog box highlighting 'Set RGB or HSV pen color' library"
   :class: indent
   ```
::::
:::::
