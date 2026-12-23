# Hints For The Game of Pong

:::{for-you-to-do}
1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/1-introduction/U1L5-pong-student.xml)\
   Examine the starter file where a rectangular paddle sprite and a circular ball sprite have been created for you.

2. Write the code for the paddle first. The paddle should be allowed to move only up and down near the right edge of the screen. When the user presses the up/down arrow keys on the keyboard, the paddle should move up or down a certain amount but it should never wander off the edges of the screen. You may find the following blocks useful.

   ```{image} ../../../../img/1-introduction/Pong_img/PaddleCodeHint.png
   :alt: "Paddle code blocks: when green flag clicked, when up arrow pressed, when down arrow pressed, go to x: (230) y:(0), if on edge, bounce, change y by (15), change y by (-15)"
   :class: indent
   :width: 400px
   ```

3. The code for the ball is a bit trickier due to the paddle bounce. Initialize the ball to appear in the middle of the screen and give it a random direction. Then check if the ball is at the edge of the screen or is touching the paddle. In each case the ball needs to bounce. Snap! already provides you with a block for bouncing off the edges of the screen.

   ```{image} ../../../../img/1-introduction/Pong_img/edgeBounce.png
   :alt: "if on edge, bounce"
   :class: indent
   :width: 161px
   ```

   You can write the code for the ball bouncing off the paddle by realizing that the ball bounces from the paddle with the negative of the direction at which it hits the paddle. Remember that in Snap! positive angles are measured clockwise from the 0°, up direction, and negative angles are measured counterclockwise from the 0°, up direction.

   ```{image} ../../../../img/1-introduction/Pong_img/Bounce.png
   :alt: "Ball bouncing with final direction equal to the negative of the initial direction."
   :class: indent
   :height: 346px
   ```

   ```{image} ../../../../img/1-introduction/Pong_img/Directions.png
   :alt: "Directions: 0, 90, 180, 270 and 0, -90, -180, -270"
   :width: 517px
   ```

   Now write the code for the ball. You may find the following blocks useful.

   ```{image} ../../../../img/1-introduction/Pong_img/BallCodeHint.png
   :alt: "Ball Code blocks: when green flag clicked, forever, if( ), (-1)X(direction), touching(Paddle)?, go to x:(0) y:(0), point in direction (), if on edge, bounce, move (5) steps, pick random (0) to (360)"
   :class: indent
   :width: 400px
   ```
:::
