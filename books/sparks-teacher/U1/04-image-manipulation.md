# Lab 4: Image Manipulation

This lab teaches about pixels—what they are, how they make up an image on the screen, and how manipulating their red, green, and blue values can change an image. Students begin by watching a video demonstrating that a screen is indeed made up of tiny squares of red, green, and blue. They then view an image made up of large pixels at low resolution and increase the resolution (while shrinking the pixels) to see the pixels disappear as the image becomes more visible. Students then learn about lists and tables as they explore the RGB values of pixels in an image, explore the higher-order function `map` as they select a single color value from each pixel in an image, and explore several filters that apply a transformation to each pixel of an image.

## Pacing

This lab is designed for 2–4 class periods (**65–160 minutes**).

- [Daily Activity: Computing in the News](04-image-manipulation.md#da) 5–15 minutes each day
- [Activity 1: Picture of a Pixel](04-image-manipulation.md#a1): 10–20 minutes
- [Activity 2: Exploring RGB Colors](04-image-manipulation.md#a2): 10–20 minutes
- [Activity 3: Investigating and Storing Images](04-image-manipulation.md#a3): 15–40 minutes
- [Activity 4: Pixel `Map`per](04-image-manipulation.md#a4): 20–50 minutes

{anchor}`da`

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Picture of a Pixel.

- **Materials:** [Picture of a Pixel](course:sparks/u1/l4/picture-of-a-pixel) student page

  :::{sidenote}
  :size: big

  If your connection blocks YouTube, your students can watch the videos here:

  - [Zooming Into LCD Screen to View RGB Pixels](http://scratch.mit.edu/discuss/youtube/T9ryMOrwVZQ)
  - [Pixels Under The Microscope](http://scratch.mit.edu/discuss/youtube/UdWCUr1FDqU)
  :::

- **Prepare:**

  - We recommend projecting the Snap! project and doing the doing student-facing activity as a teacher-led demonstration.
  - If you aren't familiar with additive and subtractive color mixing, you might appreciate this article, which is included as optional reading for students at the end of the second activity: [What Is the Difference Between Additive and Subtractive Color Mixing?](https://www.color-meanings.com/additive-subtractive-color-mixing/)

- **Learning Goals:**

  - Learn that images are made up of pixels, which can be stored as lists of color values.
  - Learn that pixels are made up of varying levels of red, green, and blue elements.
  - Observe that images become more recognizable and detailed at higher resolutions.

- **Activity Plan:**

  - Students watch a video demonstrating that screens are made up of pixels. They then experiment in Snap! with photos at various resolutions. Show a mystery image at lowest resolution, gradually increase the resolution until students begin guessing the image, and keep track of the resolution at which students successfully guess the picture. Then repeat the process for another mystery image. (10–20 minutes)

- **Tips:**

  - There is a short video (about 20 seconds) included in the student-facing activity.
  - This activity was inspired by the [Snap! 5 Data Science video](https://youtu.be/6H8vK8Q5KeY?t=891) by Snap! creator, Jens Mönig.

- **Standards:**

  - **(CSTA 2017) 2-DA-07:** Represent data using multiple encoding schemes.
  - **MS-DAT-DC-21:** Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.

- **Solutions**: This activity is exploratory and doesn't require a student submission.

{anchor}`a2`

## Activity 2: Exploring RGB Colors.

- **Materials:** [Exploring RGB Colors](course:sparks/u1/l4/exploring-rgb-colors) student page

- **Prepare:**

  - If you haven't already, you may wish to review the optional reading at the end of the student-page: [What Is the Difference Between Additive and Subtractive Color Mixing?](https://www.color-meanings.com/additive-subtractive-color-mixing/)

- **Learning Goals:**

  - Learn that different colors can be created by adjusting RGB values.

- **Activity Plan (10–20 minutes):**

  - Students explore RGB colors by using several Snap! blocks:

    - ![RGB pixel, red: (85) green: (170) blue: (255)](../../../sparks/img/U1/lab04/rgb-pixel.png), which take three integers from 0 to 255 as input and reports a *list* of the those three color values.

    - ![draw pixel 'list input slot'](../../../sparks/img/U1/lab04/draw-pixel.png), which takes a list of RGB values (such as the output of `RGB pixel`) as input and draws a large model of a pixel with those values.

    - `paint color from pixel`, which takes two inputs, a list of RGB color values (such as the output of `RGB pixel`) and a resolution (selected from a dropdown menu), and paints a grid of pixels with those color values at the specified resolution. At higher resolutions, the pixels will blend into a single RGB color.

      ```{image} ../../../sparks/img/U1/lab04/paint-color-from-pixel-rgb-pixel.png
      :alt: "paint color from pixel (RGB pixel, red: (85) green: (170) blue: (255))"
      :class: indent
      ```

- **Standards:**

  - **(CSTA 2017) 2-DA-07:** Represent data using multiple encoding schemes.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-DAT-DC-21:** Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.

- :::{dropdown} **Solutions**
  This activity is exploratory and doesn't require a student submission. All the expressions that students build are displayed on the activity page.

  Example color values below:

  - purple example: 127, 0, 255
  - black: 0, 0, 0
  - turquoise (blue-green) example: 0, 175, 175
  - yellow example: 255, 255, 0
  - orange example: 255, 175, 0
  - gray example: 127, 127, 127
  - brown example: 130, 90, 0
  :::

{anchor}`a3`

## Activity 3: Investigating and Storing Images.

- **Materials:**

  :::{sidenote}
  :size: big

  We created [Google slides](https://docs.google.com/presentation/d/1trMqawwYxVIUzDWW5srWlkToRzVXoZXKjNBuCpYoxP4/edit#slide=id.p) for this activity, but they are not up to date with the current version of the lab.
  :::

  - [Investigating and Storing Images](course:sparks/u1/l4/investigating-and-storing-images) student page

- **Prepare:**

  - You may wish to teach this activity through the slide deck. Review them and decide. (Please note that the activity pages have been developed further since the slides were created.)

- **Learning Goals:**

  - Explore various Snap! costumes and their pixels.
  - Learn that images are stored as tables (lists of lists), in which each row is one pixel.
  - Use `item of` to select a single pixel from a list.
  - Understand a chain of functional results by discussing how the output of one function serves as the input to another function.

- **Activity Plan:**

  - Students learn about Snap! costumes and zoom in on an image of their choosing to see the RGB values of each pixel. (5–10 minutes)

  - Optionally, students may add their own image to the Snap! project. (5–10 minutes)

  - Students see how the pixels in images are stored as rows in a table, select a specific pixel from an image, and discuss how the output of one function becomes the input to another function. (10–20 minutes)

    :::{todo}
    For the future... The class watches the Domain and Range video. (5–10 minutes)
    :::

- **Tips:**

  - The "If There is Time" activity invites students to add their own images to the Snap! project either by taking a picture with a webcam or dragging an image file into the "Costumes" tab in Snap!. If your class (or any given student or group of students) has extra time, this can be a fun way to personalize the project and learn new Snap! features, but as with any "If There Is Time" extension, it's not necessary for understanding the learning goals of this page.
  - Troubleshooting: If students exploring the "If There Is Time..." activities aren't able to use their camera with Snap!, they may need to update their browser.

- **Standards:**

  - **(CSTA 2017) 2-DA-07:** Represent data using multiple encoding schemes.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-DAT-DC-23:** Use a computational tool to sort, filter, group, and summarize structured data.

- :::{dropdown} **Solutions**
  This activity is primarily exploratory and doesn't require a student submission. If you require that your students do the If There Is Time exercises of adding their own costumes to the project, you may opt to collect projects.

  - What does the `item of` block do?

    - The `item of` block takes a position number and a list as input, and it reports the item from the list that is at the specified position number.

  - What is the output of `pixels of my costume` that becomes the input to `item of`?

    - The output of `pixels of my costume` is a table of pixels (a list of lists of RGB color values).

  - Describe why the expression `item of (pixels of my costume)` reports what it does.

    - The `item of` block takes a position number and the `pixels of my costume` table as input, and it reports the row from the table at the specified position number (that is, the RGB color values for the specified pixel).
  :::

{anchor}`a4`

## Activity 4: Pixel `Map`per.

- **Materials:** [Pixel `Map`per](course:sparks/u1/l4/pixel-mapper) student page

- **Prepare:**

  - If you aren't familiar and comfortable with the higher-order function `map`, you may want to work through the activity on your own before supporting students through this activity. There is additional information about the `map` function in the section on "Higher-Order List Operations and Rings" in the [Snap! Reference Manual](https://snap.berkeley.edu/snap/help/SnapManual.pdf).

- **Learning Goals:**

  - Learn how to select a item out of a list and a single cell out of a table.
  - Use `map` to apply functions to every element in a list.
  - Read more complex expressions with nesting functions.
  - Explore several image filters that transform each pixel in an image.

- **Activity Plan:**

  - Student use functions to select a specific color value from a pixel. (5–10 minutes)
  - Students learn about the `map` higher-order function and use it to select only the red pixels from an image. (5–10 minutes)
  - Students explore several mystery filters that manipulate an image pixel by pixel (10–30 minutes)

- **Tips:**

  - There are several sets of optional, extension activities on this page:

    - The first "If There is Time" invites students to take a look at the code behind the `color from pixel` block. This code uses predicates and reporters, which aren't introduced until Unit 2. It's not recommended to teach this content now, but, being a fairly readable block of code, is offered as a preview of what is to come.
    - The second set of "If There is Time" prompt invites students to adjust the inputs to Mystery Filter #1 to achieve other goals.
    - The third "If There is Time" set asks a deeper question about multiplying zero by a percentage.
    - There is also a "Take It Further" prompt that invites students to create additional image filters of their own design.

- **Standards:**

  - **(CSTA 2017) 2-DA-07:** Represent data using multiple encoding schemes.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **MS-DAT-DC-23:** Use a computational tool to sort, filter, group, and summarize structured data.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.

- :::::{dropdown} **Solutions**
  - Now write a function that use item of to select just the green color value from the 85th pixel in the pixels of my costume table.

    ```{image} ../../../sparks/img/U1/lab04/item-2-item-85-pixels.png
    :alt: "item (2) of (item (85) of (pixels of my costume))"
    :class: indent
    ```

  - How would you change your code to report just the blue color value?

    ```{image} ../../../sparks/img/U1/lab04/item-3-item-85-pixels.png
    :alt: "item (3) of (item (85) of (pixels of my costume))"
    :class: indent
    ```

  - Compare the output of the `map` expression to the output of `pixels of costume`. *(and)*

    :::{div}
    :class: indent

    The `map` expression reports a list of only the red pixels from the `pixels of costume` table.
    :::

  - What does this `map` expression do?

    :::{div}
    :class: indent

    The `map` expression reports a list of only the selected color channel from the `pixels of costume` table.
    :::

  - Mystery Filter #1:

    ::::{div}
    :class: list-lower-roman

    1. If an area of the resulting image is black, what does that mean about the original color?

       :::{div}
       :class: indent

       The original color in that area had no red.
       :::

    2. What kinds of images would turn mostly or completely black with this filter?

       :::{div}
       :class: indent

       Images that have very little red in them will turn mostly black.
       :::
    ::::

  - (If There Is Time) How could you make a filter that showed only the green or only the blue values?

    :::{div}
    :class: indent

    Change the first input to the `color from pixel` block to green or blue, move the `color from pixel` block to the green or blue input slot of `RGB pixel`, and put a 0 in its place:\
    ![map (RGB pixel, red: (0) green: (color (green) from pixel ( )) blue: (0)) over (pixels of my costume)](../../../sparks/img/U1/lab04/mystery-filter-1-green.png) ![map (RGB pixel, red: (0) green: (0) blue: (color (blue) from pixel ( ))) over (pixels of my costume)](../../../sparks/img/U1/lab04/mystery-filter-1-blue.png)
    :::

  - (If There Is Time) How could you make a filter that *blocked* only the red, green, or blue values?

    :::{div}
    :class: indent

    Use the `color from pixel` block with the appropriate color value selected as the input for *all* slots in `RGB pixel` *except* the color that you wish to block, where you should put a 0.
    :::

  - Then drag the `RGB pixel` block out of the `paint color` block and into the `scale pixel` block, and click the new `scale pixel` expression. How does the `scale pixel` block change the values of the input pixel?

    :::{div}
    :class: indent

    ![scale red to (200%) green to (200%) blue to (200%) for pixel (RGB pixel, red: (128) green: (64) blue: (0)) reporting the list {256, 128, 0}](../../../sparks/img/U1/lab04/scale-RGB-pixel-reporting.png)

    The `scale pixel` block scales the values of the input pixel by the input percentages.
    :::

  - What do you think will happen if you drag the `scale pixel` expression into the `paint color` block and click it?

    :::{div}
    :class: indent

    ![paint color, RGB (scale red to (200%) green to (200%) blue to (200%) for pixel (RGB pixel, red: (128) green: (64) blue: (0)))](../../../sparks/img/U1/lab04/paint-color-scale-RGB-pixel.png)

    It paints an orange color on the stage.
    :::

  - Mystery Filter #2:

    ::::{div}
    :class: list-lower-roman

    1. Can you make the image even brighter?

       :::{div}
       :class: indent

       Yes, by significantly raising the percentage inputs (such as to 400%) to the `scale pixel` block.
       :::

    2. Can you make the image much darker?

       :::{div}
       :class: indent

       Yes, by significantly reducing the percentage inputs (such as to 50%) to the `scale pixel` block.
       :::

    3. What happens if you scale different colors to different percentages of their original values?

       :::{div}
       :class: indent

       Color channels with percentage values greater than 100% will be made brighter. Color channels with percentage values less than 100% will be made darker.
       :::
    ::::

  - The `scale up` block won't change black pixels. Why not?

    :::{div}
    :class: indent

    The RGB value of a black pixel is 0, 0, 0. Multiplying 0 by any percentage will not chance its value.
    :::
  :::::

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-DA-07: Represent data using multiple encoding schemes.** Data representations occur at multiple levels of abstraction, from the physical storage of bits to the arrangement of information into organized formats (e.g., tables). Students should represent the same data in multiple ways. For example, students could represent the same color using binary, RGB values, hex codes (low-level representations), as well as forms understandable by people, including words, symbols, and digital displays of the color (high-level representations).
- **MS-ALG-PS-01: Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.** Students should design and explain an algorithm that uses multiple variables with different data types (e.g., integers, string, Boolean) to solve a problem or express an idea. The algorithm should show how variables are created, updated, and used (e.g., tracking a score, storing a name, checking a true/false condition, responding to user input, calculating a result). Representations may be verbal, visual, physical, pseudocode, or block-based and should emphasize the logic and data changes rather than producing executable code.
- **MS-ALG-PS-03: Verify the accuracy of an algorithm for given inputs.** Students should test whether a given algorithm produces expected outputs for specific inputs by tracing steps or running the algorithm. For example, students could check whether a sorting algorithm correctly orders numbers or whether a set of instructions builds a shape as intended.
- **MS-PRO-PD-12: Use a procedure to structure code for clarity and reusability.** Students should use procedures to make code easier to read and reuse by grouping a set of steps under a clear, descriptive name and calling the procedure in one or more places in the program. Students should recognize an opportunity for a procedure (e.g., repeated or logically grouped steps), create the procedure, replace repeated code with procedure calls, and describe how this improves clarity and reusability (e.g., reduces duplication, makes updates easier, helps organize the program). Procedures may be teacher-provided, student-created, or developed from starter code.
- **MS-PRO-VD-16: Use variables of multiple data types to store, access, and manipulate data within a program.** Students should create programs that use variables of multiple data types (e.g., integers, strings, Booleans) to store, access, and change data during execution. Students should be able to update individual values, use selection to make decisions based on variable values, and use iteration to repeat a process over time (e.g., repeated input/updates, repeated calculations, repeated checks) without requiring collections. Students should perform basic manipulations such as incrementing and decrementing, accumulating a running total, tracking a maximum or minimum, counting occurrences, and transforming values (e.g., converting between types or combining text).
- **MS-PRO-RD-17: Analyze the roles of iteration, selection, variables, and procedures in a segment of code.** Students should demonstrate how a segment of code works. Tracing the execution of a code segment and the value of variables through sequences of code (e.g., step-by-step in order), iteration (e.g., repeated sections of code), selection, and procedures (e.g., separate modules of code) are appropriate.
- **MS-DAT-DC-21: Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.** Students should explain the difference between precision and granularity in data collection and evaluate how these choices affect data accuracy, storage requirements, and interpretation. Students should identify and explain situations in which higher precision or granularity might be more important. For example, students might compare tracking daily step counts (lower granularity, less storage) versus tracking steps every minute (higher granularity, more storage) or recording ages in years (lower precision) versus years and months (higher precision). Comparing medical monitoring data (requiring high precision and granularity for patient safety) with casual fitness tracking data (where lower precision and granularity are sufficient) is appropriate.
- **MS-DAT-DC-23: Use a computational tool to sort, filter, group, and summarize structured data.** Students should use a spreadsheet or other age-appropriate computational tool to apply basic operations such as sorting, filtering, grouping, and calculating simple summaries (e.g., counts, averages) on a structured dataset. Students can work with a pre-existing data set of a grade-level-appropriate size. Students should explain why they are using each operation and how it helps answer their data question (e.g., "I am filtering the data to show only results from 2023 so I can analyze recent trends," "I am grouping by product type and calculating total sales to find our best-selling category.")
- **MS-DAT-DI-25: Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.** Students should use spreadsheets or programming tools to identify relationships between different variables in a large dataset. Once a relationship is identified, it can be used to make a prediction. Students should critically analyze their predictions to see if they make sense for unknown conditions or input. Students should recognize that many artificial intelligence systems work by identifying relationships and making predictions.
:::
