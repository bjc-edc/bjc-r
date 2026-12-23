# Binary Sequences

:::{todo}
MF: lightly clean up to make the text more concise
:::

:::{todo}
In case someone wants to do more with the project one day:

- The color version of the project ([U6L1-TranslatingBinary\_color.xml](https://bjc.edc.org/bjc-r/prog/6-computers/U6L1-TranslatingBinary_color.xml)) breaks Snap! because of an unresolved bug ([#1873](https://github.com/jmoenig/Snap--Build-Your-Own-Blocks/issues/1873)).
- The PHP script that I used to get the binary sequences for images is here: [/bjc-r/utilities/colorreader.php](https://bjc.edc.org/bjc-r/utilities/colorreader.php). Edit the \$im variable initialization (currently line 9) to change the path of the color file exported into a binary sequence, and edit the \$imbw initialization (currently line 59) to change the B&W file. It would be amazing to incorporate this into the project, but that would require being able to handle uploaded images or images with an existing URL, and I haven't thought through that possibility yet. --MF, 11/30/17
:::

:::{learn}
**On this page,** you will learn more about how information is represented inside the computer as sequences of bits.
:::

:::{sidenote}
In many programming languages there's a convention that every text string ends with a *null* byte, in which all eight bits are zero, a code that's reserved for this purpose. So our "`Welcome...`" string might actually occupy 44 bytes.
:::

So far we've been working with small chunks of data, from Boolean values (one bit) to characters (eight bits). But of course some information in your computer or smartphone is much bigger than that. For starters, characters aren't generally used one at a time; they're used in *text strings* such as "`Welcome to the Beauty and Joy of Computing.`" These 43 characters occupy 43 bytes of computer memory. But the real champion users of space are media files: pictures, sounds (mostly music), and video.

If we could see inside the memory's bits, a section of the memory might look something like this:

:::{div}
:class: blockquote

`01000001001000000111001101101101011000010111001001110100001000000111000001101000011011110110111001100101001011000010000001101100011010010110101101100101001000000111100101101111011101010111001000100000011011000110000101110000011101000110111101110000001000000110111101110010001000000110010001100101011100110110101101110100011011110111000000100000011000110110111101101101011100000111010101110100011001010111001000101100001000000110001101100001011011100`
:::

{anchor}`vocab-1`

:::{vocab}
\: **Binary Sequence**

A **binary sequence** (also called a *bitstream*) is a string of ones and zeros.
:::

That shows just 449 bits. A 16GB cell phone has 16 gigabytes (about 16 billion bytes) of storage with each byte containing 8 bits. That's 128,000,000,000 bits. Printed on paper as ones and zeros, the 16GB phone's memory would take nearly 40,000,000 pages. The information in storage—whether it is a text message, a photograph, a song, a computer program, or a list of phone numbers—all looks the same, like a sequence of bits that are either On or Off (one or zero), a *binary sequence*.

::::::{endnote}
:::::{dropdown} How much information fits in a gigabyte?
Here are a few rough examples of what kind of data would fit in how much memory:

:::{div}
:class: bjc-table byte indent

| name | amount | example |
| --- | --- | --- |
| bit | either a 1 or a 0 | 1 |
| byte | 8 bits | 11011001 |
| kilobyte | 2{sup}`10` (1,024) bytes | a couple of paragraphs |
| megabyte | 2{sup}`20` (1,048,576) bytes | about 1 book |
| gigabyte | 2{sup}`30` (1,073,741,824) bytes | a little more than 1 CD |
| terabyte | 2{sup}`40` (1,099,511,627,776) bytes | about 1,500 CDs |
| petabyte | 2{sup}`50` (1,125,899,906,842,624) bytes | about 20 million filing cabinets of text |
| exabyte | 2{sup}`60` (1,152,921,504,606,846,976) bytes | about 20% of all the words ever spoken by humankind |
:::

As we write this in 2017, it's common to have a terabyte disk drive on your desk. Web services deal with petabytes or exabytes of data.

::::{dropdown} Where do these prefixes like "tera-" and "peta-" come from?
When we write big numbers, we put commas every three digits (counting from the right). Each group of three has a name: thousand, million, billion, and so on. So, the number 1,234,567,890 is pronounced "one billion, 234 million, 567 thousand, 890." Those group names ("thousand" and so on) also have prefix names used in metric measurements:

:::{div}
:class: bjc-table byte indent

<table>
<tr><th scope="col">prefix</th><th scope="col">amount</th><th scope="col">amount as numeral</th></tr>
<tr><td>kilo-</td><td>thousand</td><td>1,000</td></tr>
<tr><td>mega-</td><td>million</td><td>1,000,000</td></tr>
<tr><td>giga-</td><td>billion</td><td>1,000,000,000</td></tr>
<tr><td>tera-</td><td>trillion<br>(a million million)</td><td>1,000,000,000,000</td></tr>
<tr><td>peta-</td><td>quadrillion</td><td>1,000,000,000,000,000</td></tr>
<tr><td>exa-</td><td>quintillion<br>(a billion billion)</td><td>1,000,000,000,000,000,000</td></tr>
</table>
:::

Digits for groupings smaller than one (fractions) have metric prefixes too:

:::{div}
:class: bjc-table byte indent

| prefix | amount | amount as fraction |
| --- | --- | --- |
| milli- | thousandth | 1/1,000 |
| micro- | millionth | 1/1,000,000 |
| nano- | billionth | 1/1,000,000,000 |
| pico- | trillionth | 1/1,000,000,000,000 |
| femto- | quadrillionth | 1/1,000,000,000,000,000 |
| atto- | quintillionth | 1/1,000,000,000,000,000,000 |
:::

The fractional names are used to measure times in the computer, such as a nanosecond memory access time, or distances between wires on a chip, which are measured in nanometers.
::::
:::::
::::::

{ap-standard}`DAT-1.A.6`

"Binary sequence" is a very broad category, and often, several layers of abstraction are built on it. For example, you can include a picture in an email or text message, in which case, the *message* includes a *picture*, which is a kind of *file*, which is a kind of *binary sequence*.

::::{for-you-to-do}
1. :::{todo}
   It's unclear what to do here. It might be better to give them some strings to translate. --MF, 6/1/20

   Brian has more or less convinced Mary to change the block names from "convert decimal to binary" to "convert number to binary" and vice versa AND they both agreed to drop the recursion inside the `convert number to binary` block. The starter project, solutions, and references to it in the page will all need edits. We haven't decided if changes are needed on the Binary Representation page. --MF, 6/5/20
   :::

   [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/4-internet/U4L4-TranslatingBinary.xml)

   Take a look at these 3 custom blocks that you will use to explore binary sequences:

   - A reporter that accepts a string of text as input and translates that text into a binary sequence:

     ```{image} ../../../../img/6-computers/translate-text-to-binary.png
     :alt: "translate text () to binary sequence"
     :class: indent
     ```

   - A reporter that accepts a binary sequence as input and translates it into text:

     ```{image} ../../../../img/6-computers/translate-binary-to-text.png
     :alt: "translate binary sequence () to text"
     :class: indent
     ```

   - :::{sidenote}
     :size: big

     You can use the second and third inputs to control where the block breaks the sequence to start a new line and also how large the image is drawn.
     :::

     A command block that accepts a binary sequence as input and draws a black and white image on the stage where each 0 in the sequence becomes a white "pixel" and each 1 becomes a black "pixel."

     ```{image} ../../../../img/6-computers/translate-binary-to-image.png
     :alt: "translate binary sequence () to B&W image that is () pixels wide and scaled by factor of ()"
     :class: indent
     ```

2. Translate a short text string into a binary sequence.

   - :::{sidenote}
     The quotes tell Snap! that the binary sequence should be saved "as is." Without some text at the beginning, Snap! will think your binary sequence is a number, and it would remove any zeros at the front, which would change the interpretation of where each byte begins and ends.
     :::

     Find the `set (`{var}`output``) to...` instruction and **change the input text** to a short text string of your choosing. The reported binary sequence will be stored in the {var}`output` variable with quotes around it.

     ```{image} ../../../../img/6-computers/set-output-to-translate-text.png
     :alt: "set (output) to (translate text (Beauty and Joy of Computing) to binary sequence)"
     :class: indent
     ```

   - Access the output by right-clicking (or control-clicking) on the OUTPUT watcher on the stage and choosing "export..." The binary sequence will download as a text file. Copy the binary sequence out of the file, but not the quotes.

     ```{image} ../../../../img/6-computers/exporting-output-watcher.png
     :alt: "image of output watcher on stage storing a binary sequence with the drop-down menu open and 'export...' option selected"
     :class: indent
     ```

3. :::{endnote}
   Even Snap! has bugs. When you paste this data into Snap!, it may extend beyond the edges of the box. Developers are working to fix this.

   ```{image} ../../../../img/6-computers/binary-sequences-bug.png
   :alt: "image of output pasted into block and extending past the edges of the block"
   :class: indent
   ```
   :::

   Paste the outputted binary sequence into the `translate binary sequence to text` block and run it. (It may take a moment to report.)

   - Is your original text reported back? (If not, you may have included the quotes or lost a bit or two while copying.)

   - Once you've gotten your original text to report back, try making some changes.

     - What happens if you change one bit?
     - What happens if you add a bit somewhere in the middle of the sequence?
     - What happens if you add a bit at the beginning?

4. {ap-standard}`DAT-1.A`

   Go back to the exported output.txt file and copy your original binary sequence again (without the quotes). Paste it into the `translate binary sequence to B&W image` block and run the block. You are not likely to see anything meaningful. Why not?

5. Try this binary sequence in `translate binary sequence to B&W image` with the second input set to {var}`14` pixels wide:

   :::{div}
   :class: indent

   `00000110000000000001000110000000010000000000001100100110000011111111000001100111100000010010110011000111001111100000100110110000000001000000000000110000000000111000000011000100011000010000000100000110000110000000111111000000`
   :::

   You see should something like the BJC logo:

   ```{image} ../../../../img/web/bjc-logo.png
   :alt: "Beauty and Joy of Computing logo: a 'b,' a 'j,' and a 'c' looking like two eyes and a nose with a smile below"
   :class: indent
   ```

6. {ap-standard}`DAT-1.A`

   What do you get if you translate that same binary sequence into text? Why?
::::

{ap-standard}`DAT-1.A.8, DAT-1.A.9, DAT-1.A.10`

{anchor}`vocab-2`

:::{vocab}
:size: big

\: **Analog**, **Sampling**, and **Sampling Rate**

**Analog** data have values that change smoothly, unlike digital data which change in discrete intervals.

**Sampling** means measuring values, called **samples**, of an analog signal at regular intervals.

The **sampling rate** is the number of samples measured per second.
:::

Not all data are naturally digital. (That is, they may not be individual values that can be represented in the form of binary sequences.) Some real-world values (such as the pitch and volume of music, the colors of a painting, or the position of a sprinter during a race) change smoothly over time or position; they are *analog*. When analog data are encoded digitally (as bits on a computer), their values are approximated. This is an example of abstraction. The continuously changing air pressure of a sound, for example, is *sampled* (measured) thousands of times a second, and the samples are stored as bits.

::::{endnote}
:::{dropdown} More examples, please.
A text is a finite number of characters, each of which comes from a finite alphabet. So a book without pictures is naturally digital. When a piece of music is written down, there are a finite number of possible notes, so there's a finite "alphabet" of symbols such as ♫ or 𝄢, and the piece of music uses only finitely many of them. So the *score,* the written notation for the music, is naturally digital. But the actual sound of words being read or music being played includes much more information (such as they way someone says the words, their accent, or the way each instrument sounds). So speech and musical performance are *not* naturally digital.
:::
::::

:::{take-note}
So if pictures, music, and words all look the same in memory—all binary sequences—how can the computer tell what any chunk of memory actually is? For example, should the sequence 01000001 be interpreted as the number 65, the letter A, a rather dark shade of red, or something else?

{ap-standard}`DAT-1.A.7`

The meaning of a sequence of bits depends on the context in which it is used. What exactly do we mean by "context"? How does a programming language know whether to interpret a bit sequence as an integer, a picture, a string of characters, an instruction, or something else? There's always *another* bit sequence somewhere that encodes the **data type** of the bit sequence.
:::

{ap-standard}`AAP-1.A.3 first sentence`

But different languages use data types differently. In high-level languages, that data type code is attached to *the value itself.* In lower-level languages, when you make a variable, you have to say what type of value it will contain, and the data type is attached to the *variable*, so you can't get exact answers when the values are integers and *also* be able to handle non-integer values of the same variable. So instead of seeing

```{image} ../../../../img/4-internet/varfoo.png
:alt: "script variables (foo)"
:class: indent
```

you see things like

```{image} ../../../../img/4-internet/intfoo.png
:alt: "integer (foo)"
:class: indent
```

{ap-standard}`AAP-1.A.4`

Snap! has strengths that many programming languages do not, and it's very likely that your *next* year's computer science class will use one of those other languages. If that's the case, you'll have to make sure that the data type you declare for a variable matches what you are going to put in it.

:::::{for-you-to-do}
7. This question is similar to those you will see on the AP CSP exam.

   {anchor}`self-check-1`

   ::::{self-check}
   A particular online retail company uses 9-bit binary sequences to identify each unique product for sale. Expecting to increase the number of products it sells, the company is planning to switch to 10-bit binary sequences. Which of the statements below best describes the consequence of using 10-bit sequences instead of 9-bit sequences?

   :::{choice} Two more products can be identified uniquely.
   Compute how many products can be identified before and after the change.
   :::

   :::{choice} Ten more products can be identified uniquely.
   Compute how many products can be identified before and after the change.
   :::

   :::{choice} Twice as many products can be identified uniquely.
   :correct:

   Correct. Before 2{sup}`9`=512 products could identified and now 2{sup}`10`=1024 products can be identified.
   :::

   :::{choice} Ten times as many products can be identified uniquely.
   Compute how many products can be identified before and after the change.
   :::
   ::::
:::::

:::{if-time}
8. Look inside the `translate text to binary sequence` and `translate binary sequence to text` reporters. **Describe how these two reporters work.** There are several custom blocks inside:

   - `pack 8-bit byte` takes a binary sequence of 8 bits or less and add enough zeros to the front to make a whole byte. How is this used?
   - `translate text to Unicode list` takes a text string and outputs a list of each character's Unicode value. Why is a list output helpful here?
:::
