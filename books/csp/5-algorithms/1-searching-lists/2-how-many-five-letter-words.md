# How Many Five-Letter Words Are There?

:::{todo}
## TG and solutions need to be checked. --MF, 12/19/18
:::

:::{learn}
**On this page**, you will see how long it takes to run a *linear search* algorithm.
:::

On [Unit 2 Lab 3 Page 6: Solving a Word Puzzle](../../2-complexity/3-predicates/6-solving-word-puzzle.md), you built a <img src="../../../../img/5-algorithms/does-word-have-number-letters.png" alt="does () have () letters?" class="nopadtb"> block and used it with `keep` to find words of a specific length in a word list. **How long does a process like that take?**

::::{for-you-to-do}
1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/5-algorithms/U5L1-Spell-Checker.xml)

   :::{endnote}
   This project provides the variables {var}`1,000 words`, {var}`10,000 words`, and {var}`100,000 words` (each containing a list of words) and a copy of the `does () have () letters?` predicate.
   :::

2. How many five-letter words are in the {var}`10,000 words` list?

3. Use the ![computation time of 'grey ring input slot'](../../../../img/5-algorithms/computation-time-of.png) block provided in this project to determine how long it takes for the computer to answer that question.
::::

The `computation time` block takes any reporter (with its inputs filled in), computes the result but ignores it, and instead reports *how long it took* to do the computation (in milliseconds).

```{image} ../../../../img/5-algorithms/computation-time-reporting.png
:alt: "computation time of (numbers from (1) to (1000)) reporting 27"
:class: indent
```

In this example, it took 27 milliseconds to compute the list of integers from 1 to 1000. (The report you see will depend on how fast your computer is and what other programs are running on it.)

You can look inside `computation time` to see how it works: Right-click (or control-click on a mac) the block and select "edit..." from the menu that appears.

:::{for-you-to-do}
4. Click on the `computation time` expression you just used to answer the previous question three more times and note the range of answers. They're not exactly the same because of other things that your computer is doing at the same time, so you should always take whatever result it gives you as *approximate*.
5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) How long do you think it would take to count five-letter words if the list had 100,000 words?
6. Use `computation time` to check using the {var}`100,000 words` list.
:::

Searching for all the five-letter words in a specific word list is an *instance* of a more general problem: searching for all the words of any particular length.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Problem** vs. **Instance of a Problem**

{ap-standard}`AAP-4.A.1`

- A **problem** is a general description of a task that may (or may not) be solved algorithmically.
- An **instance of a problem** is one case of a problem, with specific inputs.
:::

::::{for-you-to-do}
7. Suppose instead, we count the *seven*-letter words. Will this take... <img src="../../../../img/icons/write-out-thoughts.png" alt="Write Out Your Thoughts" class="imageRight">

   1. More time because seven letters is more than five letters?
   2. Less time because there are fewer seven-letter words than five-letter words?
   3. The same time because it's not the word length that matters; it's the size of the dictionary?

   :::{todo}
   I was thrown off by the format of this exercise and rephrased it as a question. --MF, 5/31/20

   Should this maybe be a quizlet? Not sure... --MF, 7/13/20
   :::

8. Experiment to find out for sure.
::::

The only way to answer a "How many words..." problem is to check every single word in the dictionary. So if you have **ten times as many** words in the dictionary, it takes **ten times as long** to check them all.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Linear Search** vs. **Sequential Search**

- An algorithm takes **linear time** if multiplying the input size by ten multiplies the time required by ten.

  ```{image} ../../../../img/5-algorithms/size-vs-time.png
  :alt: "graph of size vs. time showing a straight line through the origin and up to the right with the points for x=10,000 and x=100,000 marked"
  :class: indent noshadow
  :height: 300px
  ```

- {ap-standard}`AAP-2.O.5`

  A **linear search** (or **sequential search**) algorithm checks each element of a list in order, a process which takes *linear time*.
:::
