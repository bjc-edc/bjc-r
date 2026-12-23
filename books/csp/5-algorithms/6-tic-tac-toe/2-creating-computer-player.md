# Creating a Computer Player

:::{todo}
MF: Project still needs to be wrapped up and updated online
:::

:::{learn}
**On this page**, you'll make the computer play against the human player.
:::

The game currently allows two human players to take turns playing. But you don't really need a computer to keep track of moves for two human players. We want the human player to take turns with a computer player that will move automatically. To simplify the project, we'll assume that the human player will always move first (playing X) and that the computer is playing O.

## Have the Computer Move Randomly

For now, you'll create a computer player that moves to *random* positions on the board. (It won't be a very good player, but you'll fix that once the structure of the code for the computer's move is in place.) Once the program decides where it wants to move, you'll use `broadcast` to send a message to tell the clone with the matching {var}`position number` to record a move. (For the human player, `when I am clicked` serves this purpose, but the computer's moves aren't prompted by the user clicking a square.)

:::{endnote}
Recall that clones are temporary copies of a sprite. You learned about them in [Unit 3 Lab 1 Page 5: Building a Tic-Tac-Toe Board](../../3-lists/1-abstraction/5-building-tic-tac-toe.md#clones).
:::

```{image} ../../../../img/blocks/broadcast.png
:alt: "broadcast"
:class: indent
```

```{image} ../../../../img/blocks/when-i-receive.png
:alt: "when I receive"
:class: indent
```

:::{sidenote}
You first saw `broadcast` and `when I receive` on [Unit 1 Lab 2 Page 2: Making Programs Talk](../../1-introduction/2-gossip-and-greet/2-gossip.md).
:::

`Broadcast` sends out a message to all the sprites in the project. Any scripts that start with `when I receive` and have a matching message in the input slot will run.

If you select "any message" from the `when I receive` dropdown menu and you click the right-pointing triangle, you can use the `data` variable to access the message.

```{image} ../../../../img/blocks/when-i-receive-any-message.png
:alt: "when I receive (any message) (data)"
:class: indent
```

:::::{for-you-to-do}
1. If it isn't open already, open your U5L6-TicTacToe project.

2. Find the script that starts `when I am clicked`. That script handles a move by the human player. Now start a new script next to it:

   ```{image} ../../../../img/5-algorithms/when-receive.png
   :alt: "when I receive (any message) : if (message) = (square number) [nothing in script slot yet]"
   :class: indent
   ```

3. Create an abstraction to contain everything inside the `if` statement from the `when I am (clicked)` script and use it in both scripts.

   ```{image} ../../../../img/5-algorithms/when-clicked.png
   :alt: "when I am (clicked) { if ((costume #) = 1) { move in this square } }"
   :class: indent
   ```

   ```{image} ../../../../img/5-algorithms/when-receive-move.png
   :alt: "when I am (clicked) { if ((message) = (square number)) { move in this square } }"
   :class: indent
   ```

4. ::::{sidenote}
   :size: big

   :::{dropdown} How do I know which squares are vacant?
   Look in {var}`board`.
   :::
   ::::

   In order to debug the `when I receive` script, edit the `move in this square` block. After your code for Player X's turn, *temporarily* pick a random vacant square and use `broadcast` with that square number as the message. (If your `when I receive` script is working, the computer will move in the corresponding square.)

5. Take turns with your partner playing Tic-Tac-Toe against the computer. Fix any bugs you find.
:::::

## Give the Computer a Simple Strategy

Instead of having the computer move at random, you will start to give the computer some strategy. Unlike people, all squares on the tic-tac-toe board are *not* created equal. Playing in the center (position 5) or on a corner (positions 1, 3, 7, or 9) is better than playing on an edge (positions 2, 4, 6, or 8).

```{image} ../../../../img/5-algorithms/position-ranking.png
:alt: "Tic-tac-toe grid showing happy faces in the corners and center and sad faces on the four edges"
:class: indent noshadow
```

:::::{for-you-to-do}
6. ```{image} ../../../../img/icons/talk-with-another-pair.png
   :alt: "Talk with Another Pair"
   :class: imageRight
   ```

   Why is playing in the center or a corner better than an edge? Compare your explanation with that of other students.

7. Create a ![best empty square](../../../../img/5-algorithms/best-empty-square.png) block that reports the best position on the board that is not yet filled. Use it as input to your `broadcast` instruction in place of `random`.

   ::::{endnote}
   :::{dropdown} Click for a hint about `best empty square`.
   ```{image} ../../../../img/5-algorithms/empties.png
   :alt: "list (5, 1, 3, 7, 9, 2, 4, 6, 8)"
   :class: indent
   ```
   :::
   ::::

8. Take turns playing games against the computer. Make sure the computer player only chooses an edge if all of the corners and the center are already filled.

![Save your work](../../../../img/icons/save-now.png)
:::::
