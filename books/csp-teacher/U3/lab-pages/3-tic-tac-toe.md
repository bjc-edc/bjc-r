# Lab 3: Tic-Tac-Toe

:::{todo}
Can we cut all this commented out text? --MF, 8/31/19
:::

:::{todo}
Content: idenitfying if someone has won the game\
Goal: higher-order functions (learning `map` for the first time; reviewing others)

- Selim is worried that this is too complex a context for the introduction to `map` (Al and Mary agree.)
- Big unsettled debate: Do we motivate HOFs are capstones to make life easier or do we start with them and use the details later?
:::

In this lab, students will continue the Tic-Tac-Toe project by teaching the computer how to detect a win or a tie. To do this, the program must remember the moves that have been made. (In a sense, the program already *does* have that memory, but it is spread out among the nine sprite clones representing the individual squares. Here we add a model of the board in one place, so the program can reason about it.)

The capacity to remember and analyze moves will later be used to let the program make sensible moves as a player.

## Pacing

The 3 lab pages could be split across 2–4 days (**65–130 minutes**). Expected times to complete follow:

- 25–50 minutes (\<1 class period) on [Remembering the Moves and Possible Wins](course:csp/lists/tic-tac-toe/find-ties)\*
- 30–60 minutes (about 1 class period) on [Detecting A Win](course:csp/lists/tic-tac-toe/checking-for-a-win)\*
- 10–20 minutes (\<1 class period) on [Checking for Ties](course:csp/lists/tic-tac-toe/checking-for-ties)\*

:::{endnote}
**\*** [If you must abridge content to keep on pace](../../U1/overview.md#pacing), these are the pages that are safest to skip.
:::

## Lab Pages

- **Page 1: Remembering the Moves and Possible Wins.**

  - **Learning Goals:**

    - Understand how to use global variables to shift the knowledge in a program from a distributed form to a global view.
    - Gain experience with lists.

  - **Tips:**

    - The purpose of the preparatory activities on this page may not be immediately clear to students. Why do we need to have each square sprite have its own unique {var}`square number` variable? Why do we create a global {var}`board` variable when each sprite already knows if it has been clicked? The purpose should become clear on the next page, where students will learn how to use the global state of the board in order to detect wins and ties. If students seem to be losing the plot, ask them to think, without writing code, about how a program would know when someone has won the game.

- **Page 2: Detecting A Win.**

  - **Learning Goals:**

    - Refine the Tic-Tac-Toe game to declare a winner.
    - Understand how having a global view of the game gives the program the ability to analyze moves.
    - Gain experience with the higher-order function `map` and have a taste of its enormous power to simplify code.
    - Practice using the higher-order function `map` in context.

  - **Tips:**

    - Students have already seen expressions in which they take a *specific* item from a list, so they might be used to the item number being provided and the list being blank, but here we are doing it the other way. The input list for `item` is {var}`board`, and the item number is rotated in from the items in the list `{1, 2, 3}`.

      ```{image} ../../../../img/3-lists/map-item-board.png
      :alt: "map (item ( ) of (board)) over (list{1, 2, 3})"
      :class: indent
      ```

    - Although they've been warned against this on the previous page, some students may try to determine if there has been a win in the game by using eight nested `if then` conditionals:

      ```{image} ../../../../img/3-lists/U3ImageVideoAddendum_img/9conditionalsapproachtoTTT.png
      :alt: "if(not(item(1)of board=Empty) and (item(1)of board=item(2) of board) and (item(2) of board=item(3) of board)){}else{}"
      :class: indent
      :height: 200px
      ```

      As always, don't tell them that their working solution is wrong; still, encourage them to understand the elegance and simplicity of using `map` in solving this problem. (What if we were playing tic-tac-toe on a chessboard, so there would be many more winning triples? Would you still want to enumerate them in nested conditionals?)

    - :::{todo}
      Brian, you'll need to update this text and image with the correct block name (including "all") when you go back through the whole lab and complete the "empties" to "numbers" thing. --MF, 6/3/20
      :::

      Once the students have written the `status of all winning triples` block, it will be beneficial for them to compare the status of each winning triple to the corresponding configuration on the board. For example the eighth row of the list that the `status of all winning triples` block reports is the status of the diagonal with squares {3,5,7}, namely {X, Empty, Empty}, agreeing with the board picture.

      ```{image} ../../../../img/3-lists/U3ImageVideoAddendum_img/statusoftriples.png
      :alt: "status of winning triples reporting a table of values showing X X X for winning triplet 1-2-3 and showing X-Empty-Empty for triplet winning 3-5-7"
      :class: indent
      :height: 200px
      ```

      ```{image} ../../../../img/3-lists/U3ImageVideoAddendum_img/statusoftriplesBoardcrossed.png
      :alt: "Tic-Tac-Toe board showing X X X at top row, O at squares 4 and 8 with the rest of squares empty"
      :height: 200px
      ```

    - The elegant solution with `map` will use the <img src="../../../../img/3-lists/U3ImageVideoAddendum_img/contains.png" alt="()contains(thing)" height="40"> block to test all the possible winning triples at once. It may not be obvious to some students that this block can have a list of lists as an input as shown below.

      ```{image} ../../../../img/3-lists/U3ImageVideoAddendum_img/containswithlistoflist.png
      :alt: "(list{list{X,O,X},list{X,X,X}}) contains (list{X,X,X}) reporting true"
      :class: indent
      :height: 50px
      ```

      If this is an issue, encourage them not to think of a list of lists as a special case; lists are values, just as numbers are values, and a list can include any values.

- **Page 3: Checking for Ties.**

  - **Learning Goals:**

    - Refine the Tic-Tac-Toe game to announce a tie.

  - **Tips:**

    - Refining this game builds on students' understanding of lists and list operations including higher-order functions. This is likely to feel very satisfying to students. It is a major accomplishment!
    - For this part of the problem, the {var}`board` array we started with is more convenient than the `status of all winning triples` form we used to detect wins. What students should take away from this is that they have the power to manipulate data into whatever form is most useful for solving each problem that arises. Don't let them feel frustrated because it's not obvious to them ahead of time what format is best in each case; that comes with experience.

## Solutions

The [Unit 3 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-3-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).

## Correlation with 2020 AP CS Principles Framework

There are no AP CSP standards connected to this lab.
