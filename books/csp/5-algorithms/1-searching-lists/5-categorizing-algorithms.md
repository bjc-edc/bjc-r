# Categorizing Algorithms

:::{todo}
## TG and solutions need to be checked. --MF, 12/19/18
:::

:::{learn}
**On this page**, you will compare four algorithms and learn how they each take a different category of time to run.
:::

::::{for-you-to-do}
1. Locate the ![25,000 integers starting from ()](../../../../img/5-algorithms/25000integers.png) block included in your project, and time it for various starting numbers.

   :::{div}
   :class: bjc-table bordered center standard

   | Starting Number | `25,000 integers` Time |
   | --- | --- |
   | 1000 |   |
   | 10,000 |   |
   | 100,000 |   |
   | 1,000,000 |   |
   | 10,000,000 |   |
   :::

2. ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Look at the table. How would you describe what happens to the time as the starting number gets bigger? Write a hypothesis about the pattern.

3. :::{sidenote}
   :size: big

   There are several different ways to sort a list, some of which you will learn about in Unit 8. This `sort` block uses an "insertion sort" algorithm.
   :::

   Locate the <img src="../../../../img/5-algorithms/sort.png" alt="sort &#x27;list input slot&#x27;" class="nopadtb"> block included in your project, and time it for each length list.

   :::{div}
   :class: bjc-table bordered center standard

   | Length of List | `Sort` Time |
   | --- | --- |
   | 10 |   |
   | 100 |   |
   | 1000 |   |
   :::

4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png)How would you describe what happens to the time as the size of the input list gets bigger? Write a hypothesis.
::::

You can classify algorithms by the amount of time they take to run.

::::{for-you-to-do}
{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Linear Time**, **Sublinear Time**, **Constant Time**, and **Quadratic Time**

- An algorithm takes **linear time** the number of steps is proportional to the input size; doubling the input size doubles the time required.
- An algorithm takes **sublinear time** if the number of steps grows more slowly than the size.
- An algorithm takes **constant time** if it takes the same number of steps regardless of input size.
- An algorithm takes **quadratic time** if the number of steps is proportional to the *square* of the input size.
:::

5. Look back at your table for `linear search`. Confirm that multiplying the list length by ten roughly multiplies the time taken by ten (*linear time*).
6. Look back at your table for `binary search`. Confirm that the search time for each word list is less than for linear search (*sublinear time*).
7. Look back at your table for `25,000 integers`. Confirm that it takes about the same amount of time regardless of the input (*constant time*).
8. Look back at your table for `sort`. Confirm that multiplying the list length by ten roughly multiplies the time taken by one hundred (*quadratic time*).
::::

The difference between linear search and binary search can be very important if you're searching in a list of ten million items, but the *most* important difference in algorithm efficiency is between polynomial time (proportional to any power of the input size) and exponential time.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Polynomial Time** and **Exponential Time**

- An algorithm takes **polynomial time** if the number of steps is less than or equal to a power of the size of the input, such as constant (*n*{sup}`0`), sublinear, linear (*n*{sup}`1`), quadratic (*n*{sup}`2`), or cubic (*n*{sup}`3`).
- An algorithm takes **exponential time** if the number of steps is proportional to an exponential function of the size of the input, such as 2<sup>*n*</sup>, 10<sup>*n*</sup>, etc., which is much slower than any polynomial.
:::

In an exponential time algorithm, just *adding 1* to the input size (*n*) of a 2<sup>*n*</sup> time algorithm *doubles* the number of steps! So, for example, if the input size is 20, *any* polynomial time algorithm will be fast enough, but an exponential time algorithm might take many *years* to finish.

:::{comment}
slow down animation, add labels, make exponential graph red, and fix weird hiccups on graphs; image also needs alt-text like what is in commented out text here. --MF, 4/2/19
:::

```{image} ../../../../img/5-algorithms/algorithm-time-graphs.gif
:alt: "animated graph of time versus input size that draws five curves one at a time: a straight line rising from the origin (linear time), a curve that rises quickly and then flattens (logarithmic time), a horizontal line (constant time), a curve that bends upward and crosses above the straight line (quadratic time), and a curve that shoots almost straight up (exponential time)"
:class: indent noshadow
```

{anchor}`exam-1`

:::{ap-exam}
:size: full

- {ap-standard}`AAP-4.A.7`

  The term "**reasonable time**" describes any algorithm that runs in polynomial time. Exponential time algorithms are *not* considered reasonable.
:::

::::{todo}
:::{endnote}
On the Internet, many people use the word exponential to mean "happening very fast", such as clickbait-headline-example-blah or example-bleh. -some nicer version of, now you know better-
:::
::::

{ap-standard}`AAP-2.M.2 text before bullets`

One reason it's worth learning these categories is to avoid reinventing the wheel. For example, you've learned that if a list is sorted you can search it in sublinear time using binary search. So when you're writing a program that needs to search through a list repeatedly, it's worthwhile to sort the list before searching. Knowing about algorithms that already exist can help you construct new algorithms.

All of the algorithms you've explored so far in this lab (`linear search`; `binary search`; `25,000 integers`; and `sort`) are reasonable time algorithms. The following optional activity is an example of an exponential time algorithm.

::::{if-time}
A problem that may be familiar that requires an exponential time algorithm is computing any given element of Pascal's Triangle. In Pascal's Triangle, each number is found by adding the two numbers above it. For example, 4 + 6 = 10 and 15 + 6 = 21 as shown below. The first and last number of each row, which don't have two numbers above them are 1.

```{image} ../../../../img/5-algorithms/pascals-triangle-numbers.jpg
:alt: "1 1 1 1 2 1 1 3 3 1 1 4 6 4 1 1 5 10 10 5 1 1 6 15 20 15 6 1 1 7 21 35 35 21 7 1 1 8 28 56 70 56 28 8 1"
:class: indent noshadow
```

```{image} ../../../../img/5-algorithms/pascals-triangle-6-3-reporting.png
:alt: "pascals triangle, row: (6) position (3) reporting 10"
:class: indent
```

9. Locate the ![pascals triangle, row: () position: ()](../../../../img/8-recursive-reporters/pascals-triangle.png) block included in your project, and time it for various inputs.

   :::{endnote}
   If these take too long to run, you can stop your program; just fill in the table as far as the speed of your computer will allow.
   :::

   :::{div}
   :class: bjc-table bordered center

   | Inputs | Pascal's Triangle Time |
   | --- | --- |
   | 5, 2 |   |
   | 10, 5 |   |
   | 15, 7 |   |
   | 20, 10 |   |
   | 25, 12 |   |
   :::

   :::{endnote}
   The {var}`row` value is the input to `pascals triangle` that matters. (The {var}`position` input is only given so you get a time for one of the positions near the middle of the row, which take longer to compute.)
   :::

   These {var}`row` inputs are very small compared to the input size for the `linear search`, `binary search`, and `sort` algorithms, and yet the time required for `pascals triangle` is much higher. Your computer probably can't do much past {var}`25`.

   :::{endnote}
   This algorithm works by adding the two numbers above using the algorithm inside itself recursively, but there are better algorithms that compute the value a number in Pascal's Triangle in linear time.
   :::
::::

:::::{for-you-to-do}
10. {ap-standard}`AAP-4.A part a`

    Write a paragraph explaining the difference between algorithms that run in a reasonable time and those that do not.

11. This question is similar to those you will see on the AP CSP exam.

    {anchor}`self-check-1`

    ::::{self-check}
    The table below shows the computer time it takes to complete various tasks on the data of different sized towns.

    :::{div}
    :class: bjc-table bordered center standard

    <table>
    <tr><th scope="col">Task</th><th scope="col">Small Town<br>(population 1,000)</th><th scope="col">Mid-sized Town<br>(population 10,000)</th><th scope="col">Large Town<br>(population 100,000)</th></tr>
    <tr><th scope="row">Entering Data</th><td>2 hours</td><td>20 hours</td><td>200 hours</td></tr>
    <tr><th scope="row">Backing up Data</th><td>0.5 hours</td><td>5 hours</td><td>50 hours</td></tr>
    <tr><th scope="row">Searching through Data</th><td>5 hours</td><td>15 hours</td><td>25 hours</td></tr>
    <tr><th scope="row">Sorting Data</th><td>0.01 hour</td><td>1 hour</td><td>100 hours</td></tr>
    </table>
    :::

    Based on the information in the table, which of the following tasks is likely to take the ***longest*** amount of time when scaled up for a city of population 1,000,000.

    :::{choice} Entering data
    As the population size is multiplied by 10, the time needed for entering data is also multiplied by 10, so for a population of 1,000,000, it should take about 10×200=2000 hours.
    :::

    :::{choice} Backing up data
    As the population size is multiplied by 10, time needed for backing up data is multiplied by 10, so for a population of 1,000,000, it should take about 10×50=500 hours.
    :::

    :::{choice} Searching through data
    Searching through the data seems to go up by about 10 hours each time the population is multiplied by 10, so for a population of 1,000,000, it should take about 35 hours.
    :::

    :::{choice} Sorting data
    :correct:

    Correct! As the population size is multiplied by 10, the time needed for the sorting of data is multiplied by 100. So, for a population of 1,000,000, it should take about 100×100=10,000 hours.
    :::
    ::::
:::::
