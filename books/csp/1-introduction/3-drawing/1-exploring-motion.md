# Exploring Motion

::::{learn}
These are works by artists Josef Albers, Maya Hayuk, Vassily Kandinsky, Atta Kwami, Kazimir Malevich, Alma Thomas, and Theo van Doesburg. The styles are different, but all of them are based on polygons or circles.

<img src="../../../../img/1-introduction/Josef_Albers&#x27;s_painting_&#x27;Homage_to_the_Square&#x27;,_1965.jpg" alt="art by Josef Albers" height="130"> <img src="../../../../img/1-introduction/GraphicArt_img/MayaHayuk1.jpg" alt="art by Maya Hayuk" height="150"> <img src="../../../../img/1-introduction/kandinsky-several-circles.jpg" alt="art by Kandinsky" height="180"> <img src="../../../../img/1-introduction/GraphicArt_img/AttaKwami_bobbo.jpg" alt="art by Atta Kwami" height="150"> <img src="../../../../img/1-introduction/1024px-Suprematist_Composition_-_Kazimir_Malevich.jpg" alt="art by Malevich" height="180"> <img src="../../../../img/1-introduction/GraphicArt_img/alma-big.jpg" alt="Alma Thomas painting" height="150"> <img src="../../../../img/1-introduction/Theo_van_Doesburg_Composition_VII_(the_three_graces).jpg" alt="art by van Doesburg" height="130">

:::{dropdown} Click for art credits.
- Josef Albers, "Homage to the Square," 1965. More: [Albers Foundation](https://www.albersfoundation.org/art/highlights/study-for-homage-to-the-square-lone-light), [smarthistory.org](https://smarthistory.org/albers-homage-to-the-square/)
- Maya Hayuk, "Chemtrails Miami," 2013. More: [mayahayuk.com](http://mayahayuk.com/), [Wikipedia](https://en.wikipedia.org/wiki/Maya_Hayuk)
- Vassily Kandinsky, "Several Circles," 1926. More: [wassilykandinsky.net](https://www.wassilykandinsky.net/)
- Atta Kwami, "Bobbo," 2012. More: [attakwami.com](http://attakwami.com/)
- Kazimir Malevich, "Suprematist Composition," 1915. More: [kazimir-malevich.org](https://www.kazimir-malevich.org/), [Wikipedia](https://en.wikipedia.org/wiki/Kazimir_Malevich)
- Alma Thomas, "Untitled (Music Series)," 1978. Copyright Smithsonian American Art Museum. More: [wikiart.org](https://www.wikiart.org/en/alma-woodsey-thomas), [Wikipedia](https://www.georgiaencyclopedia.org/articles/arts-culture/alma-thomas-1891-1978)
- Theo van Doesburg, "Composition VII (the three graces)," 1917. More: [wikiart.org](https://www.wikiart.org/en/theo-van-doesburg), [Wikipedia](https://en.wikipedia.org/wiki/Theo_van_Doesburg)
:::

**In this lab,** you'll draw polygons so you can create your own art: <img src="../../../../img/1-introduction/polygon-row.png" alt="regular polygons" class="noshadow" width="20%">

**On this page,** you will explore the basics of drawing a shape in Snap! by using the `repeat` block to loop through the same code multiple times.
::::

::::::{for-you-to-do}
{ap-standard}`AAP-2.A, AAP-3.A part b`

1. ![Work with a Partner](../../../../img/icons/work-with-a-partner.png) ![Write Out Your Thoughts](../../../../img/icons/write-out-thoughts.png) Describe what this algorithm will make the sprite do:

   ```{image} ../../../../img/1-introduction/repeat-4(move-100-turn-right-90).png
   :alt: "repeat (4) (move (100), turn clockwise (90))"
   :class: indent
   ```

   :::{sidenote}
   An **algorithm** is a sequence of steps that are usually performed by a computer.
   :::

2. Log in to [Snap!](http://snap.berkeley.edu/run) and build that script to test your hypothesis.

   1. Click it, and watch what the sprite does.
   2. Click ![pen down](../../../../img/blocks/pen-down-full-size.png), and then click your script to run it again.

   :::{endnote}
   You can click `pen down` (or any block) in the palette on the left or in the scripting area to run it. If you click a block inside a script, the whole script runs.
   :::

3. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Analyze *why* that script does what it does.

4. ![Talk with Another Pair](../../../../img/icons/talk-with-another-pair-mini.png)Compare your work with another pair. If your script behaves differently from theirs, check both.

   :::::{take-note}
   **Using Visible Stepping**

   Snap! has a tool called **Visible Stepping** that allows you to control how quickly Snap! steps through the blocks of your code.

   - Click the Visible Stepping button (<img src="../../../../img/2-complexity/visible-stepping.png" alt="Visible Stepping button with two footprints" class="nopadtb">), and adjust the slider to control the stepping speed. When you run your code, the sprite will slowly execute each step of the code and highlight it in <span style="color: black; background-color:cyan">cyan</span>.

     ::::{endnote}
     :::{dropdown} Click for a video of adjusting the Visible Stepping slider.
     ![Animation that shows how to use Visible stepping in Snap!](../../../../img/1-introduction/visible-stepping.gif)
     :::
     ::::

   - You can slow the stepping to do only one step at a time and wait until you tell Snap! to go on to the next one. Move the slider all the way to the left, and then you can press the Run/Pause button (![pause button with play/pause icon](../../../../img/sys/play-pause-button.png)) to see what happens at each step of your code.

     ::::{endnote}
     :::{dropdown} Click for a video of single-stepping through code.
     ![Animation that shows how to use single-step Visible stepping in Snap!](../../../../img/1-introduction/single-stepping.gif)
     :::
     ::::

   Visible stepping can be useful as you read someone else's code because you can watch it at human speed instead of computer speed. It's also useful in debugging (fixing problems with) your own code when it's doing something wrong.
   :::::

5. ![Pair Programming Swap](../../../../img/icons/pair-programming-swap-mini.png) Switch who is sitting at the keyboard. Then experiment:

   :::{sidenote}
   You can put your sprite back in the center of the screen with ![go to x: (0) y: (0)](../../../../img/blocks/go-to-x-y-0-0.png) and you can reset the direction it's pointing with ![point in direction (90)](../../../../img/blocks/point-in-direction-90.png).
   :::

   1. Change 100 to 50 in the `move` block *of your script* by clicking on the 100 and typing 50. Then click the script again to run it with the new input value.

   2. Click the ![clear](../../../../img/blocks/clear-full-size.png) block in the green Pen palette.

   3. Change the number in the `turn` block and run the script again... and again... and again.

   4. `Clear` the stage again, and change the number in the ![repeat (4){}](../../../../img/1-introduction/repeat-4.png) block.

   5. Experiment with the input numbers in the `turn` and `repeat` blocks. Try to draw a triangle with equal sides.

   6. Use <span class="center">![set pen size to ()](../../../../img/blocks/set-pen-size-to-blank.png)</span> to set the pen size to something like 4 or 10 or 50. Then click your `repeat`, `move`, `turn` script again.

      :::{endnote}
      To change the pen size you must *click* the `set pen size` block to run it after you've entered the number you want.
      :::

   7. Use ![set pen color to 'magenta colored square'](../../../../img/blocks/set-pen-color-full-size.png) to experiment with the pen color.
::::::

:::{if-time}
6. Experiment: What leaves a trace?

   1. Move the sprite by dragging it to a new location. Does it leave a trace as you move it?
   2. Move the sprite by clicking on ![move (50) steps](../../../../img/1-introduction/move-50.png). Does it leave a trace as it moves?
   3. Does clicking ![go to x:(0) y:(0)](../../../../img/blocks/go-to-x-y-0-0.png) leave a trace?

7. ```{image} ../../../../img/1-introduction/sphere.png
   :alt: "sphere"
   :class: imageRight
   :height: 100px
   ```

   Make sure your other work has been saved, then [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/1-introduction/U1L3-Sphere.xml)\
   Experiment with the scripts and look inside them to figure out how they work. Could you change the sizes or colors to make it more interesting?
:::

{anchor}`vocab-1`

::::{vocab}
:size: full
:class: AP-only

**: Algorithm** and **Pseudocode**

{ap-standard}`AAP-2.A.1, AAP-2.A.2, AAP-2.A.3`

An **algorithm** is a sequence of steps that are usually performed by a computer. The algorithm doesn't have to be written in any particular programming language or even in a programming language at all; you can write your algorithm in English or any other human language. Some people call an algorithm written in human language **pseudocode**. Once you know the steps that the computer will take, you can code your algorithm in the programming language of your choice.

:::{endnote}
What's the purpose of "pseudocode"? Why write an algorithm vaguely in English when you could write it precisely in Snap!? If you were programming in a punctuation-heavy language, designing your program in pseudocode would help you focus on the important ideas instead of on details like quotation marks and semicolons. But pseudocode isn't as necessary with a language like Snap!, and pseudocode can make it easy for you to fall into wishful thinking about what the computer is capable of (such as writing "Pick tomorrow's winning lottery numbers" or "Here's the melody; write the harmony").
:::
::::

:::::{for-you-to-do}
8. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.A.1"

   Which of the following are examples of algorithms?

   :::{choice} Snap! code that adds two numbers together.
   :correct:

   This is an example of an algorithm, but it's not the only one on this list.
   :::

   :::{choice} Directions for how to get from one point to another on a map.
   :correct:

   This is an example of an algorithm, but it's not the only one on this list.
   :::

   :::{choice} A sequence of different moves you do in a video game.
   :correct:

   This is an example of an algorithm, but it's not the only one on this list.
   :::

   :::{choice} A recipe to bake a cake with precise measurements and instructions.
   :correct:

   This is an example of an algorithm, but it's not the only one on this list.
   :::
   ::::
:::::

:::{div}
:class: takeItTeaser

![Snap! art inspired by Malevich art](../../../../img/1-introduction/Malevich/malevich01.png) ![Snap! art inspired by Malevich art](../../../../img/1-introduction/Malevich/malevich02.png) ![Snap! art inspired by Malevich art](../../../../img/1-introduction/Malevich/malevich03.png) ![Snap! art inspired by Malevich art](../../../../img/1-introduction/Malevich/malevich04.png)
:::

:::::{take-it-further}
::::{div}
:class: list-upper-alpha

1. **Solid rectangles.** Make and run this script:

   ```{image} ../../../../img/1-introduction/flat.png
   :alt: "point in direction (45); set (flat line ends) to (True); set pen size to (20); pen down; move (150) steps"
   :class: indent
   ```

   The light blue `set` block is in the Sensing palette, where it looks like ![set (video capture) to ( )](../../../../img/1-introduction/vid-cap.png). Just click once in the hexagonal slot to get True (the green check box). If you're not sure what difference the "flat line ends" makes, try clicking the hexagonal slot again to run the script with that option False. And of course you can change all the numbers, or have your program pick random numbers.

2. **Color families.** Click the file menu icon and select "Libraries..." Then, find the "Colors and Crayons" library and click "Import."

   ```{image} ../../../../img/1-introduction/libs.png
   :alt: "Snap! file menu, highlighting \"Libraries...\""
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/color-lib.png
   :alt: "Import library dialog box with \"Colors and Crayons\" library highlighted"
   :class: indent
   :height: 350px
   ```

   In the Pen menu you'll find the `set pen to crayon` block. Computers can display billions of colors, but unless you have to match the paint on your wall very precisely, finding your way through all those colors may be more trouble than it's worth. The crayon library, just like a box of crayons, gives you a small set of vibrant colors, arranged in families. So if you want a lot of browns in your picture, you could pick a random number between 30 and 39.

   ```{image} ../../../../img/1-introduction/brown.png
   :alt: "Set pen to crayon block with menu of color families, selecting \"browns\" and showing submenu of ten brownish named colors, highlighting \"34 chestnut #954535\""
   :class: indent
   ```

3. ```{image} ../../../../img/1-introduction/1024px-Suprematist_Composition_-_Kazimir_Malevich.jpg
   :alt: "painting-by-Malevich"
   :class: imageRight
   :height: 180px
   ```

   At the right is a painting by Kazimir Malevich. Its elements are rectangles, either horizontal or at a 45-degree angle, plus or minus a few degrees. You can position rectangles randomly. Your picture doesn't have to look like his—you're the artist!

   :::{dialogue}
   <strong>Morgan:</strong> If we just put rectangles in randomly, the tiny square dots will often be covered by larger ones. Maybe we should do big ones first and smaller ones later.

   <strong>Omar:</strong> I know ours don't have to look like the original, but I really like that huge black horizontal rectangle. It gives the painting a structure, with a top part and a bottom part, even though it doesn't go all the way across. I want to make sure to have one like that.

   <strong>Jasmine:</strong> I bet we can use the idea of drawing really thick lines *without* using `flat line ends` and get interesting results:

   ```{image} ../../../../img/1-introduction/curl.png
   :alt: "curved horn shape made of overlapping circles in different colors"
   :class: indent
   ```
   :::

4. ```{image} ../../../../img/1-introduction/Theo_van_Doesburg_Composition_VII_(the_three_graces).jpg
   :alt: "art by van Doesburg"
   :class: imageRight
   :height: 130px
   ```

   At the right is a painting by Theo van Doesburg. It has some things in common with the Malevich picture, mainly the use of rectangles as the design elements. But there are no 45-degree rectangles; instead, the constraint is that rectangles may not overlap, so if you want to place a random rectangle in the picture, each end may have to be shortened to avoid collisions. You can use ![((brightness) at (myself)) = 0](../../../../img/1-introduction/blackp.png) to find out if the point behind the sprite's rotation center is black.
::::
:::::
