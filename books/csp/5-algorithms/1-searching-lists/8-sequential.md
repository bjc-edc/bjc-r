# Parallelism

:::{learn}
**On this page,** you will learn how running multiple scripts in parallel can reduce the total time it takes to run an algorithm.
:::

In Snap!, you are accustomed to seeing a bunch of scripts that all run independently, which may or may not be associated with different sprites. This is kind of like *parallel computing*. So, if we had a different computer for each sprite, that would be true parallelism. As it is, there is only one computer, and it divides its attention among the processes by running a little bit of one and then running a little bit of the next one. Specifically, it switches at the bottom of loops (`forever`, `repeat`, etc.).

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Sequential Computing** vs. **Parallel Computing**

{ap-standard}`CSN-2.A.1, CSN-2.A.2`

This section covers two computational models:

- In **sequential computing**, operations are performed in order one at a time.
- In **parallel computing**, the program is broken into smaller steps, some of which are performed at the same time. Modern computers have multiple processors (2, 4, or 8) in a single computer, so you can do small-scale parallel processing on the machine on your desk.
:::

{ap-standard}`CSN-2.A.4`

You can compare the efficiency of two different algorithmic solutions to a problem by comparing the time it takes them to perform the same task.

:::::{for-you-to-do}
1. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "CSN-2.A part b, CSN-2.A.5"

   How long will this *sequential* program take to run?

   ```{image} ../../../../img/5-algorithms/quizlet-sequential.png
   :alt: "wait (6), wait (4), wait (8)"
   :class: indent
   ```

   :::{choice} 18
   :correct:

   Correct!
   :::

   :::{choice} 8
   A sequential solution takes as long as the sum of the run times of all of its steps.
   :::

   :::{choice} 4
   A sequential solution takes as long as the sum of the run times of all of its steps.
   :::

   :::{choice} 6
   A sequential solution takes as long as the sum of the run times of all of its steps.
   :::
   ::::
:::::

{ap-standard}`CSN-2.A.5`

The run time of a sequential algorithm is the sum of the run times of all its steps.

:::::{for-you-to-do}
2. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "CSN-2.A part b, CSN-2.A.6"

   How long will this *parallel* program take to run?

   ```{image} ../../../../img/5-algorithms/quizlet-parallel-1.png
   :alt: "broadcast (go) and wait, wait (6) secs"
   :class: indent
   ```

   ```{image} ../../../../img/5-algorithms/quizlet-parallel-2.png
   :alt: "when I receive (go): wait (4) secs"
   :class: indent
   ```

   ```{image} ../../../../img/5-algorithms/quizlet-parallel-3.png
   :alt: "when I receive (go): wait (8) secs"
   :class: indent
   ```

   :::{choice} 18
   The two `when I receive` tasks happen in parallel, not one after the other.
   :::

   :::{choice} 8
   The longest parallel time does matter, but it's not the only thing that contributes to the total time.
   :::

   :::{choice} 6
   `Broadcast and wait` waits until all the tasks that it started have finished.
   :::

   :::{choice} 14
   :correct:

   Correct!
   :::
   ::::
:::::

{ap-standard}`CSN-2.B.1, CSN-2.B.2, CSN-2.B.3, CSN-2.B.4`

{anchor}`vocab-2`

:::{vocab}
:size: big

\: **Distributed Computing**

{ap-standard}`CSN-2.A.3`

**Distributed computing** is a form of parallel computing that uses multiple computers (perhaps even spread out around the world).
:::

Writing a program that does nothing but wait is, of course, unrealistic, but what *is* realistic is that in most problems, there isn't a solution that's purely parallel. Some part of the computation has to be done sequentially. In the previous question, the sequential part is modeled by `wait 6 secs`. Parallelization with this silly example feels trivial, but imagine you work for Google. Millions of search queries and web page edits have happened today, and it's your job to have to process them. If they didn't have huge server farms with thousands of computers in each building, they couldn't keep up at all. Distributed computing lets you *scale* to very large problems.

{ap-standard}`CSN-2.A.6`

```{image} ../../../../img/5-algorithms/sequential-parallel-parts.png
:alt: "diagram of algorithm for finding the average word length in list of 100,000 words: the first two steps (Divide up the wordlist, Send tasks to each other computer) are labeled 'sequential'; then arrows indicate branching off into multiple tasks (Count all the 'A' words, Count all the 'B' words, ..., Count all the 'Z' words) that are labeled 'parallel'; finally, arrows indicate rejoining these results back into a single thread of three steps (Add the 26 partial results, Divide that sum by the total number of words, Report that average) labeled 'sequential'"
:class: noshadow imageRight
```

As a more specific example, suppose you want to know the average word length in list of 100,000 words. You can divide the task among several computers (one for each starting letter). Each computer adds the lengths of all the words assigned to it (all the "A" words, all the "B" words, etc). Then one computer has to add the 26 partial results and divide by the total number of words to find the average. To calculate the run time of this parallel solution, you would add the run time of the longest parallel portion (the run time for the letter with the most words) to the run time of the sequential portion (adding the 26 partial results and dividing the sum by the total number of words).

:::::{for-you-to-do}
Because every computation includes a sequential portion, there is a limit to how much you can speed up a task by adding *processors*.

{anchor}`vocab-3`

::::{vocab}
\: **Processor**

A **processor** is a piece of circuitry inside a computer that processes the instructions from computer programs.

:::{div}
:class: center

![CPU](../../../../img/6-computers/Hardware_img/CPU_small.jpg)
:::

<span class="small">Image credit: Wikipedia user Solipsist</span>
::::

3. {ap-standard}`CSN-2.A parts a and b, CSN-2.A.4, CSN-2.B.5`

   Suppose a task includes one minute of sequential steps and a parallelizable portion that would take an hour if done sequentially. Fill in this table:

   :::{div}
   :class: bjc-table bordered standard nowrap center

   <table>
   <tr><th scope="col">Number of Processors</th><th scope="col">Total Time Required</th><th scope="col">Solution Type</th></tr>
   <tr><td>1</td><td>61 minutes (1 hr + 1 min)</td><td>sequential solution</td></tr>
   <tr><td>2</td><td>31 minutes (30 min + 1 min)</td><td rowspan="10">parallel solutions</td></tr>
   <tr><td>3</td><td></td></tr>
   <tr><td>4</td><td></td></tr>
   <tr><td>10</td><td></td></tr>
   <tr><td>20</td><td></td></tr>
   <tr><td>30</td><td></td></tr>
   <tr><td>60</td><td></td></tr>
   <tr><td>120</td><td></td></tr>
   <tr><td>240</td><td></td></tr>
   <tr><td>480</td><td></td></tr>
   </table>
   :::

4. {ap-standard}`CSN-2.B.5`

   Consider the law of diminishing returns:

   1. If you have one processor and you add one more, how much time do you save?
   2. If you have 240 processors and you add 240 more, how much time do you save?
   3. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) How many processors do you think are worth having for this problem?

   ::::{endnote}
   :::{dropdown} What is the law of diminishing returns?
   The law of diminishing returns is an idea from economics that basically says that after a certain point, more is not better. For example, if you got five birthday presents, you might be happier than if you got only one, but getting more presents isn't necessarily better. Imagine you received a hundred presents. You'd get bored opening them and probably feel overwhelmed. And getting a thousand or a million presents wouldn't make your birthday any happier. The same rule applies to birthday cake!
   :::
   ::::
:::::

{anchor}`vocab-4`

:::{vocab}
:size: full

\: **Speedup**

{ap-standard}`CSN-2.A.7`

Programmers refer to the **speedup** of parallel solution to describe how many times as fast the parallel solution is compared to the sequential solution:\
$\text{speedup} = \frac{\text{sequential time}}{\text{parallel time}}$
:::

Computer hardware is very reliable; it's rare for the hardware to break down while you're running a program. But in distributed computing with tens of thousands of computers working on the same problem, it's *likely* that one of them will fail. (If the probability of one computer failing during a program run is 0.0001, and you use 10,000 computers, then the probability of one of them failing is about 0.368—about a third of the time!) So software has to compensate by checking that the machines are running and reassigning the tasks of a failed computer to a working one.

Also, when you are doing things in parallel, the parallel processes can interfere with each other.

:::::{endnote}
::::{dropdown} An example of interfering processes with banking...
If one person withdraws money from an ATM at the same time as someone at a different ATM withdraws money from the same account, you could run into a situation like this:

:::{div}
:class: bjc-table bordered standard nowrap center

<table>
<tr><td rowspan="9"><img src="../../../../img/5-algorithms/time-arrow.png" alt="downward pointing arrow labeled &#x27;time&#x27;" class="noshadow"></td><th scope="col">ATM 1</th><th scope="col">ATM 2</th></tr>
<tr><td>looks up the balance ($100)</td><td></td></tr>
<tr><td></td><td>looks up the balance ($100)</td></tr>
<tr><td></td><td>checks if the amount requested ($40) is available</td></tr>
<tr><td></td><td>adjusts the balance ($60)</td></tr>
<tr><td></td><td>dispenses the money</td></tr>
<tr><td>check if the amount requested ($20) is available</td><td></td></tr>
<tr><td>adjusts the balance ($80)</td><td></td></tr>
<tr><td>dispenses the money</td><td></td></tr>
</table>
:::

Because ATM 2 changed the account balance after ATM 1 looked up the balance, ATM 1 didn't know that the balance had been changed. The bank account ended up a balance of \$80 even though it started at \$100 and a total of \$60 was withdrawn.
::::
:::::

For these reasons and others, a parallel program is harder to write and debug than a sequential program.

:::{for-you-to-do}
5. {ap-standard}`CSN-2.B`

   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Identify some benefits and potential challenges of parallel and distributed computing. ![Write Out Your Thoughts](../../../../img/icons/write-out-thoughts.png)
:::

:::::{if-time}
6. {anchor}`self-check-3`

   ::::{self-check}
   What is the *speedup* for this parallel solution when compared to the sequential solution?

   - Sequential solution: ![wait (6), wait (4), wait (8)](../../../../img/5-algorithms/quizlet-sequential.png)
   - Parallel solution: ![broadcast (go) and wait, wait (6) secs](../../../../img/5-algorithms/quizlet-parallel-1.png) ![when I receive (go): wait (4) secs](../../../../img/5-algorithms/quizlet-parallel-2.png) ![when I receive (go): wait (8) secs](../../../../img/5-algorithms/quizlet-parallel-3.png)

   :::{choice} $\frac{18}{14}$
   :correct:

   Correct!
   :::

   :::{choice} $\frac{14}{18}$
   Speedup is calculated by dividing the sequential time by the parallel time.
   :::

   :::{choice} $\frac{18}{6}$
   `Broadcast and wait` waits until all the tasks that it started have finished.
   :::

   :::{choice} $\frac{18}{8}$
   The longest parallel time does matter, but it's not the only thing that contributes to the total parallel time.
   :::
   ::::
:::::
