# Koch Snowflake

:::{learn}
**On this page,** you will use recursion to draw the **Koch snowflake**.

```{image} ../../../../img/7-recursion/kochflake.gif
:alt: "Koch snowflake animation levels 1 to 6"
:class: indent noshadow
```
:::

:::{sidenote}
The *ch* in Koch is like *ch* in Bach, or the Spanish pronunciation of *x* in Mexico or Xavier, or the *j* in Alejandra, or like the Yiddish pronunciation of *ch* in chutzpah.
:::

The Koch snowflake consists of three copies of the **Koch curve**, arranged along the sides of a triangle:

```{image} ../../../../img/7-recursion/kochflake-triangle.jpg
:alt: "Koch snowflake with triangle inscribed"
:class: indent noshadow
```

Unlike `tree` and `triangle fractal`, this one does not return the sprite to the same place after each recursive call. It replaces a straight line with a bent line.

```{image} ../../../../img/7-recursion/kochflake-line.jpg
:alt: "one side of Koch snowflake"
:class: indent noshadow
```

The base case is just a line:

```{image} ../../../../img/7-recursion/snowflake-level1.jpg
:alt: "Koch snowflake level 1: just a straight line segment"
:class: indent noshadow
```

At each next level, the algorithm draws four copies of the previous level, each one third the length of the previous level, arranged this way. (The red shows a smaller version of the previous level.)

```{image} ../../../../img/7-recursion/snowflake-level2.jpg
:alt: "Koch snowflake level 2: segment broken with an equilateral triangle in the middle third."
:class: indent noshadow
```

:::{sidenote}
:size: big

The red color was added here to make the previous level more visible. Your version should be all one color for now. (You can experiment with color when you are finished.)
:::

```{image} ../../../../img/7-recursion/snowflake-level3.jpg
:alt: "Koch snowflake level 3: each segment broken with an equilateral triangle in the middle third."
:class: indent noshadow
```

```{image} ../../../../img/7-recursion/snowflake-level4.jpg
:alt: "Koch snowflake level 4: each segment broken with an equilateral triangle in the middle third."
:class: indent noshadow
```

```{image} ../../../../img/7-recursion/snowflake-level5.jpg
:alt: "Koch snowflake level 5: : each segment broken with an equilateral triangle in the middle third."
:class: indent noshadow
```

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U7L2-KochSnowflake"</span>![Start a New Project called U7L2-KochSnowflake](../../../../img/icons/new-project-called.png)
   :::

2. Complete this recursive procedure to draw one side of the Koch snowflake by filling in the blanks and adding additional blocks as needed.

   ```{image} ../../../../img/7-recursion/snowflake-code-with-more-blanks.png
   :alt: "Koch curve level:(level#) size:(size#){if( ){move (size) steps} else{Koch curve level:() size:(); turn counterclockwise(60) degrees; ......}}"
   :class: indent
   ```

3. When you get one side of the snowflake working, combine three of them to make the entire snowflake.

4. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Why does the {var}`size` in each recursive call have to be one third the size of the previous level? There are four copies; why not one fourth the size?
::::

:::{if-time}
5. These pictures are closely related to the Koch curve. See if you can generate pictures like these by changing the turning angles.

   ```{image} ../../../../img/7-recursion/koch-ish.png
   :alt: "Koch curve-like drawing 1"
   :class: indent
   ```

   ```{image} ../../../../img/7-recursion/koch-ish2.png
   :alt: "Koch curve-like drawing 2"
   :class: indent
   ```
:::
