# Daisy Design

:::{learn}
**In this project,** you are going to write code to draw the geometric design shown below, explore its variations and use it draw more complex designs.

```{image} ../../../../img/1-introduction/Daisy_img/Daisy.png
:alt: "Daisy"
:class: indent noshadow
:width: 242px
```
:::

:::::{for-you-to-do}
1. Discuss how this design was created. What are the fundamental building blocks? How are these arranged?

   ::::{endnote}
   You can watch this animation to get some ideas.

   :::{dropdown} this animation
   ```{image} ../../../../img/1-introduction/Daisy_img/DaisyAnimation.gif
   :alt: "Animation showing the creation of the Daisy design by rotation of a circle"
   :class: center indent
   :height: 400px
   ```
   :::
   ::::

2. The entire design is made up of circles. So the first thing to do is to write code that will create a circle. To do this, create a custom block `Draw Circle` via the “Variables” menu “Make a block” option. Hint: A regular polygon with 30 or more sides is a good approximation for a circle.

3. Now that you can draw a circle, you can generate the Daisy Design by rotating your sprite a bit at the end of each circle drawn. In the design above there are 24 circles. How much must the sprite turn each time a circle is drawn in order to make a full cycle of 360° when all the circles are drawn? Create a custom block `Draw Daisy` to do this.
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Extend your code so that you can create the following patterns.

   ```{image} ../../../../img/1-introduction/Daisy_img/DoubleDaisy.png
   :alt: "Two Daisies"
   :class: indent
   :width: 240px
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/TrioDaisy.png
   :alt: "Triangle of Daisies"
   :width: 240px
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/TripleDaisy.png
   :alt: "Three Daisies"
   :class: indent
   :width: 240px
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/SixDaisy.png
   :alt: "Hexagon of Daisies"
   :width: 240px
   ```

2. Consider the following variations on the pen color and thickness for the Daisy Design. Note that in the first design, color changes within each circle, while in the second design, pen thickness changes within each circle. Study the code and explore your own such variations.

   ```{image} ../../../../img/1-introduction/Daisy_img/penColor.png
   :alt: "set pen hue to ((abs of(direction))/3.6)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/ColoredDaisy.png
   :alt: "Color variation in Daisy"
   :class: indent
   :height: 250px
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/penSize.png
   :alt: "set pen size to(abs of((direction-180)/30)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/VariedThicknessDaisy.png
   :alt: "Pen thickness variation in Daisy"
   :class: indent
   :height: 250px
   ```

3. Create your own variations of the Daisy Design and share with your classmates.
:::
::::
