# Unit 5: Algorithms and Simulations

## Lab 1: Search Algorithms and Efficiency

{anchor}`vocab-1`

:::{vocab}
[**Lab 1, Page 2**](1-searching-lists/2-how-many-five-letter-words.md#vocab-1): **Problem** vs. **Instance of a Problem**

{ap-standard}`AAP-4.A.1`

- A **problem** is a general description of a task that may (or may not) be solved algorithmically.
- An **instance of a problem** is one case of a problem, with specific inputs.
:::

{anchor}`vocab-2`

:::{vocab}
[**Lab 1, Page 2**](1-searching-lists/2-how-many-five-letter-words.md#vocab-2): **Linear Search** vs. **Sequential Search**

- An algorithm takes **linear time** if multiplying the input size by ten multiplies the time required by ten.

  ```{image} ../../../img/5-algorithms/size-vs-time.png
  :alt: "graph of size vs. time showing a straight line through the origin and up to the right with the points for x=10,000 and x=100,000 marked"
  :class: indent noshadow
  :height: 300px
  ```

- {ap-standard}`AAP-2.O.5`

  A **linear search** (or **sequential search**) algorithm checks each element of a list in order, a process which takes *linear time*.
:::

{anchor}`vocab-3`

::::{vocab}
[**Lab 1, Page 3**](1-searching-lists/3-spell-checker.md#vocab-1): **Binary Search**

{ap-standard}`AAP-2.P.1, AAP-2.P.2`

A **binary search** algorithm starts in the middle of a *sorted* list and repeatedly eliminates half the list until either the desired value is found or all elements have been eliminated.

{ap-standard}`AAP-2.O.1`

:::{sidenote}
:size: big

You learned about traversing a list on [Unit 2 Lab 2 Page 3: Checking Each Quiz Answer](../2-complexity/2-data-structures-art/3-traversing-list.md).
:::

Linear search does a *complete* traversal of the list. Binary search saves time by doing a *partial* traversal of the list.
::::

{anchor}`vocab-4`

:::{vocab}
[**Lab 1, Page 4**](1-searching-lists/4-efficiency.md#vocab-1): **Efficiency**

{ap-standard}`AAP-4.A.3`

The relationship between the input size and the number of steps required to solve a problem is the **efficiency** of the algorithm used to solve the problem.
:::

{anchor}`vocab-5`

:::{vocab}
[**Lab 1, Page 5**](1-searching-lists/5-categorizing-algorithms.md#vocab-1): **Linear Time**, **Sublinear Time**, **Constant Time**, and **Quadratic Time**

- An algorithm takes **linear time** the number of steps is proportional to the input size; doubling the input size doubles the time required.
- An algorithm takes **sublinear time** if the number of steps grows more slowly than the size.
- An algorithm takes **constant time** if it takes the same number of steps regardless of input size.
- An algorithm takes **quadratic time** if the number of steps is proportional to the *square* of the input size.
:::

{anchor}`vocab-6`

:::{vocab}
[**Lab 1, Page 5**](1-searching-lists/5-categorizing-algorithms.md#vocab-2): **Polynomial Time** and **Exponential Time**

- An algorithm takes **polynomial time** if the number of steps is less than or equal to a power of the size of the input, such as constant (*n*{sup}`0`), sublinear, linear (*n*{sup}`1`), quadratic (*n*{sup}`2`), or cubic (*n*{sup}`3`).
- An algorithm takes **exponential time** if the number of steps is proportional to an exponential function of the size of the input, such as 2<sup>*n*</sup>, 10<sup>*n*</sup>, etc., which is much slower than any polynomial.
:::

{anchor}`vocab-7`

:::{vocab}
[**Lab 1, Page 6**](1-searching-lists/6-heuristics.md#vocab-1): **Decision Problem** vs. **Optimization Problem**

{ap-standard}`AAP-4.A.2`

- A **decision problem** is a problem with a true/false answer (for example, "is 5,825,496,221 a prime number?").
- An **optimization problem** is one with the goal of finding the *best* solution among many (for example, "what's the best school schedule to place every student into as many of their requested classes as possible?").
:::

{anchor}`vocab-8`

:::{vocab}
[**Lab 1, Page 6**](1-searching-lists/6-heuristics.md#vocab-2): **Decidable Problem** vs. **Undecidable Problem**

{ap-standard}`AAP-4.B.1, AAP-4.B.2, AAP-4.B.3`

A **decidable** problem a decision problem for which it's possible to write an algorithm that will give a correct output for all inputs.

An **undecidable** problem is the opposite. It's *not* possible to write an algorithm that will give a correct output for all inputs—even though it might be possible for some of them.
:::

{anchor}`vocab-9`

:::{vocab}
[**Lab 1, Page 8**](1-searching-lists/8-sequential.md#vocab-1): **Sequential Computing** vs. **Parallel Computing**

{ap-standard}`CSN-2.A.1, CSN-2.A.2`

This section covers two computational models:

- In **sequential computing**, operations are performed in order one at a time.
- In **parallel computing**, the program is broken into smaller steps, some of which are performed at the same time. Modern computers have multiple processors (2, 4, or 8) in a single computer, so you can do small-scale parallel processing on the machine on your desk.
:::

{anchor}`vocab-10`

:::{vocab}
[**Lab 1, Page 8**](1-searching-lists/8-sequential.md#vocab-2): **Distributed Computing**

{ap-standard}`CSN-2.A.3`

**Distributed computing** is a form of parallel computing that uses multiple computers (perhaps even spread out around the world).
:::

{anchor}`vocab-11`

::::{vocab}
[**Lab 1, Page 8**](1-searching-lists/8-sequential.md#vocab-3): **Processor**

A **processor** is a piece of circuitry inside a computer that processes the instructions from computer programs.

:::{div}
:class: center

![CPU](../../../img/6-computers/Hardware_img/CPU_small.jpg)
:::

<span class="small">Image credit: Wikipedia user Solipsist</span>
::::

{anchor}`vocab-12`

:::{vocab}
[**Lab 1, Page 8**](1-searching-lists/8-sequential.md#vocab-4): **Speedup**

{ap-standard}`CSN-2.A.7`

Programmers refer to the **speedup** of parallel solution to describe how many times as fast the parallel solution is compared to the sequential solution:\
$\text{speedup} = \frac{\text{sequential time}}{\text{parallel time}}$
:::

## Lab 2: Simulations

{anchor}`vocab-13`

:::{vocab}
[**Lab 2, Page 1**](2-simulation/1-intro-to-simulations.md#vocab-1): **Simulations**

{ap-standard}`AAP-3.F.1, AAP-3.F.2`

**Simulations** are computer representations of real things or situations that vary over time. A simulation is an abstraction designed for a particular purpose.
:::

## Lab 3: Turning Data into Information

{anchor}`vocab-14`

:::{vocab}
[**Lab 3, Page 1**](3-turning-data-information/1-health-data.md#vocab-1): **Data** vs. **Information**

{ap-standard}`DAT-2.A.1`

- **Data** are the values that computers receive from various sources, including human activity, sensors, etc.
- **Information** is the humanly-useful patterns extracted from data.

{ap-standard}`DAT-2.A.2`

Data provide opportunities for identifying trends, making connections, and addressing problems. Information is the result of analyzing that data.
:::

{anchor}`vocab-15`

:::::{vocab}
[**Lab 3, Page 1**](3-turning-data-information/1-health-data.md#vocab-2): **Correlation**

A **correlation** is a particular kind of information, namely a dependence between two variables. For example in the first picture here, as one variable goes up the other goes down. It's also a correlation when as one variable goes up or down the other changes in the same manner.

::::{div}
:class: center

:::{div}
:class: center

![a graph with a bunch of data points, in which they generally follow a straight line from top left to bottom right](../../../img/5-algorithms/correlation-negative.png)

![a graph with a bunch of data points, in which they generally follow a straight line from bottom left to top right](../../../img/5-algorithms/correlation-positive.png)

![a graph with a bunch of data points scattered all over the place, not following a line](../../../img/5-algorithms/correlation-none.png)

negative correlation

positive correlation

no correlation
:::
::::
:::::

{anchor}`vocab-16`

:::{vocab}
[**Lab 3, Page 1**](3-turning-data-information/1-health-data.md#vocab-3): **Insight**

{ap-standard}`DAT-2.E.4`

**Insight** is a meaningful conclusion drawn from analyzing information.
:::

{anchor}`vocab-17`

:::{vocab}
[**Lab 3, Page 3**](3-turning-data-information/3-importing-data.md#vocab-1): **Records**, **Fields**, and **Columns**

- A **record** is one row in a dataset (other than the first row, which contains the column headings). A single record might be the data for one student in your school, the data for one earthquake that happened, the data for one hospital in the U.S, or the data for one contact in your contact list. In other words, a record is a horizontal slice of the dataset.
- A **field** is one item of a record in a dataset. It might be one person's homeroom teacher, the magnitude of an earthquake in Los Angeles last week, the owner of one hospital in Chicago, or the phone number of one person in your contact list.
- A **column** is a list containing the data from one field for all records in a dataset. A column might be the homeroom teacher for *every* student in your school, the magnitude of *every* earthquake in the dataset, the owner of *every* hospital in the U.S., or the phone number of *every* person in your contact list. In other words, a column is a vertical slice of the dataset.

```{image} ../../../img/5-algorithms/cars-table-view-parts.gif
:alt: "three frame animation of the report of cars dataset displayed as a table with columns and rows; in the first frame, the fourth row of the table is highlighted and labeled 'record (row)'; in the second frame, the third column of the table is highlighted and labeled 'column'; in the third frame, the cell in the fourth row and third column is highlighted and labeled 'field'"
:class: indent
:height: 231px
```
:::

{anchor}`vocab-18`

:::{vocab}
[**Lab 3, Page 3**](3-turning-data-information/3-importing-data.md#vocab-2): **Cleaning Data**

{ap-standard}`DAT-2.C.4, DAT-2.E.2`

**Cleaning data** is the process of making the data uniform *without changing its meaning* (such as replacing abbreviations, spellings, and capitalizations with the intended word or converting miles to kilometers). Programmers can use programs to filter and clean digital data, thereby gaining insight and knowledge.
:::

{anchor}`vocab-19`

:::{vocab}
[**Lab 3, Page 5**](3-turning-data-information/5-visualizing-data.md#vocab-1): **Classifying Data**

{ap-standard}`DAT-2.E.3 classifying only`

**Classifying data** means distributing data into groups based on common characteristics.
:::

{anchor}`vocab-20`

:::{vocab}
[**Lab 3, Page 5**](3-turning-data-information/5-visualizing-data.md#vocab-2): **Mode**

The **mode** of a data set is the value that appears most often in it.
:::

{anchor}`vocab-21`

:::{vocab}
[**Lab 3, Page 6**](3-turning-data-information/6-metadata.md#vocab-1): **Metadata**

{ap-standard}`DAT-2.B.1`

**Metadata** are data about data. For example, the piece of data may be an image, while the metadata may include the date of creation or the file size of the image.
:::

## Lab 4: Unsolvable and Undecidable Problems

{anchor}`vocab-22`

:::{vocab}
[**Lab 4, Page 1**](4-unsolvable-undecidable/1-logical-inconsistency.md#vocab-1): **Proof by Contradiction**

A **proof by contradiction** is a two-step proof that a statement is false, which is done by

1. assuming the statement is true
2. based on that assumption, proving something known to be false (that is, showing the assumption creates a contradiction)
:::

{anchor}`vocab-23`

:::{vocab}
[**Lab 4, Page 1**](4-unsolvable-undecidable/1-logical-inconsistency.md#vocab-2): **Undecidable Statement** vs **Self-Contradictory Statement**

An **undecidable** statement might be true or might be false; we don't know which.

A **self-contradictory** statement can be neither true nor false.
:::

{anchor}`vocab-24`

:::{vocab}
[**Lab 4, Page 2**](4-unsolvable-undecidable/2-halting-problem.md#vocab-1): **Infinite Loop**, **Unsolvable Problem**, and **Undecidable Problem**

An **infinite loop** is a sequence of computer instructions that repeats forever.

An **unsolvable problem** is one for which no algorithm can ever be written to find the solution.

An **undecidable problem** is one for which no algorithm can ever be written that will always give a correct *true/false decision* for every input value. Undecidable problems are a subcategory of unsolvable problems that include only problems that should have a yes/no answer (such as: does my code have a bug?).
:::

## Lab 7: Other Programming Languages (Optional)

{anchor}`vocab-25`

::::{vocab}
[**Lab 7, Page 1**](7-other-programming-languages/1-sequential-languages.md#vocab-1)

:::{sidenote}
You learned about reporters and commands on [Unit 1 Lab 2 Page 4: Making Your Own Block](../1-introduction/2-gossip-and-greet/4-making-a-new-block.md) and about predicates on [Unit 2 Lab 1 Page 2: Checking the Player's Guess](../2-complexity/1-variables-games/2-checking-player-guess.md).
:::

**Multi-paradigm** languages take ideas from several different approaches to programming style. Here are a few approaches you have seen in Snap!:

- **Sequential** programming, where operations are performed in order one at a time
- **Functional** programming, where computation is achieved by composing functions (*reporter* and *predicate* blocks) inside each other rather than sequencing (i.e., ordering) *command* blocks
- **Object-Oriented** programming, code is organized around objects (such as sprites), which may contain their own data or code, rather than around functions or sequenced instructions

:::{todo}
It would be nice to add some images showing short examples of each programming type. --MF 12/17/24
:::
::::

{anchor}`vocab-26`

::::{vocab}
[**Lab 7, Page 1**](7-other-programming-languages/1-sequential-languages.md#vocab-2)

The **syntax** of a language is the notation it uses (punctuation, words reserved for specific purposes, etc.). Human languages have syntax, too: nouns vs. verbs, commas vs. semicolons, and so on.

:::{todo}
The **semantics** of a language refers to the meaning or purpose of each piece of syntax.

I'm not sure why this was on the page. Semantics is not mentioned anywhere else and an irrelevant vocab term feels like an odd way to wrap up. --MF, 12/20/21
:::
::::
