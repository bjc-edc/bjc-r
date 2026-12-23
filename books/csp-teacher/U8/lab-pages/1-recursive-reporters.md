# Lab 1: Recursive Reporters

This lab extends the learning students have done about recursive commands to **recursive reporters**, functions that use recursions for organization and bookkeeping. Students create and experiment with simple recursive reporters, and learn how recursive reporters differ in structure from recursive commands.

## Pacing

The 2 lab pages could be split across 2–4 days (**80–160 minutes**). Expected times to complete follow:

- 30–60 minutes (about 1 class period) on [Counting Trees](course:csp/recursive-reporters/recursive-reporters/counting-trees)
- 50–100 minutes (2–3 class periods) on [Writing Recursive Reporters](course:csp/recursive-reporters/recursive-reporters/writing-recursive-reporters)

## Lab Pages

- **Page 1: Counting Trees.**

  - **Learning Goal:** Understand how recursive reporters differ from recursive commands.

  - **Discussion:**

    - What is a recursive reporter, and how does it behave?

      - **Important note:** hold this discussion after students have worked on Jasmine's recursive reporter.
      - What does Jasmine's recursive reporter call?
      - Why is the base case important?

    - What issues do you have to think about when building a recursive reporter?

      - What does the `report` block do?
      - How can you be sure a recursive reporter will eventually reach a base case?

  - **Tips:**

    - As students complete the table, see if they are using Snap! to do the work or are counting by hand. If counting by hand, students may miss some of the branches, and may miss the overall concept of finding a pattern from one level to the next. Remind them about the recursion in how `tree` is built.
    - Students may need a refresher on the phrase "power of two".
    - Even though there is a note on this page about it, students often forget they must hit "Apply" before they can use a block recursively.
    - For students having trouble writing the recursion, ask them what they would write in language. This may help them build a useful description.
    - It's okay to move on if not all students have successfully built the recursive reporter. Some correct code appears later on the page, and another opportunity is given to solve a similar problem.
    - The work on the `triangles in fractal` block should go very similarly to the work earlier on this page. Students may need a moment to figure out the relationship, either through a look back at the code from Unit 6, or by making a table.
    - One potential mistake here is for students to count only the smallest triangles. Resolve this by having students build a level 2 triangle fractal, then asking them to count the triangles. They should say there are 4 triangles, not 3, and this will help them discover the relationship.

- **Page 2: Writing Recursive Reporters.**

  - **Learning Goal:** Understand combiners in recursive reporters.

  - **Discussion:** How do I use operations and combiners in recursive reporters?

    - What math combiners could be used in a recursive reporter, and how do they work?
    - What string combiners could be used in a recursive reporter, and how do they work?
    - What list combiners could be used in a recursive reporter, and how do they work?

  - **Tips:**

    - The initial exercise on factorial should be a good check of students' progress on the previous pages, especially their understanding of how to build a recursive call.
    - Students may have more difficulty using list and string combiners than math combiners in recursion. When possible, show how the list and string combiners behave like math combiners (producing a single answer from two partial answers).
    - The `letter count` activity can be solved without recursion. If students do this, good! Show their solution along with the recursive solution. You should let these students know that learning recursion is still important, and that many problems are more easily solved with recursion.
    - If students are having trouble with building the recursive call in letter count, have them write a sentence, then cover up the first word. Then cover the first and second words. This could help them see the potential for a recursive solution.
    - If time is tight, skip the `my join words` task.

## Solutions

The [Unit 8 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-8-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).
