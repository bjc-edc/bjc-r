# Binary Representation

We've looked at how the number of bits used to represent an integer affects how big it can be. Now we turn to the specific way a single-word integer is encoded as bits.

{anchor}`vocab-1`

:::{vocab}
\: **Bit**

{ap-standard}`DAT-1.A.3`

The word "bit" is an abbreviation for ***bi**nary digi**t**.*
:::

{ap-standard}`DAT-1.C.1`

People generally use base ten (decimal) digits to write numbers. Computers use base two (binary).

{ap-standard}`DAT-1.C.3`

In **base 10**, there are ten digits (0-9), and each place is worth *ten* times as much as the place to its right.

```{image} ../../../../img/4-internet/decimal-places.jpg
:alt: "place values in decimal 3761: 3 1000's 7 100's 6 10's 1 1's"
:class: indent noshadow
```

{ap-standard}`DAT-1.C.2`

In **binary, base 2**, there are only two digits (0 and 1), and each place is worth *two* times the place to its right.

```{image} ../../../../img/4-internet/binary-places.jpg
:alt: "place values in binary 1101: 1 8's 1 4's 0 2's 1 1's"
:class: indent noshadow
```

:::{endnote}
The subscript 2 on 1101{sub}`2` means the 1101 is in base 2. Numbers are normally written in base 10, so a subscript 10 is only used when needed for clarity.
:::

## Reading Binary

{ap-standard}`DAT-1.C.5`

In **base 10** notation, each place value represents a **power of ten**: the units place (10{sup}`0` = 1), the tens place (10{sup}`1` = 10), the hundreds place (10{sup}`2` = 100), the thousands place (10{sup}`3` = 1000), etc. So, for example:

:::{div}
:class: center

9827 &nbsp; = &nbsp; 9 × 10{sup}`3` &nbsp;+&nbsp; 8 × 10{sup}`2` &nbsp;+&nbsp; 2 × 10{sup}`1` &nbsp;+&nbsp; 7 × 10{sup}`0`
:::

{ap-standard}`DAT-1.C.4`

```{image} ../../../../img/4-internet/binary-places(18).jpg
:alt: "place values in binary 10010: 1 16's 0 8's 0 4's 1 2's 0 1's"
:class: imageRight
```

**Base 2** uses the same idea but with **powers of two** instead of powers of ten. Binary place values represent the units place (2{sup}`0` = 1), the twos place (2{sup}`1` = 2), the fours place (2{sup}`2` = 4), the eights place (2{sup}`3` = 8), the sixteens place (2{sup}`4` = 16), etc. So, for example:

:::{div}
:class: center

10010{sub}`2` &nbsp; = &nbsp; **1 × 2{sup}`4`** &nbsp;+&nbsp; 0 × 2{sup}`3` &nbsp;+&nbsp; 0 × 2{sup}`2` &nbsp;+&nbsp; **1 × 2{sup}`1`** &nbsp;+&nbsp; 0 × 2{sup}`0` &nbsp; = &nbsp; 16 &nbsp;+&nbsp; 2 &nbsp; = &nbsp; 18{sub}`10`
:::

::::{take-note}
To translate from binary (for example, 101101{sub}`2`) to base 10, **first, write the number out on paper. Then write out the binary place values** by *doubling left from the units place*:

:::{sidenote}
:size: big

101101{sub}`2` has only six digits, so we don't need powers of two to the left of that.
:::

:::{comment}
Instead of the big blue arrow that nobody understands, let's use five small blue arrows between the cells of the second row.
:::

:::{div}
:class: bjc-table byte indent

<table>
<caption><span class="visually-hidden">Translating 101101 from binary to base 10: each binary digit above its place value</span><img src="../../../../img/8-recursive-reporters/r-to-l.png" alt="right-to-left arrow" class="indent noshadow"></caption>
<tr><th scope="col">1</th><th scope="col">0</th><th scope="col">1</th><th scope="col">1</th><th scope="col">0</th><th scope="col">1</th></tr>
<tr><td><strong>32</strong></td><td>16</td><td><strong>8</strong></td><td><strong>4</strong></td><td>2</td><td><strong>1</strong></td></tr>
</table>
:::

This means that this number is, in base 10, 32 + 8 + 4 + 1 = 45. So, 101101{sub}`2` = 45{sub}`10`.
::::

:::{for-you-to-do}
1. {ap-standard}`DAT-1.C part a`

   Translate these binary representations into base 10 notation:

   1. 101{sub}`2`
   2. 111{sub}`2`
   3. 1010011{sub}`2`
   4. 1000000000{sub}`2`
:::

## Writing Binary

::::{take-note}
To translate from base 10 (like 89{sub}`10`) to base 2, **first write out the binary place values** by *doubling left from the units place* until you get to a value larger than your number (128 for this example). **Then think**, "I can take out a 64, so I write a 1 there, and there's 25 left (89&nbsp;−&nbsp;64). I have 0 thirty-twos, because I only have 25. But I can take out 16, and there's 9 left. So, 8 and 1 are the last nonzero bits.

:::{todo}
Mary, this is a sloppy use of tables when I probably should be using some kind of CSS. Fix later. --MF, 12/8/17 There is a commented out, incorrect sidenote here. -bh
:::

:::{div}
:class: bjc-table remainders indent

<table>
<tr><td>89<br> 25<br> 9<br> 1<br> 0</td></tr>
</table>
:::

:::{div}
:class: bjc-table byte indent

<table>
<caption><span class="visually-hidden">Translating 89 from base 10 to binary: each place value above its binary digit</span><img src="../../../../img/8-recursive-reporters/r-to-l.png" alt="right-to-left arrow" class="indent noshadow"></caption>
<tr><th scope="col">128</th><th scope="col">64</th><th scope="col">32</th><th scope="col">16</th><th scope="col">8</th><th scope="col">4</th><th scope="col">2</th><th scope="col">1</th></tr>
<tr><td></td><td><strong>1</strong></td><td>0</td><td><strong>1</strong></td><td><strong>1</strong></td><td>0</td><td>0</td><td><strong>1</strong></td></tr>
</table>
:::

:::{todo}
I'm confused about why the arrow is going from right to left. Will that confuse students? Most of the work happens going left to right. Maybe there should be another arrow below the table that goes the other way... --MF, 2/12/18 It may be left over from when we were using the correct algorithm, which does go right to left. -bh
:::

Now, read the number off: 1011001{sub}`2` = 89{sub}`10`.
::::

Here's a more precise description of this *algorithm* to find the base 2 representation of any positive integer:

::::{div}
:class: list-lower-alpha

1. First, find the largest power of two that is less than the number.

2. Then, subtract that power of 2 from the number, keep the new number, and record a 1 in the place for that power of 2.

3. :::{comment}
   There is [Another Algorithm for Converting to Binary](https://bjc.edc.org/bjc-r/cur/programming/4-internet/4-representation-compression/5b-binary-alternate.html).\
   (Change from a "comment" to a "sidenote" when page is complete.) --MF, 11/20/17
   :::

   Then, determine if the next largest power of 2 that is less than the new number, and:

   - If it does, subtract that power of 2 from the number, keep the new number, and record a 1 in the place for that power of 2.
   - If it doesn't, keep the same number, and record a 0 for that power of 2.

   Repeat this whole step with the next largest power of 2 until you have a bit (1 or 0) for all the remaining places down to and including the ones place (by which point you should have nothing left of the original number).
::::

The string of ones and zeros you have recorded is the binary representation of your original number.

:::::{for-you-to-do}
2. {ap-standard}`DAT-1.C part a`

   Represent these base 10 numerals in binary (base 2):

   1. 63
   2. 64
   3. 65
   4. 129
   5. 128
   6. 127

3. {ap-standard}`DAT-1.C part b`

   Put these numbers in ascending order without converting them to decimal notation:

   - 1011001{sub}`2`
   - 11001{sub}`2`
   - 100001{sub}`2`
   - 101011{sub}`2`

4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)What was your algorithm for comparing these numbers?

5. This question is similar to those you will see on the AP CSP exam.

   {anchor}`self-check-1`

   ::::{self-check}
   A particular program uses 4 bits to represent whole numbers. When that program adds the numbers 9 and 7, the result is given as 0. Identify the best explanation of the result.

   :::{choice} Data was corrupted during the operation due to a technical glitch.
   While data corruption is possible, it is not a likely explanation for the recurrence of the result as one can demonstrate with repeated attempts to add 9 and 7.
   :::

   :::{choice} The result was due to a round-off error.
   There is no rounding done here.
   :::

   :::{choice} The result was due to an overflow error.
   :correct:

   Correct. 9+7=16, which is beyond the capacity of 4 bits to express. 0=(0000){sub}`2` is the first and 15=(1111){sub}`2` is the last integer expressible in a 4-bit system. 16=(10000){sub}`2` leads to an overflow.
   :::

   :::{choice} A floating-point representation was used to approximate the result.
   0 is not an approximation of 16.
   :::
   ::::
:::::
