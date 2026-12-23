# Coding the Coin Game

:::{learn}
In this activity, you will code essential blocks for a coin game algorithm.
:::

:::{todo}
Soon you will build a computer player that will always win (if it can). Computers "think" by calculating with numbers, so we need the computer decide whether to take 1 coin or take 2 coins based on the number of coins left.
:::

::::{for-you-to-do}
1. [![Click here to load this file. Then save it to your Snap! account.](../../../../img/icons/load-save.png)](snap:sparks/prog/U4/lab01/coin-game-starter.xml)

2. This most interesting parts of this code are these two blocks:

   - ![initialize state values up to state ()](../../../../sparks/img/U4/lab01/initialize.png) creates the list of win/lose values for each position
   - ![get machine move from state () using {}](../../../../sparks/img/U4/lab01/get-machine-move.png) decides which move the computer will make by using the win/lose values

   ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Read through the code inside each block, and figure out how they will work. (The code won't work yet; three blocks used inside aren't finished yet. You will code them soon.)

   :::{dropdown} the code inside each block
   ```{image} ../../../../sparks/img/U4/lab01/initialize-script.png
   :alt: "initialize state values up to state (max state) block definition"
   :class: indent
   ```

   ```{image} ../../../../sparks/img/U4/lab01/get-machine-move-script.png
   :alt: "get machine move from state (state) using {state values} block definition"
   :class: indent
   ```
   :::

3. Write the code that belongs inside these three blocks:

   - ![game over at state () ?](../../../../sparks/img/U4/lab01/game-over.png) should report true them the game is over (that is, when the position is less than 1).
   - ![do move () on state ()](../../../../sparks/img/U4/lab01/do-move.png) should report the new position of the game after taking away the input number of coins from the given position.
   - ![moves available from state ()](../../../../sparks/img/U4/lab01/moves-available.png) should report a list of the options the player has for a given position (usually 1 and 2 unless the player is at position 1).

4. Play a few games against the computer. It should play the game perfectly so it should be very hard for a human player to win. Fix any issues with your code.
::::

:::{learn}
In this activity, you coded the essential blocks for the core procedures in an AI coin game project.
:::
