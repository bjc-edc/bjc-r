# Pixel `Map`per

:::{todo}
Consider adding an acitivity where they try to build a requested type of filter and/or a filter of their own design (if we don't have one already). --MF, 1/10/23
:::

:::{todo}
Other XML tasks for Mary: remove all opacity stuff. --MF, 8/25/21

In the future, we could have a histogram/pictograph showing how much red, green, and blue is in the image, building on 1.3. Thoughts? --MF, 8/26/21

Also/alternatively, we could do the frequency analysis stuff from the Jens's [Snap! 5 Data Science video](https://youtu.be/6H8vK8Q5KeY?t=891). --MF, 8/29/21

This page is super long!! Cut it up into multiple pages. --MF, 1/11/23
:::

:::{learn}
In this activity, you'll access data about the pixels, apply a function to every pixel in an image and use that same process to filter a image by manipulating each of its pixels.
:::

## Selecting a Single Color

You can use code to access information about one color of a pixel.

:::::{for-you-to-do}
1. If your project isn't open already, open your "Image Manipulation" project.

2. You've seen how to select one pixel from a table using `item of`...

   :::{div}
   :class: indent

   !['pixels of my costume' reporting a table with 3 columns and 5 visible rows. (There is a row count of 15,552 in the upper left corner; not all rows are visible). The first column includes values ranging from 111-118; the second column includes values ranging from 111-117; the third column includes values ranging from 112-122.](../../../../sparks/img/U1/lab04/pixels-of-costume-reporting.png) ![item (1) of (pixels of my costume) reporting {220, 220, 228}](../../../../sparks/img/U1/lab04/item1-of-pixels.png)
   :::

   Now write a function that uses `item of` to select just the green color value from the 85{sup}`th` pixel in the `pixels of my costume` table.

   ::::{endnote}
   :::{dropdown} Click for a hint.
   Imagine you had a list of RGB color values, such as <img src="../../../../sparks/img/U1/lab04/list-111-111-112.png" alt="list (111) (111) (112)" class="nopadtb">. Consider: How could you use `item of` to select the green value? Then, recall that `item (85) of (pixels of my costume)` reports a list of RGB color values for the 85{sup}`th` pixel of the current costume.
   :::
   ::::

3. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) How would you change your code to report just the blue color value?
:::::

The ![color () from pixel 'list input slot'](../../../../sparks/img/U1/lab04/color-from-pixel.png) block makes this job easier. Instead of having two `item of` blocks (which can be confusing), this block takes a color name and a pixel as input and it applies `item of` (with the correct input number) to the input pixel.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Abstraction**

Hiding the details of *how* `color from pixel` selects the correct RGB value from a pixel (so you don't have to see the extra `item of` block) is a form of **abstraction**.
:::

:::{for-you-to-do}
4. Click the following expression, then change the input color to "blue", and click it again. The outputs should be the same as you found before for the 85{sup}`th` pixel.

   ```{image} ../../../../sparks/img/U1/lab04/color-green-from-pixel-item-of.png
   :alt: "color 'green' from pixel (item (85) of (pixels of my costume)"
   :class: indent
   ```
:::

:::{if-time}
:open:

5. The `color from pixel` block uses the `item of` block to select the right item. To see how it works, right-click `color from pixel`, and select "edit…".{anchor}`map`
:::

:::{todo}
I want to use the `draw pixel` block as a one-pixel segue into mapping channel edits over an image. --MF, 8/27/21
:::

## `Map`ping over a List

You can use ![map 'reporter input slot' over 'list input slot'](../../../../img/blocks/map.png) to apply any block that works on one list item to every item in a list.

:::::::{for-you-to-do}
6. Click the following expression, which uses `map` to apply `color from pixel` to every pixel in the `pixels of costume` list.

   ```{image} ../../../../sparks/img/U1/lab04/image-manipulation-map-expression.png
   :alt: "map (color ('red') from pixel 'list input slot') over (pixels of my costume))"
   :class: indent
   ```

7. Compare the output of the `map` expression to the output of `pixels of costume`.

8. Change the input color in the `color from pixel` block, and compare to `pixels of costume` again.

9. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)What does this `map` expression do?

   ::::::{endnote}
   :::::{dropdown} Click for a description of what the `map` expression does.
   Since ![color (red) from pixel 'list input slot'](../../../../sparks/img/U1/lab04/color-red-from-pixel.png) reports a single color value from the input pixel (in this case, the red value), the expression ![map (color ('red') from pixel 'list input slot') over (pixels of my costume))](../../../../sparks/img/U1/lab04/image-manipulation-map-expression.png) reports a single color value *from each pixel* in the `pixels of costume` list (in this case, the red value of each pixel).

   ::::{dropdown} Click for an example of what the `map` expression reports.
   For example, with "red" as the input to `color from pixel`, the `map` expression reports a list of only the red values of all the costume's pixels:

   :::{div}
   :class: borderless-table two-col center

   **Result of `pixels of costume`**

   **Result of `map`ping `color (red) from pixel` over `pixels of costume`**

   ![table with 4 columns and 8 rows showing, though there is a row count of 13,824 in the upper left corner (not all rows are visible). The first column includes values ranging from 142-145; the second column includes values ranging from 165-168; the third column includes values ranging from 197-200.](../../../../sparks/img/U1/lab04/image-manipulation-table.png)

   ![list with 8 items showing, though there is an item count of 13,824 in the upper left corner (not all items are visible). The values of the list items range from 142-145.](../../../../sparks/img/U1/lab04/image-manipulation-table-single-column.png)
   :::
   ::::
   :::::
   ::::::
:::::::

{anchor}`vocab-2`

:::::{vocab}
:size: full

\: **Higher-Order Function**

`Map` is a **higher-order function**. That just means that it's a function that takes a function (in this case, `color from pixel`) as input.

::::{endnote}
This `map` expression

```{image} ../../../../sparks/img/U1/lab04/image-manipulation-map-expression.png
:alt: "map (color ('red') from pixel 'list input slot') over (pixels of my costume))"
:class: indent
```

takes two inputs:

1. The *function* `color from pixel`: ![color (red) from pixel 'list input slot'](../../../../sparks/img/U1/lab04/color-red-from-pixel.png)

2. The *list* that is the output of the function ![pixels of my costume](../../../../sparks/img/U1/lab04/pixels-of-costume.png) (Click for a reminder of the output.)

   :::{dropdown} (Click for a reminder of the output.)
   ```{image} ../../../../sparks/img/U1/lab04/pixels-of-costume-reporting.png
   :alt: "'pixels of my costume' reporting a table with 3 columns and 5 visible rows. (There is a row count of 15,552 in the upper left corner; not all rows are visible). The first column includes values ranging from 111-118; the second column includes values ranging from 111-117; the third column includes values ranging from 112-122."
   :class: indent
   ```
   :::

You can tell the difference between the second input slot to ![map 'reporter input slot' over 'list input slot'](../../../../img/blocks/map.png), which takes the *output* of a function (like most inputs do), and the first input slot, which takes a *whole function itself* (not its output), because the first input slot has a gray ring around it. The gray ring tells you that the `map` function is expecting a function (not the output of a function) as input.

```{image} ../../../../sparks/img/U1/lab04/gray-ring.png
:alt: "gray ring"
:class: indent
```

`Map` takes a function as input so it can apply that function to each item in the list. The empty input slot in the function (in this case, the pixel) is where each item from the list (in this case, the list of pixels) goes every time the function is applied.
::::
:::::

:::{todo}
Maybe give them a FYTD with a few `map` examples to predict and then try out in Snap! before going on... --MF, 10/15/21
:::

:::{todo}

---

Consider a page break here. --MF, 9/13/21

---
:::

## Playing with Filters

:::{todo}
I dropped what had been the second filter here because I found it both too confusing and redundant with the first; I propose we leave that out. --MF, 9/13/21
:::

:::::{for-you-to-do}
10. Mystery Filter #1:

    1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) What will the following `map` expression report?

       ```{image} ../../../../sparks/img/U1/lab04/filter-1-map-expression.png
       :alt: "map (RGB pixel, red: (color (red) from pixel 'empty list input slot') green: (0) blue: (0)) over (pixels of costume)"
       :class: indent
       ```

    2. After making your prediction, click the expression to see what is reported. If it isn't what you expected, talk through why this is the result.

    3. Run the "Mystery Filter #1." If it's not using your favorite costume, you can change the costume in the `use costume` dropdown menu.

       ```{image} ../../../../sparks/img/U1/lab04/image-manipulation-filter-1.png
       :alt: "use costume (parrots) with pixel filter ((map (RGB pixel, red: (color (red) from pixel 'empty list input slot') green: (0) blue: (0)) over (pixels of costume)))"
       :class: indent
       ```

    4. What does Mystery Filter #1 do?

       ::::{endnote}
       :::{todo}
       Image needs to be updated. --MF, 9/13/21
       :::

       :::{dropdown} Click for a description of what Mystery Filter #1 does.
       Mystery Filter #1 creates a new costume which contains only the red pixels from the original costume by setting the green and blue to zero. Mouse over the result to verify that there are no pixels with any green or blue in them.

       ```{image} ../../../../sparks/img/U1/lab04/camera-pamela-red.png
       :alt: "image of Snap! stage with and all-red photo of a person making a silly face. In the upper left corner there is an 8 by 8 grid of squares of various shades of red representing a zoomed in portion of the red photo. Below the grid are two lines of text: 'RGB:164,0,0,255' and 'XY: 95,35'"
       :class: indent
       ```
       :::
       ::::

    5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)

       :::{div}
       :class: list-lower-roman

       1. If an area of the resulting image is black, what does that mean about the original color?
       2. What kinds of images would turn mostly or completely black with this filter?
       :::
:::::

:::{if-time}
:open:

11. How could you make a filter that showed only the green or only the blue values?
12. How could you make a filter that *blocked* only the red, green, or blue values?
:::

:::::{for-you-to-do}
13. Explore the ![scale red to (200) % green to (200) % blue to (200) % for pixel 'list input slot'](../../../../sparks/img/U1/lab04/scale.png) block.

    1. Click the following instruction to paint a brown color on the stage.

       ```{image} ../../../../sparks/img/U1/lab04/paint-color-rgb.png
       :alt: "paint color, RGB: (RGB pixel, red: (128) green: (64) blue: (0))"
       :class: indent
       ```

    2. Then drag the `RGB pixel` block out of the `paint color` block and into the `scale pixel` block, and click the new `scale pixel` expression.![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)How does the `scale pixel` block change the values of the input pixel?

    3. Predict: What do you think will happen if you drag the `scale pixel` expression into the `paint color` block and click it? Try it.

14. Mystery Filter #2:

    1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) What do you think the following `map` expression will to the pixels from the costume?

       ```{image} ../../../../sparks/img/U1/lab04/filter-2-map-expression.png
       :alt: "map (scale red to (200) % green to (200) % blue to (200) % for pixel 'list input slot') over (pixels of costume)"
       :class: indent
       ```

    2. After making your prediction, click the expression. If the output isn't what you expected, discuss the result.

    3. Run the "Mystery Filter #2." (You can change the costume if you like.)

       ```{image} ../../../../sparks/img/U1/lab04/image-manipulation-filter-2.png
       :alt: "use costume (parrots) with pixel filter ((map (scale red to (200) % green to (200) % blue to (200) % for pixel 'list input slot') over (pixels of costume)))"
       :class: indent
       ```

    4. What does Mystery Filter #2 do?

       ::::{endnote}
       :::{dropdown} Click for a description of what Mystery Filter #2 does.
       Mystery Filter #2 brightens the whole image by increasing the red, green, and blue values each to 200% (twice) their original value. This brings them closer to white: 255, 255, 255 (unless they started at 0).
       :::
       ::::

    5. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)

       :::{div}
       :class: list-lower-roman

       1. Can you make the image even brighter?
       2. Can you make the image much darker?
       3. What happens if you scale different colors to different percentages of their original values?
       :::
:::::

:::{if-time}
:open:

15. The `scale up` block won't change black pixels. Why not?
:::

::::{take-it-further}
:open:

:::{div}
:class: list-upper-alpha

1. Try building an image filter of your own.
:::
::::

::::{todo}
Cut for now. Maybe build into an extension activity... --MF, 9/13/21

:::{for-you-to-do}
16. Click the script under the "Filter #4: Posterize" comment, changing the costume first as desired.

    ```{image} ../../../../sparks/img/U1/lab04/image-manipulation-filter-4.png
    :class: indent
    ```

17. Filter #4 (posterization) simplifies the colors in an image. If a pixel's red is greater than the red cutoff, then it's rounded up to 255, otherwise it's rounded down to 0. The same happens for the green and blue cutoffs. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)

    - What happens when you change the red cutoff? Does it become more or less red?
    - What about if you set a cutoff all the way up to 255? Or all the way down to 0?
:::
::::

:::{learn}
In this activity, you learned how to select a single pixel out of an image or and a single color value out of a pixel, how to apply a function to every element of a list using `map`, and used `map` to explore several filters that transformed each pixel in the image.
:::
