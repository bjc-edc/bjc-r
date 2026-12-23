# Lab 5: Pascal's Triangle (Optional Lab)

**Pascal's Triangle.** Students build a block to compute values in Pascal's Triangle, a branched recursive function. The code closely follows the idea that each number in the triangle is the sum of two numbers above it. The project includes some discussion of the efficiency of the recursion, and some options for improving it.

::::{todo}
## Pacing

:::{todo}
MARY: Is this up to date? --MF, 5/16/20
:::

The X lab pages could be split across X–X days (**X–X minutes**). Expected times to complete follow:

- 50–100 minutes (1–3 class periods) on [Pascal's Triangle](course:csp/recursive-reporters/pascals-triangle/pascals-triangle)
- 50–100 minutes (2–3 class periods) on [Pascal's Triangle and Efficiency](course:csp/recursive-reporters/pascals-triangle/pascal-efficiency)
::::

## Lab Pages

- **Page 1: Pascal's Triangle.**

  - **Learning Goal:** Understand branched recursion and functions.

  - **Discussion:** How is recursion structured in Pascal's Triangle?

    - What are the base cases?
    - What potential problems could happen if the base cases are not well specified?
    - What problems are caused by the structure of recursion here, and how could you solve them?

  - **Tips:**

    - Many students will make errors about the numbers in each row, because of the different indexing involved. It is helpful to tell students that the "first" number in the *n*th row is *n*. (The "*zeroth*" number is 1.) Even so, expect many debugging issues to come up around improper indexing.
    - For students to write the general recursion here, it is very helpful to give multiple numeric examples like the ones used. More numeric examples are better than trying to explain the generalization directly, because that gives away the code students will write.
    - Students will make errors by ignoring the base cases, notably the 1s at the end of a given row. This base case is necessary or an indexing error may occur.

- **Page 2: Pascal's Triangle and Efficiency.**

  - **Learning Goal:** Understand that the running time for `pascal` can differ significantly depending on the algorithm used.

  - **Tips:**

    - Students may think something is broken when calling `pascal` with high inputs: this is the effect of the massive recursion. Including a visible counter variable can show students that things are working. However, you'll need to watch for the difference between a long recursion, and an infinite one caused by an error in base cases.
    - Advanced students focusing on memoization may decide to scrap the recursion for iteration, and this is fine; encourage them to use recursion if they can figure out how to do so. (Don't let them think that the inefficiency is *because of* recursion. We could write inefficient iterative code, or efficient recursive code.) The memoization function will track the list of known values, use it when one is available, and record a new value when not available. For a simpler version of memoization, you could ask students to build an efficient calculator of Fibonacci numbers using this concept.

## Solutions

The [Unit 8 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-8-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).
