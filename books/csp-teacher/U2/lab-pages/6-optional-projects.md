# Lab 6: Optional Projects

:::{todo}
Need to replace problem decomposition with modularity per AAP-3.B.2 and AAP-3.B.2. See vocab box on [3.2.4, Selecting Specific Data](course:csp/lists/contact-list/looking-up-data). (Appears on pages U2 future OP Diagonal Design (mandala); 3.1.4, brick wall; 2.OP.4, plurals 1; and TG for 2.2 and 2.OP) --MF, 4/9/19
:::

:::{todo}
## Pacing

The X lab pages could be split across X–X days (**X–X minutes**). Expected times to complete follow:

- X–X minutes (X–X class periods) on [Automated Fortune Teller](course:csp/complexity/optional-projects/magic8ball)
- X–X minutes (X–X class periods) on [Egyptian Motif](course:csp/complexity/optional-projects/egyptian-motif)
- X–X minutes (X–X class periods) on [Mastermind](course:csp/complexity/optional-projects/mastermind)
- X–X minutes (X–X class periods) on [Modeling Language: Plurals, Part 1](course:csp/complexity/optional-projects/plurals1)
- X–X minutes (X–X class periods) on [Modeling Language: Plurals, Part 2](course:csp/complexity/optional-projects/plurals2)
:::

:::{todo}
Expected times to complete each optional project follow, but these times will vary significantly depending on your students:

- 30-40 minutes (about 1 class period) on [Automated Fortune Teller](course:csp/complexity/optional-projects/magic8ball)
- 40-60 minutes (1-2 class periods) on [Egyptian Motif](course:csp/complexity/optional-projects/egyptian-motif)
- 40-60 minutes (1-2 class periods) on [Mastermind](course:csp/complexity/optional-projects/mastermind)
- 40-60 minutes (1-2 class periods) on [Modeling Language: Plurals, Part 1](course:csp/complexity/optional-projects/plurals1)
- 40-60 minutes (1-2 class periods) on [Modeling Language: Plurals, Part 2](course:csp/complexity/optional-projects/plurals2)
:::

## Lab Pages

- **Page 1: Automated Fortune Teller.**

  - **Learning Goals:**

    - Gain more experience in using the *list* data structure

  - **Tips:**

    - Students may become very creative by embellishing this project with their own choice of costumes and sounds.

- **Page 2: Egyptian Motif.**

  - **Learning Goals:**

    - Deepen understanding of a *variable* by using a slider to make a variable vary in real time.

  - **Tips:**

    - The context is one example of Islamic artistic design, which is often based in pure forms, rather than images of nature.
    - The project ties directly to Unit 1 Lab 3 where `pinwheel` and `rectangle` blocks were developed. It could be recommended to students with an interest in art or Islamic culture. You and your students may find *Visual Modeling with Logo* by James Clayson (MIT Press) an inspiring reference.

- **Page 3: Mastermind.**

  Like Tic-Tac-Toe, this is a yearlong project working toward a program that does a good job of guessing. This first step, though, just gives the basics of a user interface for two human players.

  - **Learning Goals:**

    - Use **parallelism** and **inter-sprite communication** to display each color, which is handled by a separate sprite. These are steps toward object-oriented programming, about which students who take the AP CS A will learn more next year.

  - **Tips:**

    - Developing an optimal (human) strategy for Mastermind is an interesting, nontrivial task, which students may enjoy, but it's *not* part of this lab, so feel free to ask students to do that on their own time.

- **Page 4: Modeling Language: Plurals, Part 1.**

  - **Learning Goals:**

    - Language processing has been one of the classic challenges and stunning successes of computer science. Forty years ago, the idea of a robot like Siri or Amazon Echo that could listen to someone speak, could recognize the words, and could respond usefully was complete science fiction. Computer scientists were certainly working to make it non-fiction, but nothing like it existed. Computers could not even make useful sense out of printed text, let alone spoken words. Today, we almost take tools like that for granted.
    - The reason for mentioning this is that even this small language processing task, though well within the students' capabilities, is challenging. Students analyze the relevant data (words) to find patterns; they subdivide the problem according to those patterns; they use “specialists” to solve specific parts of a problem; and they coordinate those specialized procedures into a solution to the task. The computer science involved is problem decomposition and abstraction.

  - **Tips:**

    - Students, even in high school, may have questions about what is the correct plural or correct way to spell it. Encourage them to check with each other, but also feel free to ask you. Or just ignore words that they're not yet sure about. One side benefit of this project is that it helps students notice how much they do know and take for granted, and how much work it is for a computer to do what humans do naturally! *Students may do this kind of activity in another language if they like. The Take It Further suggests one such investigation. It does not scaffold that investigation, but the reasoning and programming are nearly identical. Students might begin with the experiments and, once they know how the Snap! blocks work, skip to the language of their choice instead of doing English plurals.*

- **Page 5: Modeling Language: Plurals, Part 2.**

  - **Learning Goals:**

    - The following rule summaries are for your benefit. Don't teach them to students. The rules, themselves, are of no importance. The point of this project is for students to analyze the data they have to discover regularities in it the way computational linguists do, by making a model, seeing if it works, and fixing it if it does not. Here are some things the specialists must do:

      - **plural-h** needs to recognize words that end with ch and sh so that it can join es to those. To all other words (for example, ones that end with th) we just join s. To do this, **plural-h** must look at the next-to-last letter of the word.
      - **plural-y** also needs to look at the next-to-last letter, in this case to see if it is a vowel. To words like *day* and *boy* with vowels before the *y*, we just **join** *s*. For the others, like *spy* and *fly*, we remove the y and use **join** to replace it with an *i* and *es*.

  - **Tips:**

    - You can best contribute to their debugging of a specialist block they think they've finished just by asking if they have tried hard to find a word that it gets wrong.

- **Page 5: Modeling Language: Plurals, Part 2.**

  - **Learning Goals:**

    - The following rule summaries are for your benefit. Don't teach them to students. The rules, themselves, are of no importance. The point of this project is for students to analyze the data they have to discover regularities in it the way computational linguists do, by making a model, seeing if it works, and fixing it if it does not. Here are some things the specialists must do:

      - **plural-h** needs to recognize words that end with ch and sh so that it can join es to those. To all other words (for example, ones that end with th) we just join s. To do this, **plural-h** must look at the next-to-last letter of the word.
      - **plural-y** also needs to look at the next-to-last letter, in this case to see if it is a vowel. To words like *day* and *boy* with vowels before the *y*, we just **join** *s*. For the others, like *spy* and *fly*, we remove the y and use **join** to replace it with an *i* and *es*.

  - **Tips:**

    - You can best contribute to their debugging of a specialist block they think they've finished just by asking if they have tried hard to find a word that it gets wrong.

    - There are two Take It Further exercises, both on interesting subjects. The first one introduces recursion, and the second one introduces data-directed programming. The recursion one asks for a specialist to handle words that end with a space character. That's a rather artificial thing to want, because typically you make a list of words using `split ... by word` and that removes spaces. If students complain about that, you can agree but tell them to just do it anyway because it ends with a pleasant surprise.

      Data-directed programming means to put the knowledge about how to handle different cases, in this case the last letters of words, into a data structure rather than directly into a script. It's a very important form of abstraction in the real world.

      The data-directed programming exercise includes a bunch of repetitive data entry, for the key-value pairs. It's possible to save a lot of effort by duplicating the `list` block that makes one key-value pair, then in the copy, right-click the block inside the gray ring and select "relabel." That will let you choose a replacement block from a menu. You might want to teach that to any students who take on this exercise.

- **Page 6: Making a Kaleidoscope.**

  - **Learning Goals:**

    - Practice creating multiple sprites and using events to trigger activity across sprites.
    - Use arithmetic operators to control sprite movements on the Snap! stage.
    - Practice use of predicates and conditionals.

  - **Tips:**

    - There are multiple ways to get an inverse value, such as `(-1) × (mouse x)` or `(0) – (mouse x)` (or just `( ) – (mouse x)`). If students have difficulty determining which values to invert to get the desired effects, you might suggest they set the stage background to a grid by selecting the stage-button in the sprite corral in the lower right, selecting "Backgrounds..." from the Snap! File menu, and importing the "XY Grid." Students may also find it helpful to turn on the watchers for the `mouse x` and `mouse y` reporters.

      ```{image} ../../../../img/2-complexity/mouse-watchers.png
      :alt: "'mouse x' and 'mouse y' reporters in Sensing palette with the checkbox checked beside each one"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/mouse-watchers-on-stage.png
      :alt: "Image of the Snap! stage with x and y axes marked, two watchers on the stage labeled 'mouse x: 72' and 'mouse y: -34', and the mouse pointer showing in the lower right quadrant at the stage location (72, -34). The origin is labeled 'X:0,Y:0' and there are horizontal and vertical grid lines marking increments of 100. The point where the x-axis intersects the left side of the stage is labeled 'X:-240,Y:0' and the point where it intersects the right side is labeled 'X:240,Y:0'. The point where the y-axis intersects the top of the stage is labeled 'X:0,Y:180' and the point where it intersects the bottom is labeled 'X:0,Y:-180'."
      :class: indent
      ```

    - In [Unit 1 Lab 5 Page 1: Sprite Following the Mouse](course:csp/introduction/follow-the-leader/following-sprites), students used the `go to (mouse-pointer)` block to follow the mouse, and that is one way to code the first sprite here. But for the second, third, and fourth sprites that mirror the first, students will need to use `go to x: ( ) y: ( )`.

    - If students end up with a sprite that only draws for only a split second instead of the whole time the mouse is held down, check that they have unchecked the "draggable" box as described on the page.

  :::{todo}
  BRIAN, Do we need any of this commented out old stuff? --MF, 5/27/20
  :::

## Solutions

The [Unit 2 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-2-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).
