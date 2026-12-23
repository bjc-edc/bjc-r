# Comparing Algorithms

:::{todo}
## BH and MF: scrap whole page
:::

:::{todo}
- **EK 4.1.1H** Different algorithms can be developed to solve the same problem.
- **EK 4.1.1I** Developing a new algorithm to solve a problem can yield insight into the problem.
- **EK 4.2.4A** Determining an algorithm's efficiency is done by reasoning formally or mathematically about the algorithm.
- **EK 4.2.4D** Different correct algorithms for the same problem can have different efficiencies.
- **EK 5.5.1G** Intuitive and formal reasoning about program components using Boolean concepts helps in developing correct programs.
:::

:::{todo}
We should change the CSS so that sidenotes never extend behind the element they are about; add space to the element if necessary. For example, that "Read this out loud" box shouldn't overlap the orange. --MF, 12/27/17

Brian also wants to change the katex in 5 and make the narrower box light blue here. --MF, 12/27/17

**Fundamental concern:** this context is too much overhead for teaching the idea of efficiency; the context should be more accessible so efficiency is the only idea they are grappling with. --MF, 9/26/18
:::

:::{todo}
PG: I've never loved any part of this lab, but we need the content in some form. This page takes the special case of triangular numbers and shows how the closed form is clearly more efficient than anything else: the positive message is that a bit of forethought (mathematics) can be efficient. The problem is that it is such a special case and that combine gets dismissed so quickly. I've also never been thrilled with the timer.

BH: This whole unit needs rethinking. Limiting the discussion to what the AP requires makes it boring. Bring back activities about all the categories from constant to exponential time, including n log n, etc.\
The numbers from A to B block is now in the tools library.

MF: needs formatting edits, but more importantly, the page is too long and the context is too much overhead to teach efficiency
:::

:::{learn}
**In this lab,** you will learn that some ways to solve a problem are faster than others.

**On this page,** you will compare two algorithms for adding the numbers from 1 to an input number (as shown below).

```{image} ../../../../../img/5-algorithms/sum-from-1-to-5-reporting.png
:alt: "sum from 1 to (5) reporting 15"
:class: indent
```
:::

::::{dialogue}
:::{div}
:class: stagedir

Morgan and Jasmine are creating algorithms that take a positive integer as input and report the sum of all integers from 1 to the input number, like this:

```{image} ../../../../../img/5-algorithms/sum-from-1-to-13-reporting.png
:alt: "sum from 1 to (13) reporting 91"
:class: indent
```

Their two different approaches always give the same outputs for the same inputs. Morgan and Jasmine are discussing their different approaches.
:::

<strong>Morgan:</strong> I made two new blocks. First, I created a reporter to list of all the integers between and including two integers, and then I used `combine` to add up the list.

:::{comment}
This block is now built-in to Snap (as a tool). Images and instructions should be changed. --MF, 3/11/19
:::

:::{div}
:class: stagedir

Morgan shows his work:

![list from (1) to (7) reporting the list{1,2,3,4,5,6,7](../../../../../img/5-algorithms/list-from-1-to-7-reporting.png)

![sum of (inputList){report(combine with(()+()) items of (inputList))}](../../../../../img/5-algorithms/sum-of-definition.png)
:::

<strong>Jasmine:</strong> Great! I think we can do it another way too.

<strong>Morgan:</strong> Cool. How?

<strong>Jasmine:</strong> I was thinking about adding, and I noticed that 1 + 13 = 14 and 2 + 12 = 14 and 3 + 11 = 14...

:::{todo}
Brian and Mary agree to stop using the math example and are thinking about using a search function. --MF, 3/11/19
:::

<strong>Morgan:</strong> So, you added up fourteens?

<strong>Jasmine:</strong> Yeah. I wrote down the list from 1 to 13 and then I wrote the same numbers in reverse order—right under my first list, like this:

:::{div}
:class: stagedir

Jasmine writes on the board:
:::

:::{div}
:class: bjc-table additiontable center

<table>
<tr><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td><td>13</td></tr>
<tr><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td></tr>
</table>
:::

<strong>Jasmine:</strong> Then I added down and got thirteen fourteens:

:::{div}
:class: bjc-table additiontable center

<table>
<tr><td></td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td><td>13</td></tr>
<tr><td>+</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td></tr>
<tr><td></td><td>14</td><td>14</td><td>14</td><td>14</td><td>14</td><td>14</td><td>14</td><td>14</td><td>14</td><td>14</td><td>14</td><td>14</td><td>14</td></tr>
</table>
:::

<strong>Jasmine:</strong> And 13 times 14 is 182...

<strong>Morgan:</strong> But the answer is 91.

<strong>Jasmine:</strong> Right. I added each number in twice, so the answer is half of 182, which is 91.

:::{div}
:class: stagedir

Jasmine writes $\frac{13 \times 14}{2}$$=91$.
:::

<strong>Morgan:</strong> Oh, and if you wanted to add the numbers from 1 to 50, you'd multiply 50 and 51 and divide by 2 to get *(Morgan calculates)* 1275.

:::{div}
:class: stagedir

Morgan writes $\frac{50 \times 51}{2}$$=1275$.
:::

<strong>Jasmine:</strong> *(smiling)* So in general to add the numbers between 1 and some number, *n*, you multiply the input number by one more than the input number and then you divide the result by 2...

:::{div}
:class: stagedir

Jasmine writes $\frac{n \times (n + 1)}{2}$.\
Then Jasmine builds the block, and Morgan helps debug.
:::
::::

::::{for-you-to-do}
1. Discuss these two algorithms and make a hypothesis: Which algorithm do you think will be more efficient? Why?

2. :::{sidenote}
   :size: big

   For Morgan’s method, use the block `numbers from () to ()` in the Variables palette. You'll need to ![Import Tools](../../../../../img/icons/import-tools.png) to see it.
   :::

   Implement a `sum from 1 to` algorithm. You can use Morgan’s method (using `combine` to code `sum`), you can use Jasmine’s formula, or you can build it your own way.

   :::{div}
   :class: saveAs

   <span class="text">"U5L3-ReporterTimer"</span>![Save your work as U5L3-ReporterTimer](../../../../../img/icons/save-this-as.png)
   :::

3. Work with another team to compare Morgan's and Jasmine's algorithms across a variety of inputs. Determine which is more efficient (that is, which runs faster).

4. In exercise 3, you used timing experiments to find out which algorithm runs faster. You can also use *formal reasoning* to prove that one algorithm is faster than the other:

   1. When adding the numbers from 1 to 100, how many arithmetic operations (+, –, ×, ÷) will Jasmine's algorithm carry out?
   2. How many arithmetic operations will Morgan's method use?
   3. What if you are adding the numbers from 1 to 1000?
   4. Do these counts of arithmetic operations make sense when compared to the experimental results in exercise 3?
::::

:::{if-time}
5. If you built a [graphing app](../../../3-lists/old/4-graphing/2-building-a-grapher.md), try plotting $y=$ `sum from 1 to(` $x$`)`.
:::
