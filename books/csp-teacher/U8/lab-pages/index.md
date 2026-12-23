# Teaching Guide for Unit 8: Recursive Functions

## Purpose

:::{todo}
MARY needs to restructure TG to new lab structure. --MF, 6/15/20
:::

**Programming Focus:** Recursive Functions

:::{comment}
[Old Recursive and Higher-Order Functions TG](https://bjc.edc.org/bjc-r/cur/teaching-guide/U8/old/u6-main.html?course=bjc4nyc_2015-2016_teacher.html&novideo&noassignment)

[U7 Student Labs](course:csp/recursive-reporters)
:::

Unit 8 is about recursive functions, combining the ideas of recursion, from Unit 7, and functional programming, introduced in Unit 3 with the higher order functions on lists. One highlight of the course is the implementation by students of three key list operations: `map`, `keep`, and `combine`.

After a brief introduction to the form of a recursive function (in which the recursive call is an input to a combining function, as opposed to a separate instruction as in recursive commands), we work through the example of sorting lists, showing selection sort and partition sort to introduce O(n log n) timing.

We dive right into *branched* recursive functions, in which each call gives rise to two or more recursive calls. Linear-recursive functions (those with only one recursive call) are easier to write, but we avoid starting with them for two reasons:

- Most linear-recursive functions could instead be implemented as loops, leading students to as "Why are we using this confusing technique instead of a simple loop?" Branched recursive functions do not lend themselves as easily to looping, so they're more compelling for students.
- With linear-recursive functions, it's easy for students to develop the "go back" model of recursion, as if it *were* a simple loop. That model is totally wrong for recursive functions (even linear-recursive ones), but once a student gets it into his or her head, it's hard to dislodge.

Other examples in the unit include Pascal's triangle (we see how the naïve implementation takes exponential time, but techniques such as memoization can be used to create an efficient program that still maintains the essentially recursive definition), conversion of numbers to and from binary, which is then generalized to arbitrary bases (up to 36, using all the letters as digits); and finding the subsets of a set (a simple example of a computation that’s unavoidably exponential in time, because the desired output is exponentially large).

Finally, students build simple examples of recursive procedures that apply a function to every item of a list (square all the numbers, take the first letter of all the words, and so on), then *generalize that pattern* to write the `map` function, and similarly for `keep` and `combine`. This last programming lab is one highlight of the course, because it combines several central ideas: abstraction, functional programming, and recursion.

:::{todo}
From [old version](https://bjc.edc.org/bjc-r/cur/teaching-guide/U7/old/u6-main.html?course=bjc4nyc_2015-2016_teacher.html&novideo&noassignment) just in case you want any of this. --MF

This unit extends the technique of recursion, introduced in Unit 5, to reporters, allowing us to write recursive *functions.*

In a sense, there is nothing new here: Students learned about reporters in Unit 1, and about recursion in Unit 5. But experience has shown that students have more trouble writing recursive functions than they do with recursive commands. The fact that the recursive calls come inside a combiner function, as explained in [Lab 1](https://bjc.edc.org/bjc-r/cur/programming/7-recursive-reporters/1-recursive-reporters/recursive-reporters-intro.html), makes it even more important to develop the "leap of faith" understanding of recursion than in an imperative (command script) program.
:::

## BJC Videos from UC Berkeley

There are a number of BJC videos from the edX version of the curriculum that are relevant to Unit 8. These are available on the [Teacher Resources](../../resources/tg-resources.md#community) page.

## Teacher Guides for Student Labs

- [Lab 1: Recursive Reporters](1-recursive-reporters.md)

  - 2–4 days (80–160 minutes)

- [Lab 2: Base Conversion](2-base-conversion.md)

  - 1–2 days (45–90 minutes)

- [Lab 3: Subsets](3-subsets.md)

  - 2–4 days (70–140 minutes)

- [Lab 4: Building Higher Order Functions](4-higher-order-functions.md)

  - 2–4 days (80–160 minutes)

- [Lab 5: Pascal's Triangle (Optional)](5-pascals-triangle.md)

- [Lab 6: Sorting (Optional)](6-sorting.md)

## Assessments and Solutions

The [Unit 8 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-8-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).

## Optional Teaching Resources

:::{sidenote}
:size: big

Please note: These documents will automatically open as *copies* in Google Drive.
:::

- [Vocabulary Activities](https://docs.google.com/document/d/1Z-v_ze-fn7L44pNaOE9BNt27ETbPHXmzqErF3877i4k/copy) (Units 7 and 8)

  - [Snap! Project URL Submission Form](https://docs.google.com/document/d/1U__8wMPUTEcb5pw1NJGJASEtn3e2y960gg1ra7YmxP8/copy)

  - [Formative Assessment Questions](https://docs.google.com/document/d/1_IImVcL69gfss3Q2ABvFsNYq_1aE5W0bkpf-B625q0c/copy)

  - [Unit Review Activity](https://docs.google.com/document/d/1KwAItxvr1tQE6sCf1g-oHp5M89M9PfX942htl1AIzLE/copy)

  - [Supplemental Journal Pages](https://docs.google.com/document/d/1dwl3UUloimTdvxDKQGYhQ4NnTldeHNeUrmnWNYOKeEM/copy)
