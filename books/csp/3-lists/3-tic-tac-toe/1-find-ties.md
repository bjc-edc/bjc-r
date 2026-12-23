# Remembering the Moves and Possible Wins

:::{learn}
**In this lab**, you will continue your [Tic-Tac-Toe project](../1-abstraction/5-building-tic-tac-toe.md) to make the program *analyze* the game board to detect wins and ties.

**On this page**, you'll prepare by allowing the program to record the moves that are made, and teach it the winning groups of three squares.
:::

When you first wrote Tic Tac Toe, it was easy to detect illegal moves (moving to a square that's already wearing an X or O costume) because each sprite could test for that without knowing about the rest of the game board. But to detect wins and ties, the program needs a way to test the state of the *whole game board*, not just one individual piece. So, you'll use a *global variable*, ![board](../../../../img/5-algorithms/board.png), to keep track of whether the square in each position is empty or filled with an X or an O.

:::{sidenote}
You learned about **global variables** on [Unit 2 Lab 1 Page 4: Keeping Score with Global Variables](../../2-complexity/1-variables-games/4-keeping-score.md).
:::

```{image} ../../../../img/3-lists/ttt-board-var.png
:alt: "picture of: watcher of board variable showing {O, O, X, 4, X, 6, X, 8, 9}; and Tic Tac Toe game with X, X, O in top row; empty, X, empty in middle row; and X, empty, empty in bottom row"
:class: indent noshadow
```

:::{for-you-to-do}
1. Open your **U3L1-TicTacToe** project, and save it as **U3L3-TicTacToe** so you'll still have your old version when you edit the new one.
2. Make a global variable called {var}`board` that, at the beginning of the game, contains a list with the numbers from 1 to 9.
:::

Each sprite needs to know its own position on the board so that you can use the `item of` block to replace that position with an X or an O. So, you'll create a *sprite variable*, <img src="../../../../img/3-lists/position-number.png" alt="position number" class="nopadtb">, and each clone will have its *own version* of this variable.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Sprite Variable**

A **sprite variable** is like a global variable in that it *doesn't* belong to a particular *script*, but it does belong to a particular *sprite.*
:::

:::::{for-you-to-do}
3. :::{sidenote}
   You learned about **initializing variables** on [Unit 2 Lab 1 Page 1: Developing a Number Guessing Game with Script Variables](../../2-complexity/1-variables-games/1-number-guessing-game.md).
   :::

   Create a sprite variable {var}`position number`.

   :::{div}
   :class: narrower

   You make a sprite variable similarly to how you make global variables:

   - Click <img src="../../../../img/1-introduction/make-a-variable.png" alt="make a variable button" class="nopadtb noshadow"> in the Variables palette.
   - Then, as you are typing the variable's name, select "for this sprite only" to make it a sprite variable.

   ```{image} ../../../../img/3-lists/square-number-var.png
   :alt: "variable name dialog box with 'for this sprite only' selected"
   :class: indent
   ```
   :::

4. As you create the clones, set each one's {var}`position number` to the appropriate value (1-9).

   ::::{endnote}
   :::{dropdown} Click for a hint on setting the {var}`position number`.
   In the loop that makes the clones, increase the parent sprite's variable by one for each new clone so that each clone will have a unique value.
   :::
   ::::

   :::{take-note}
   Make sure that the parent's {var}`position number` doesn't end up being a number 1-9 so that it doesn't conflict with a clone.
   :::

5. When a square is clicked, replace that square's entry in the {var}`board` list with X or O as appropriate.

6. Watch the values stored in the {var}`board` variable as you play a game of Tic Tac Toe. Make sure that it updates as you expect it to, and fix any bugs.
:::::

## Storing All the Ways to Win

To program a way to detect a win, you need to determine what counts as a win. You'll store each possible winning triple as a list of three position numbers (a *triple*). For example, this winning triple could be represented as <img src="../../../../img/3-lists/{3,5,7}.png" alt="list{3, 5, 7}"> because the win is in the 3{sup}`rd`, 5{sup}`th`, and 7{sup}`th` positions:

```{image} ../../../../img/3-lists/winning-combo-357.png
:alt: "diagonal win bottom left to top right"
:class: indent noshadow
```

:::{for-you-to-do}
7. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)

   1. How many winning triples are possible?
   2. Write down each of the possible winning triples.
:::

You *could* check for each possible win separately:

```{image} ../../../../img/3-lists/silly-check-win.png
:alt: "is there a win? (Comment: Don't build this!! Just read it.) : if (is there a win at (1) (2) (3) ?) report (true); if (is there a win at (4) (5) (6) ?) report (true); ...; if (is there a win at (3) (5) (7) ?) report (true); report (false)"
:class: indent
```

But that's way too much code, especially because you'll have to do something very similar again, later on, when the computer actually plays against you. Instead, you'll create a list to store all of the possible winning triples so you can check it against the current state of the game stored by {var}`board`.

:::{for-you-to-do}
8. ```{image} ../../../../img/icons/save-mini.png
   :alt: "Save Your Work"
   :class: imageRight
   ```

   Create a reporter that outputs a list of all possible winning triples. It will look something like this:

   ```{image} ../../../../img/3-lists/winning-triples.png
   :alt: "winning triples partial block definition showing a list with at least two lists inside it: {1,2,3} and {2,5,8}"
   :class: indent
   ```

9. ![Save. You will use this later.](../../../../img/icons/save-use-later.png)
:::
