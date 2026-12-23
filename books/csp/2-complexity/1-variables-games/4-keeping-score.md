# Keeping Score with Global Variables

:::{learn}
**On this page,** you will use a *global variable* to keep score in your Click Alonzo game.
:::

In your Number Guessing Game, you used *script variables* to store information (the value of {var}`secret number`) that was needed by only one script. To keep score in Click Alonzo, more than one script will need access to that information, so you'll use a *global variable*.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Global Variable**

A **global variable** is a variable that is usable by all scripts in the program.
:::

:::{endnote}
<strong>When are global variables needed?</strong>

Most of the time, script variables are a better choice because they can't be changed by some other part of the program, and so they reduce the chance of bugs. But **if multiple scripts need access** to a variable or **if the information in that variable needs to be saved** with your project, then use a global variable.
:::

:::::::{for-you-to-do}
1. Open your U1L1-ClickAlonzo project, play the game, and review the code so you remember how it works.

2. :::{div}
   :class: saveAs

   <span class="text">"U2L1-ClickAlonzo"</span>![Save your work as U2L1-ClickAlonzo](../../../../img/icons/save-this-as.png) Be sure to **rename your project** with "U2" in the filename.
   :::

   :::{take-note}
   If you save new work under an old filename, Snap! will overwrite your original project. Use "Save as..." from the Snap! File menu to save with the new name. When you load an older project and are about to make a big change, get in the habit of *saving first, with the new name, before you change anything*.
   :::

3. Create a global variable named {var}`score`. Here's how.

   ::::{div}
   :class: narrower

   **Making a Global Variable**

   :::{div}
   :class: list-lower-alpha

   1. Click ![make a variable button](../../../../img/1-introduction/make-a-variable.png) in the Variables palette. (It's not a block; you can't drag it into the scripting area.)
   2. Type the title for your variable. In this case, it's {var}`score`.
   3. Click "OK."
   :::
   ::::

4. Use the {var}`score` variable to keep track of the player's score:

   1. Initialize {var}`score` to 0 at the beginning of the game.

      {anchor}`vocab-2`

      :::{vocab}
      :size: full

      \: **Initialization**

      Setting the starting value of a variable is known as **initializing**the variable.
      :::

      {ap-standard}`AAP-1.B.1`

   2. Make the program `change` the score by 1 whenever the sprite is clicked.

      {anchor}`exam-1`

      ::::::{ap-exam}
      :size: full

      :::::{div}
      :class: pseudop

      ::::{python-preview}
      :::{dropdown} What would this look like in Python?
      ```python
      score = score + 1
      ```
      :::
      ::::

      <img src="../../../../img/2-complexity/change-score-by-1.png" alt="change (score) by (1)" class="nopadtb"> (which means ![set(score) to (score+1)](../../../../img/2-complexity/set-score-to-score-plus-one.png)) would be written as `score ← score + 1` or ![score ← score + 1](../../../../img/2-complexity/score-increment-blocktran.png).
      :::::
      ::::::

5. ```{image} ../../../../img/icons/pair-programming-swap.png
   :alt: "Pair Programming Swap"
   :class: imageRight
   ```

   **Test and debug.** Play the game enough to make sure that the score variable works. ![Save your work](../../../../img/icons/save-mini.png)

6. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Right now, the game doesn't have a way to win, but you'll change that. Decide on the score that you will use to test whether the player has won.

7. Use a conditional to determine when the player reaches that score. When they do:

   1. Make Alonzo stop jumping around.
   2. Make Alonzo appear again. (You'll have to reset the ghost effect.)
   3. Congratulate the player for a few seconds.

8. **Test and debug.** Take turns playing, and fix any bugs. ![Save your work](../../../../img/icons/save-mini.png)

   :::{take-note}
   **Debugging Tip: Display of Variables**

   When you are debugging your code, it can help to see the value of a variable at different points in your program. This is done differently for local and global variables:

   - Global variables have check-boxes that control the display of the variable *watcher* on the stage (shown below).

     ```{image} ../../../../img/2-complexity/Debugging/golbal-variables-checked.png
     :alt: "Checking the global variables in the palette."
     :class: indent
     :height: 300px
     ```

     ```{image} ../../../../img/2-complexity/Debugging/global-variables-displayed.png
     :alt: "Displaying the global variable on the stage"
     :class: indent
     :height: 300px
     ```

   - If it's a *local* (script) variable, you can **use the `show variable` block** inside the script to display a watcher on the stage (and use `hide variable` to hide it again).
   :::
:::::::

:::{if-time}
9. If the sprite moves without being clicked, make the score go down by 1.
10. Game too hard? Increase the score by 2 for a hit. Too big a change? Increase by 3 for a hit, decrease by 2 for a miss. You can make arbitrarily fine adjustments. This process is called *playtuning* a game.
:::
