# The Game of Pong

:::{learn}
**In this project,** you are going to model a computer game called Pong, first developed by Atari in 1972. You will write the code for the paddle which will allow it to move up and down based on user keyboard input and also write the code for the ball which will allow it to bounce every time it hits a wall or the paddle.

```{image} ../../../../img/1-introduction/Pong_img/pongAnimation.gif
:alt: "Game of Pong"
:class: indent
:width: 325px
```
:::

::::{for-you-to-do}
1. ```{image} ../../../../img/icons/talk-with-your-partner.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   Discuss with your partner the mathematics behind the ball bouncing off the paddle. How does the initial direction of the ball as it hits the paddle relate to the final direction of the ball as it bounces off the paddle? The following diagram may help.

   ```{image} ../../../../img/1-introduction/Pong_img/Bounce.png
   :alt: "Initial and final directions of ball"
   :class: indent
   :height: 346px
   ```

2. Create the paddle and the ball sprites and give them their costumes (filled rectangle and circle).

3. :::{sidenote}
   Do this on your own but if you get stuck, look at these [hints for the Game of Pong](3b-pong-hints.md) on how to proceed.
   :::

   Write the code to have the paddle move up and down when the user presses the up arrow and down arrow keys. Don't let the paddle move beyond the edges of the stage.

4. Write the code to start the ball moving when green flag is clicked and to bounce off the stage edges and the paddle. Note that there is a built in block to bounce off the edges.
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Add scoring to your game. Every time the paddles bounces off the ball, the player should earn a point and every time the ball hits the right wall, the player should lose a point. You can create a variable to keep track of the score.

   ```{image} ../../../../img/1-introduction/Pong_img/ScoreVariable.png
   :alt: "Make variable score"
   :class: indent
   :height: 200px
   ```

2. Create a second paddle to allow the game to become multiplayer game. Adjust your code to accommodate keyboard input from two users.

   ```{image} ../../../../img/1-introduction/Pong_img/TwoPlayer.png
   :alt: "Multi Player Pong"
   :class: indent
   :width: 325px
   ```

3. Create a second paddle (or use the one from part B if you did that) and let this paddle be driven automatically by the computer for a "human versus computer" version of the game. Hint: You can automate the second paddle by using the following block from the Sensing menu:

   ```{image} ../../../../img/1-introduction/Pong_img/yPositionofBallSensing.png
   :alt: "(y position) of (Ball)"
   :class: indent
   ```
:::
::::
