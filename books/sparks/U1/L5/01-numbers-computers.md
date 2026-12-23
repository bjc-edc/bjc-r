# Numbers and Computers

:::{todo}
Consider cutting into two pages. --MF, 1/11/23
:::

:::{todo}
Next time around, we should add content to cover (maybe an extra page like 1.6.4, Emoji Deep Dive):

**2-NI-05: Explain how physical and digital security measures protect electronic information.** Information that is stored online is vulnerable to unwanted access. Examples of physical security measures to protect data include keeping passwords hidden, locking doors, making backup copies on external storage devices, and erasing a storage device before it is reused. Examples of digital security measures include secure router admin passwords, firewalls that limit access to private networks, and the use of a protocol such as HTTPS to ensure secure data transmission.

**2-IC-23: Describe tradeoffs between allowing information to be public and keeping information private and secure.** Sharing information online can help establish, maintain, and strengthen connections between people. For example, it allows artists and designers to display their talents and reach a broad audience. However, security attacks often start with personal information that is publicly available online. Social engineering is based on tricking people into revealing sensitive information and can be thwarted by being wary of attacks, such as phishing and spoofing.

--MF, 10/23/21
:::

:::{learn}
In this activity, you will learn how to use Snap! like a calculator and how computers store numbers.
:::

## Crunching Numbers

Snap! can do calculations just like a calculator. You can even nest operations inside each other, and they will behave just like when you use parentheses in a math expression.

```{image} ../../../../img/blocks/plus.png
:alt: "() + ()"
:class: indent
```

```{image} ../../../../img/blocks/minus.png
:alt: "() - ()"
:class: indent
```

```{image} ../../../../img/blocks/times.png
:alt: "() × ()"
:class: indent
```

```{image} ../../../../img/blocks/divide.png
:alt: "() / ()"
:class: indent
```

::::{for-you-to-do}
:::{todo}
Need to update alt text on these load-save.png images throughout Sparks. --MF 07/15/24
:::

1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:sparks/prog/U1/lab05/numbers-bits-electricity.xml)

2. Build and run each of the following expressions:

   1. ![20 × 5](../../../../sparks/img/U1/lab05/20x5.png)
   2. ![(20 × 5) / 4](<../../../../sparks/img/U1/lab05/(20x5)div4.png>)
   3. ![28 - ((20 × 5) / 4)](<../../../../sparks/img/U1/lab05/28-((20x5)div4).png>)
::::

Notice that for the expression ![(20 × 5) / 4](<../../../../sparks/img/U1/lab05/(20x5)div4.png>), the first input to the ![() / (4)](../../../../sparks/img/U1/lab05/div4.png) block is the output of the ![20 × 5](../../../../sparks/img/U1/lab05/20x5.png) block (that is, 100), so this expression means (20 × 5) / 4.

Similarly for the expression ![28 - ((20 × 5) / 4)](<../../../../sparks/img/U1/lab05/28-((20x5)div4).png>), the second input to the ![(28) - ()](../../../../sparks/img/U1/lab05/28-.png) block is the output of the ![(20 × 5) / 4](<../../../../sparks/img/U1/lab05/(20x5)div4.png>) expression (that is, 25), so this expression means 28 - ((20 × 5) / 4). You can imagine the rounded corners of the blocks to be parentheses.

::::{for-you-to-do}
3. Build Snap! expressions to calculate the following:

   :::{comment}
   55, 27
   :::

   1. 5 × (7 + 4)
   2. (11 – (48 / 6)) × 9
::::

::::{if-time}
:open:

4. Build Snap! expressions to calculate the following:

   :::{comment}
   239, 10
   :::

   1. (2 × (10^2)) + (3 × (10^1)) + (9 × (10^0))
   2. (1 × (2^3)) + (0 × (2^2)) + (1 × (2^1)) + (0 × (2^0))
::::

## Numbers Systems for Humans vs. Machines

:::{comment}
[CSP treatment of binary](course:csp/internet/representation-compression/binary)
:::

The numbers you use in daily life are *decimal* numerals.

{anchor}`vocab-1`

::::::{vocab}
:size: full

\: **Decimal Numerals**

A **decimal numeral** is part of the base 10 system, the system we learn by counting on ten fingers.

In base 10, there are ten digits (0-9), and each place is worth ten times as much as the place to its right.

:::::{endnote}
::::{dropdown} For example, consider the number 239...
:::{div}
:class: indent bordered-table three-col

2

3

9

100s place

10s place

1s place
:::

The number 239 is equal to (2 × 100) + (3 × 10) + (9 × 1). You could write it in Snap! like this:

```{image} ../../../../sparks/img/U1/lab05/239-decimal-reporting.png
:alt: "((2 × 100) + (3 × 10)) + (9 × 1) reporting 239"
:class: indent
```
::::
:::::
::::::

:::::{for-you-to-do}
5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Describe each of the digits and their place values for the decimal numeral 2405.

   ::::{endnote}
   :::{dropdown} Want to see how you might describe the decimal numeral 1023 as an example?"
   In the number 1023, there is a 1 in the thousands place, a 0 in the hundreds place, a 2 in the tens place, and a 3 in the ones place.

   That means there is one thousand, the two tens make twenty, and then we have three. So, the number is one thousand twenty-three.
   :::
   ::::
:::::

Instead of counting on ten fingers like people, computers count with only *two* options: on and off. So, computers store numbers as *binary* numerals. All their calculations are in binary. They convert the decimal numerals we use to interact with computers into binary numerals before performing any calculations.

{anchor}`vocab-2`

::::::{vocab}
:size: full

\: **Binary Numerals**

A **binary numeral** is part of the base 2 system.

In base 2, there are two digits (0-1), and each place is worth twice times as much as the place to its right.

:::::{endnote}
::::{dropdown} For example, consider the binary numeral 1010...
:::{div}
:class: indent bordered-table four-col

1

0

1

0

8s place

4s place

2s place

1s place
:::

We can figure out the decimal equivalent by adding up all the places that have a one (that is, 8 + 2 = 10). You could write it in Snap! like this:

```{image} ../../../../sparks/img/U1/lab05/1010-binary-reporting.png
:alt: "(((1 × 8) + (0 × 4)) + (1 × 2)) + (0 × 1) reporting 1010"
:class: indent
```
::::
:::::
::::::

::::::{for-you-to-do}
6. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)

   :::{comment}
   13, 39, 56
   :::

   1. Find the decimal representation for the binary numeral 1011.
   2. Find the decimal representation for the binary numeral 100111.
   3. Find the decimal representation for the binary numeral 111000.

   :::::{endnote}
   ::::{dropdown} Need help reading binary?
   ```{image} ../../../../img/4-internet/decimal-places.jpg
   :alt: "place values in decimal 3761: 3 1000's 7 100's 6 10's 1 1's"
   :class: imageRight
   ```

   In **base 10** notation, each place value represents a **power of ten**: the units place (10{sup}`0` = 1), the tens place (10{sup}`1` = 10), the hundreds place (10{sup}`2` = 100), the thousands place (10{sup}`3` = 1000), etc. So, for example:

   :::{div}
   :class: center

   3761 &nbsp; = &nbsp; 3 × 10{sup}`3` &nbsp;+&nbsp; 7 × 10{sup}`2` &nbsp;+&nbsp; 6 × 10{sup}`1` &nbsp;+&nbsp; 1 × 10{sup}`0`
   :::

   ```{image} ../../../../img/4-internet/binary-places(18).jpg
   :alt: "place values in binary 10010: 1 16's 0 8's 0 4's 1 2's 0 1's"
   :class: imageRight
   ```

   **Base 2** uses the same idea but with **powers of two** instead of powers of ten. Binary place values represent the units place (2{sup}`0` = 1), the twos place (2{sup}`1` = 2), the fours place (2{sup}`2` = 4), the eights place (2{sup}`3` = 8), the sixteens place (2{sup}`4` = 16), etc. So, for example:

   :::{div}
   :class: center

   10010{sub}`2` &nbsp; = &nbsp; **1 × 2{sup}`4`** &nbsp;+&nbsp; 0 × 2{sup}`3` &nbsp;+&nbsp; 0 × 2{sup}`2` &nbsp;+&nbsp; **1 × 2{sup}`1`** &nbsp;+&nbsp; 0 × 2{sup}`0` &nbsp; = &nbsp; 16 &nbsp;+&nbsp; 2 &nbsp; = &nbsp; 18{sub}`10`
   :::
   ::::
   :::::
::::::

:::{if-time}
:open:

7. Try writing a number in binary and see if a friend can convert back to your original number. If they have trouble, go through both calculations (yours and theirs) together. If they succeed in finding your original number, try a bigger number!
8. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Try writing out all the binary numerals from 1 to 16. What do you notice?
:::

:::{learn}
In this activity, you explored calculations in Snap! and learned to read numbers in binary representation.
:::
