# Curve Stitching

:::{todo}
PG: I'm glad this now has references to the extensions (and is no longer called Astrid). I like the idea of turtlifying it, though only the hint directs students away from a turtle solution. Using the method of locating the points by algorithm, storing them, then using that list of coordinates will be simpler than pure turtle, possibly even for the cardioid and other such envelopes inside a circle). I'd be inclined to have it start with just the animated image, and another one, a bit slower, animating the cardioid development in a circle (one end moves a step at a time, the other end two steps for cardioid), letting kids figure out what generating rule is involved. It's just personal taste, but I find "With your partner discuss" to be such a lame schoolish Micky Mouse instruction—no real setting tells us to discuss with our partner. And what business, in an optional project do we have saying "develop an algorithm and then use abstraction"? What sense does it make for us to say how to do what students don't have to do at all? With the slowly developing image (the current animation is just fine) students should have enough information to invent, if they like.

BH: See the red boxes.

MF: Needs rewrites
:::

:::{todo}
**Why do this?** To give the students a chance to apply their skills of developing algorithms and using abstractions in the context of a visual arts project. To motivate students with interest in arts and to give them an opportunity to synthesize their artistic skills with their knowledge of algorithms and coding.\
**Why here?** At this point in the curriculum the students know enough to be able to complete a computational visual art project with minimal hand-holding.
:::

:::{learn}
**In this project,** you will create a mathematical art design and explore its variations. (Click the picture to see an animation.)

```{image} ../../../../img/3-lists/Astrid_img/AstridAnimation.gif
:alt: "Curve stitching design being drawn line by line in each quadrant"
:class: indent
:height: 300px
```
:::

This design uses straight lines to make shapes that look curved and is sometimes sewn with thread or drawn on paper. Here are some examples of and variations on this design made with string, computers, pencils on paper, and even pencils glued together:

- [Making Patterns: Pushing the Envelope](https://www.ams.org/publicoutreach/curve-stitching)
- [Create Parabolic Curves Using Straight Lines](https://mathcraft.wonderhowto.com/how-to/create-parabolic-curves-using-straight-lines-0131301/)

::::::{for-you-to-do}
```{image} ../../../../img/icons/talk-with-your-partner.png
:alt: "Talk with Your Partner"
:class: imageRight
```

1. With your partner discuss how to make this design. Develop an *algorithm* that will generate the first quadrant of the design and then use *abstraction* to extend the design to the other quadrants.

2. Write a Snap! program to generate the design.

   :::{todo}
   Mary and Brian want to rewrite this page so that it's not using fixed coordinates but is "turtly." --MF, 9/7/18
   :::

   :::::{endnote}
   ::::{dropdown} Click for a hint about setting up the design.
   Below is a partial table of coordinates for the first quadrant of the design, showing which points on the y-axis are joined to which points on the x-axis.

   ```{image} ../../../../img/3-lists/Astrid_img/Q1.png
   :alt: "axes with first quadrant of design"
   :class: indent
   :height: 250px
   ```

   :::{div}
   :class: bjc-table bordered

   | From (y-axis) | To (x-axis) |
   | --- | --- |
   | (0, 150) | (0, 0) |
   | (0, 140) | (10, 0) |
   | (0, 130) | (20, 0) |
   | ... | ... |
   | (0, 20) | (130, 0) |
   | (0, 10) | (140, 0) |
   | (0, 0) | (150, 0) |
   :::

   :::{dropdown} Click for a suggestion about how to start in Snap!
   There are many possible approaches to this problem. One approach could use the `for` block:

   ```{image} ../../../../img/3-lists/Astrid_img/forBlock.png
   :alt: "for (i)=(0) to (15)"
   :class: indent
   :height: 80px
   ```
   :::
   ::::
   :::::
::::::

::::{if-time}
3. :::{comment}
   Some other day, remake this image with two colors and then say "...create a surrounding frame for your design in red." --MF, 9/7/18
   :::

   Using the same principles, create a surrounding frame for your design.

   ```{image} ../../../../img/3-lists/Astrid_img/AstridwithPerim.png
   :alt: "Curve stitching design with its perimeter frame"
   :class: indent
   :height: 200px
   ```

   :::{endnote}
   Both the original curve and the frame are made of four quarter-pictures.
   :::
::::

::::::{take-it-further}
:::::{div}
:class: list-upper-alpha

1. :::{comment}
   Same comment as above on #3. --MF, 9/7/18
   :::

   Add another copy of the design slanted at 45° as shown below.

   ```{image} ../../../../img/3-lists/Astrid_img/Astrid2.png
   :alt: "8 spiked curve stitching design"
   :class: indent
   :height: 200px
   ```

   ::::{endnote}
   :::{dropdown} Want a mathematical hint?
   You could use the Pythagorean Theorem:

   ```{image} ../../../../img/3-lists/Astrid_img/Pythagoras1.png
   :alt: "First quadrant triangle with hypotenuse 1 in a unit circle"
   :class: indent
   :height: 200px
   ```

   ```{image} ../../../../img/3-lists/Astrid_img/Pythagoras2.png
   :alt: "Application of Pythagorean Theorem to triangle with hypotenuse 1 using algebra to show that other sides are each square root(2)/2"
   :class: indent
   :height: 200px
   ```
   :::
   ::::

2. Here are some more variations that employ color and more complex geometric arrangements. Create these and your own variations in Snap!.\
   <img src="../../../../img/3-lists/Astrid_img/30-60Astrid.png" alt="Colored 12 spike curve stitching design" height="225"> <img src="../../../../img/3-lists/Astrid_img/ColoredAstrid.png" alt="Multi-colored 8 spike curve stitching design in a perimeter frame" height="225"> <img src="../../../../img/3-lists/Astrid_img/AstridVariation.png" alt="Constellation of curve stitching design" height="225">

3. Use what you know about creating animations in Snap! to produce an animation based on this design. To allow for dynamic movements such as rotations, you will need to devise a completely different way of creating your design than using fixed coordinates.

   ::::{endnote}
   :::{dropdown} Want to see an example?
   This animation explores the artistic concept of "[negative space](https://en.wikipedia.org/wiki/Negative_space)" by using a grid of rotating copies of the design. How would you revise your program to generate animations like this?

   ```{image} ../../../../img/3-lists/Astrid_img/Negative-Space.gif
   :alt: "A 6 by 4 grid of curve stitching designs rotating to reveal the negative space of the underlying background"
   :class: noshadow indent
   :height: 400px
   ```
   :::
   ::::
:::::
::::::
