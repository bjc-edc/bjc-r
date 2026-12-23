# Lab 3: Subsets

First, students build a block to enumerate the different options at an ice cream shop, given a set of flavors. The complexity of the problem increases with the number of flavors and the option to duplicate flavors. One challenge is that the result is a list of lists, so students have to be careful to remember whether the input to a block is a list of simple elements or a list of lists. Then, students list the 2<sup>*n*</sup> subsets of a given set (list), extending the Ice Cream Bowls problem to an unlimited number of purchased flavors. The algorithm for enumerating subsets is tricky, and the coding of the recursion has a tricky base case.

## Pacing

The 2 lab pages could be split across 2–4 days (**70–140 minutes**). Expected times to complete follow:

- 35–70 minutes (1–2 class periods) on [Counting Ice Cream Bowls](course:csp/recursive-reporters/subsets/ice-cream-bowls)
- 35–70 minutes (1–2 class periods) on [Listing the Subsets](course:csp/recursive-reporters/subsets/subsets)

## Lab Pages

- **Page 1: Counting Ice Cream Bowls**

  - **Learning Goal:** Explore a problem with a solution of exponentially increasing length.

  - **Discussion:** How is recursion structured in "Counting Ice Cream Bowls"?

    - What are the base cases?
    - How does recursion reduce the problem to a simpler version of itself?
    - How does the algorithm for 2-scoop bowls help you build an algorithm for 3-scoop bowls?
    - In what ways is this project similar to `tree`?

  - **Tips:**

    - Make sure students understand that a vanilla-chocolate bowl is the same as a chocolate-vanilla bowl. This is helpful in building a recursive algorithm for the problem; once a flavor is used completely, it can be ignored, with a recursive call to the remaining flavors.
    - Expect students to have a lot of difficulty starting; encourage them to list all the 2-scoop bowls for 8 flavors as a start. When students write this list, they should notice that all the options for one flavor are exhausted, then all the options for a second flavor, and so on, which should lead them to understand how recursion can solve the problem.
    - If students previously worked through Pascal's Triangle, ask them about connections in this project. The total number of possible bowls is driven by the numbers in Pascal's Triangle, and students can even gain insight into the algorithm: a 3-scoop bowl from 8 flavors is found by either a 2-scoop bowl with 7 flavors (then adding the 8th), or by a 3-scoop bowl from 7 flavors (not using the 8th).
    - If students still cannot see a recursive way to code the algorithm, ask them to list all the 2-scoop bowls for 9 flavors, starting with a new ninth flavor you declare. It's likely they will exhaust the ninth flavor, then recognize their previous list as the rest of what is needed.
    - Some students will have trouble with the data structure here, since the result is a list of small lists. In particular, using the results from the 2-scoop problem to help solve the 3-scoop problem is challenging. Students who make this leap should be capable of handling the *n*-scoop case, since it is very similar.
    - Students are likely to build separate blocks for 2-scoop and 3-scoop algorithms. When prompted to go for 4 scoops, they are likely to recognize the similarities in the previous work, much like the different algorithms for `tree2` and `tree3` eventually led to a single overarching `tree` block.
    - Depending on students' programming structure, allowing repeated flavors can be simple or devastatingly difficult. This is a more difficult extension than it appears.

- **Page 2: Subsets.**

  - **Learning Goal:** Explore one of the classic problems in computer science: subsets.

  - **Discussion:** How is recursion structured in "Subsets"?

    - Where are the base cases this time?
    - How does recursion reduce the problem to a simpler version of itself?
    - How can you tell from the recursion that the resulting list will have 2<sup>*n*</sup> elements?

  - **Tips:**

    - As the hints page notes, the base case is very difficult to get right here. Very often, students say that if there is one item in the list, the result should be that item, *but this is incorrect* because of the empty set. There are two possible base cases students should use: if there is *nothing* in the list, the result should be a list containing one item, which is an empty list: ![list{list{}}](../../../../img/8-recursive-reporters/emptyset.png)\
      If there is one item in the list, the result should be a list of two elements: the empty set, and a list containing the item:

      ```{image} ../../../../img/8-recursive-reporters/oneitemsubset.png
      :alt: "list{list{},list{item 1}} reporting a list containing the empty list and list with item 1"
      :class: indent
      ```

      Stressing that the empty set must always be part of the output is a step toward this.

    - It is also helpful to remind students that the output of `subsets` is always a list of lists. This can help resolve some of the difficulties around the base case; in many ways it is easier to solve the problem with 3 items than it is with 1!

    - Students who have worked on Ice Cream Bowls are better prepared for this project in several ways. They're more familiar with using lists of lists. They've also built the basic idea that leads to the recursive call: an item is either in, or it's out, and either way dictates a simpler set. It is even possible to solve Subsets using only calls to Ice Cream Bowls functions: the subsets of *n* items include all the *n*-scoop bowls, all the *n*-1-scoop bowls, …, all the 1-scoop bowls, and the 0-scoop bowl.

    - The hint page tells students that the `append` block is needed, and shows the general structure of the block.

    - Students will have trouble coming up with `map` as a means to repeat the item into the half of subsets that contain the item. There are other ways to do it, but `map` is necessary if attempting to do it within the `append` line.

    - A counter variable can count the number of recursive calls to show that for any *n*, the basic version of the Subsets algorithm runs in exponential time, with the number of calls doubling each time *n* increases by one. This algorithm does not complete in "reasonable time."

    - On the last page, students are given the opportunity to simplify the algorithm by eliminating duplicate calls. The speedup will be very noticeable. Still, since the result is a list of 2<sup>*n*</sup> items (each a sublist of the original list), and each of those has to be added to the list somehow. The *number of recursive calls* is reduced from exponential to linear, but not the running time, because there are still 2<sup>*n*</sup> calls to `in front of.` If possible, ask students to compare the two versions of `subsets` for speed, especially on larger lists. Note that depending on the algorithms students programmed, their first definition may already avoid redundant recursive calls; if so, show them the version provided on [this page](course:csp/recursive-reporters/old/subsets-and-efficiency).

## Solutions

The [Unit 8 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-8-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).
