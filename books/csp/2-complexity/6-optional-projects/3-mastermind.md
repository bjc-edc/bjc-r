# Mastermind

:::{todo}
If I'm not misunderstanding these instructions, I think it's confusing to have the students play with two sequences at once (which I've never seen before) and then build the project with only one sequence at a time (except for the TIF?). I think it should be one at a time in the "on paper" example too. --MF
:::

:::{todo}
PG: This has the same potential as TTT to be a multistage (year long) project. I'd elevate it, provided that a good /learning/ goal is clarified.

BH: What a great project! We should finish it with the computer guessing.

MF: I want to revise this page to reduce the text wall and to make the rest of the page look more like the rest of our content.
:::

:::{learn}
**In this project,** you will begin to build the game Mastermind™. In this game, one player selects a sequence of four secret colors, and the other player tries to guess it.

```{image} ../../../../img/1-introduction/mm-snapshot.png
:alt: "Snapshot of game"
:class: indent
:width: 250px
```
:::

::::{for-you-to-do}
1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/2-complexity/U2-Mastermind.xml)\
   Look at the scripts. There are six sprites, four for the player's guess and two for the feedback to the guesser.

   :::{div}
   :class: narrower

   **Feedback to the guesser** is two numbers (as shown in each row of the game in the image above):

   - How many colors are in the *correct* positions? (The goal is to have all four correct.)
   - How many correct colors are in *incorrect* positions?
   :::

2. Play a game of Mastermind with your partner *on paper*.

   :::{div}
   :class: narrower

   **Mastermind Rules**

   - **Each player should write down a sequence of four colors** without letting your partner see it.

     - For convenience, you can use the first letter of each color name to represent that color: <strong><u>r</u></strong>ed, <strong><u>o</u></strong>range, <strong><u>y</u></strong>ellow, <strong><u>g</u></strong>reen, <strong><u>b</u></strong>lue, <strong><u>v</u></strong>iolet. (For now, don't use the same color more than once, though people also play that way.)

   - **Take turns guessing your partner's colors**. When your partner makes a guess, give two numbers as feedback as described above.

     - For example, if your secret colors are **royg** and your partner guesses **goby** you reply "one and two," because one color (orange) is in the correct position, and two colors (yellow and green) are in the secret sequence but not in the correct positions.

   - **Use the information you have from earlier guesses** to make the best guesses you can.

     - For example, after **goby** in the example above, you might think, "One of my colors is in the correct position, and two other colors are correct. I'm going to guess that green is in the correct position, and orange and blue are somewhere in the list. So a good next guess would be **grob** because that has green in the same place as before, and orange and blue moved over." Your partner will reply "zero and three," which sounds like negative progress because now none are in the correct place, but it isn't because now you know for sure that green wasn't the correct-position color, so on your next guess you might try orange in the second position, and so on.
   :::

3. You'll build the Mastermind program in stages over the course of the year. Now your goal is to support two human players using the computer as a notepad to record guesses and feedback:

   - Find out the two players' names so you can use them to keep track of whose turn it is.

   - Ask one player to make a guess (using four letters like **goby** above).

     ```{image} ../../../../img/2-complexity/mm1.png
     :alt: "first guess interaction"
     :class: indent noshadow
     ```

   - Display that guess on the screen.

     ```{image} ../../../../img/2-complexity/mm2.png
     :alt: "four colors displayed"
     :class: indent noshadow
     ```

   - Ask the other player for feedback, as two numbers.

     ```{image} ../../../../img/2-complexity/mm3.png
     :alt: "asking interaction"
     :class: indent noshadow
     ```

     ```{image} ../../../../img/2-complexity/mm4.png
     :alt: "four colors 2 points"
     :class: indent noshadow
     ```

   - Keep doing that until the guesser gets the correct answer.

   :::{endnote}
   You'll find it useful for a script to be able to tell a particular sprite what to do. There's a tool to do that: the ![tell (sprite) to (action)](../../../../img/1-introduction/tell.png) block. For example:

   ```{image} ../../../../img/1-introduction/tell-alonzo.png
   :alt: "tell (Alonzo) to (say ...)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/tell-correct.png
   :alt: "tell (correct position) to (show value (# correct))"
   :class: indent
   ```
   :::
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Instead of asking the guesser to type in four letters, you could have six color buttons that the guesser could click in order. To do this, make six more sprites, each with a color, and put them off on the side of the stage so they won't be confused with the recorded guesses. You should also have an "erase" sprite with this character as its costume: ⌫ and an "okay" sprite, maybe with a check mark: ✓. Make sure that these buttons update the display appropriately.
2. Let both players have secret color sequences, and take turns guessing each other's list. You'll have to add a second column of guesses toward the right side of the stage, and a second set of sprites. The game ends when either player guesses correctly.
:::
::::
