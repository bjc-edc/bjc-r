# Lab 1: Song Player

After Unit 1 introduced programming in the functional style (using procedures that report values rather than change variables' values, and using procedures themselves as data), Unit 2 introduces imperative programming (using procedures that produce effects—sounds, movement on the Stage, and other changes to the state of the program). Lab 1 uses the sequential nature of music as a context for learning about iteration (repetition), visible stepping (a Snap! debugging tool), creating command blocks (blocks with effects), exploring the command versions of blocks of which students have already used reporter versions: `if else` and `ask and wait` (and its pair `answer`), and list traversal. Along the way, students review use of the higher order function `map` and gain informal experience with the abstract data type, {var}`♪` (pronounced "note"), which contains both a pitch and a beat for any note in a song.

:::{endnote}
This curriculum focuses on giving students an engaging, strong foundation in programming without formalizing all ideas presented. Students don't need to learn this, but teachers may find it useful to know that an **abstract data type (ADT)** is a custom data type that's meaningful within a program.

An ADT is not built into the language (like common data types such as "number", "text", or "list"); the programmer develops it as they code. An abstract data type may include a constructor (such as ![♪ pitch: () beats: ()](../../../sparks/img/U2/lab01/note-pitch-beats.png)), which constructs one instance of the data structure, and one or more selectors (such as ![pitch from ♪](../../../sparks/img/U2/lab01/pitch.png) and ![beats from ♪](../../../sparks/img/U2/lab01/beats.png)), which each select one piece of the data structure. The constructor and selector(s) together implement the abstract data type.

You can learn more about the ADT used in this project in [Activity 9: `Map`ping over Pitches and Beats](course:sparks/u2/l1/pitch-beat) in the box labeled "How does the `play song with pitches and beats` block work?"
:::

This lab can be presented without *any* formal teaching. Students can work directly from the activity pages with the teacher walking around asking and answering questions. If you choose to bring the class together to present or discuss some idea, consider waiting until after students have gained some hands on experience and perhaps even constructively struggled with the concept first.

:::{div}
:class: btn btn-primary

[Submit End-of-Lab or General Feedback](http://bjc.link/msfeedback)
:::

## Pacing

This lab is designed for 3–10 class periods (**125–440 minutes**).

- [Daily Activity: Computing in the News](01-song-player.md#da) 5–15 minutes each day
- [Activity 1: Playing Notes](01-song-player.md#a1): 10–20 minutes
- [Activity 2: Visualizing Loops](01-song-player.md#a2): 10–20 minutes
- [Activity 3: Programming Styles](01-song-player.md#a3): 15–40 minutes
- [Activity 4: Mystery Song Game](01-song-player.md#a4): 10–50 minutes
- [Activity 5: Beat Repeat](01-song-player.md#a5): 20–40 minutes
- [Activity 6: Storing Songs](01-song-player.md#a6): 10–30 minutes
- [Activity 7: Song `Map`per](01-song-player.md#a7): 10–50 minutes
- [Activity 8: Songs with Pitches *and* Beats](01-song-player.md#a8): 10–50 minutes
- (Optional) [Activity 9: `Map`ping over Pitches and Beats](01-song-player.md#a9): 15–60 minutes

{anchor}`da`

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Playing Notes.

- **Materials:** [Playing Notes](course:sparks/u2/l1/playing-notes) student page

- **Prepare:**

  - Students will need headphones or speakers for this lab. If you have both options available, consider the pros and cons for your classroom of sharing creations (speakers) vs. a quieter classroom (headphones).

- **Learning Goals:**

  - Play a musical note using a command blocks.
  - Play a song by sequencing several command blocks together.
  - Gain informal experience with iteration.

- **Activity Plan:**

  - Students explore a variety of sound blocks and use them to create a simple song. They are offered the opportunity to explore iteration by using the `repeat` block before it's formally introduced. (10-20 minutes)

- **Tips:**

  - You may wish to reserve time for students to present their songs to small groups or the class.

- **Standards:**

  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.

- **Solutions:** The example songs on the student activity page serve as model submissions.

{anchor}`a2`

## Activity 2: Visualizing Loops.

- **Materials:** [Visualizing Loops](course:sparks/u2/l1/visualizing-loops) student page

- **Prepare:**

  - Before students begin working on this page, you may wish to project the [Für Elise Example Song](snap:sparks/prog/U2/lab01/sample-song-player-fur-elise.xml) and play it with Visible Stepping turned on (<img src="../../../img/2-complexity/visible-stepping.png" alt="Visible Stepping button with two footprints" class="nopadtb">) to offer students a visual preview of this Snap! feature as well as of nesting loops.

- **Learning Goals:**

  - Use the Snap! debugging tool Visible Stepping.
  - Use and nest loops to control the sequence of commands.

- **Activity Plan:**

  - Using Visible Stepping: Students explore and discuss Snap!'s Visible Stepping tool and try it out with their own Snap! song project. (5-10 minutes)
  - Looping Your Song: Students use the `repeat` and `forever` blocks to loop one or more pieces of their song and even explore nesting one `repeat` block inside another like the example provided on the activity page. (5-10 minutes)

- **Tips:**

  - When learning the `forever` block, there is always a chance that some student will struggle to stop the loop. As the text on the student activity page describes, they can either click the red stop sign (![red stop button](../../../img/1-introduction/stop_button.png)) to stop all scripts or click the script that is running to stop it.

- **Standards:**

  - **(CSTA 2017) 2-AP-12:** Design and iteratively develop programs that combine control structures, including nested loops and compound conditionals.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.

- **Solutions:** The example song on the student activity page serves as a model submission.

{anchor}`a3`

## Activity 3: Programming Styles.

- **Materials:** [Programming Styles](course:sparks/u2/l1/programming-styles) student page

- **Prepare:**

  - This is the primary page where students learn the difference between functional and imperative programming. If the distinction is still unclear to you, review the student-facing activity page before offering it to students.

- **Learning Goals:**

  - Understand the difference between reporters and commands in Snap!.
  - Understand the difference between functional and imperative programming styles.
  - Create a command block.

- **Activity Plan:**

  - Commands Versus Reporters: Students learn about functional programming, which uses primarily reporters, and imperative programming, which uses commands. (5-10 minutes)
  - Creating a Command Block: Mirroring their first experience creating a reporter block in [Unit 1 Lab 2 Activity 2: Refining the Story](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L2/02-refining-the-story.html?topic=sparks%2F1-functions-data.topic&course=middle-school.html), students create their first command block, `mystery song`, which hides the code for a song so the user can guess what it is. (10-20 minutes)
  - Optionally, students can create additional command blocks with different mystery songs. This activity can serve as differentiation either for students moving through the material more quickly or for those in need of extra practice. (5-10 minutes, if used)

- **Tips:**

  - You may wish to wrap up class with either or both:

    - A brief review discussion of the three types of blocks presented on this page: reporters, predicates (a special type of reporter), and commands
    - An opportunity for several students to play their mystery song for the class to guess

- **Standards:**

  - **(Partial coverage) MS-ALG-PS-04:** Justify whether a problem is best solved using procedural instructions, rule-based logic, data-driven methods, or a combination of these approaches.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.

- **Solutions:** No example solution is necessary. Students should create a `mystery song` block that plays a song when run.

{anchor}`a4`

## Activity 4: Mystery Song Game.

- **Materials:** [Mystery Song Game](course:sparks/u2/l1/mystery-song-game) student page

- **Prepare:**

  - You may wish to review the hidden text before exercise 1 on the student activity page about the difference between the reporter `if then else` and the command `if else` and about the difference between the reporter `ask` and the built-in pair `ask` and `wait and answer`.

- **Learning Goals:**

  - Use a conditional together with a predicate to test whether the user's answer is correct.

- **Activity Plan:**

  - Students read about the reporter versions of the `if` and `ask` blocks and then learn about the command versions of these blocks. They create a script to play a mystery song, accept a guess from the user, and confirm whether the user's guess is correct. (10-20 minutes)
  - Optionally, students can add additional `if else` blocks to offer users credit for alternative spellings. This is a good differentiation task for students moving through the material more quickly. (5-10 minutes, if used)
  - Optionally, students can take on a more challenging exercise: randomly choosing which mystery song to play. This is minimal guidance provided for this exercise, and it is suggested for a more intrepid programmer. (10-20 minutes, if used)

- **Tips:**

  - You may wish to wrap up class with either or both:

    - A brief review discussion of the new blocks: `if else` and the pair `ask` and `wait and answer`
    - An opportunity for several students to play their mystery song for the class to guess

  - You may wish to end class with a review discussion of the new command blocks.

- **Standards:**

  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

- :::{dropdown} Solutions
  - The following example solution is hidden behind a series of links on the student-facing activity page:

    ```{image} ../../../sparks/img/U2/lab01/ask-if-example.png
    :alt: "rest for (0.5) beats; ask (What was that song?) and wait; if (answer = Twinkle Twinkle Little Star) {say (Correct!) for (2) secs} else {say (Try again!) for (2) secs}"
    :class: indent
    ```
  :::

  :::{todo}
  In the future, we should include a sample solution to the TIF too. --MF, 2/28/22
  :::

{anchor}`a5`

## Activity 5: Beat Repeat.

- **Materials:** [Beat Repeat](course:sparks/u2/l1/beat-repeat) student page

- **Prepare:**

  - If you are not fluent with the `for each` block, you may wish to review (and perhaps even work through) this page before introducing it to students.

- **Learning Goals:**

  - Use the `for each` block to traverse a list.
  - Create a block to generalize the list traversal code.

- **Activity Plan:**

  - Using `For Each` to Traverse a List: Students learn about list traversal using `for each` and create a script to traverse a list of pitches and play each pitch in the song. (10-20 minutes)
  - Using `For Each` to Play *Any* List of Pitches: Students generalize their script to accept any list of pitches as input and play each pitch in the song. They then create program documentation for their new block. (10-20 minutes)

- **Tips:**

  - This page includes a number of short animations that demonstrate building the script with `for each`. Alternatively, you could demonstrate this for the class.

- **Standards:**

  - **(CSTA 2017) 2-AP-14:** Create procedures with parameters to organize code and make it easier to reuse.
  - **(CSTA 2017) 2-AP-19:** Document programs in order to make them easier to follow, test, and debug.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-PD-13:** Use reference documentation in program development.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.

  :::{todo}
  Need a pic of the play song block definition with the hat block attached. (That also needs to be added to all the example projects after this page.) --MF, 2/28/22
  :::

{anchor}`a6`

## Activity 6: Storing Songs.

- **Materials:** [Storing Songs](course:sparks/u2/l1/storing-songs) student page

- **Prepare:**

  - Consider (or investigate) how well your students remember the concept of a local variable and whether additional review (behind what is included on this page) would support a deeper understanding of the distinction between local and global variables.

- **Learning Goals:**

  - Create a global variable, and use it to store a list.
  - Use Snap! *watchers* to view or hide the contents of a global variable.

- **Activity Plan:**

  - Students review the concept of a variable first introduced in Unit 1 Lab 2 (in [Activity 3: Creating and Editing Blocks](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L2/03-creating-editing-blocks.html?topic=sparks%2F1-functions-data.topic&course=middle-school.html)) with local variables, learn to use a *global* variable to store data that must be accessible anywhere in their program, and to show or hide the Snap! variable watcher on the Snap! stage. (10–20 minutes)
  - Optionally, students can use multiple variables to store pieces of a song and play them various times to create a more complex piece of music. (5-10 minutes, if used)

- **Tips:**

  - Again, you may wish to offer time for students to share their creations in small groups or with the whole class.

- **Standards:**

  - **(CSTA 2017) 2-AP-11:** Create clearly named variables that represent different data types and perform operations on their values.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.

- **Solutions:** The images on this activity page serve as example solutions.

{anchor}`a7`

## Activity 7: Song `Map`per.

- **Materials:** [Song `Map`per](course:sparks/u2/l1/song-mapper) student page

- **Prepare:**

  - Understanding the topics in Activities 7 and 8 are critical to using the optional activity, Activity 9: `Map`ping over Pitches and Beats. As students work through this current activity, be mindful of whether you feel they are developing sufficient understanding to undertake more advanced content in that upcoming activity.

- **Learning Goals:**

  - Use the higher order function `map` to shift the pitches in a song and create more complex music.

- **Activity Plan:**

  - Students explore several examples of using `map` to transpose a list of pitches by changing the shift value, adding additional `play song` blocks, and/or changing the original pitches to create a new melody. (10-20 minutes)
  - Optionally, students can use the `map` block with one of the songs they've already created, add additional variables to their project, and/or explore with other mathematical functions to the `map` block (5–30 minutes, if used)

- **Tips:**

  - This may be a particularly fun activity for sharing student work. Students may even share suggestions and co-create a song remix as a group.

- **Standards:**

  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

- **Solutions:** The example songs on the student activity page serve as model submissions.

{anchor}`a8`

## Activity 8: Songs with Pitches *and* Beats.

- **Materials:** [Songs with Pitches *and* Beats](course:sparks/u2/l1/pitch-beat) student page

- **Prepare:**

  - Understanding the topics in Activities 7 and 8 are critical to using the optional activity, Activity 9: `Map`ping over Pitches and Beats. As students work through this current activity, be mindful of whether you feel they are developing sufficient understanding to undertake more advanced content in that upcoming activity.
  - Before students begin this activity, may find it helpful to read the text before the exercises on this page, particularly the text hidden behind several levels of links just before exercise 1 found by clicking "How does the `play song with pitches and beats` block work?".

- **Learning Goals:**

  - Store a table (list of lists) in a global variable.

- **Activity Plan:**

  - Students learn how to store both the pitch and beat data for a song by using a table. A table is a list of lists, and each item in this table is note, which consists of a list containing its pitch value and beat length. They create a new global variable for their table and use the `♪ pitch beats` block to construct each row in the table. You may opt to discuss the content hidden behind the "How does the `play song with pitches and beats` block work?" link. (10-40 minutes)
  - Optionally, students can create an additional global variable to store a second song with both pitch and beat data. (5-10 minutes, if used)

- **Tips:**

  - The optional creation of an additional song offered at the end of the student activity page is a good differentiation activity both/either for students moving more quickly through the materials and for those who need extra practice with the ideas of the page.

- **Standards:**

  - **(CSTA 2017) 2-AP-11:** Create clearly named variables that represent different data types and perform operations on their values.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

- **Solutions:** The images on this activity page serve as an example solution.

{anchor}`a9`

## Activity 9: `Map`ping over Pitches and Beats.

- **Materials:** [`Map`ping over Pitches and Beats](course:sparks/u2/l1/map-pitch-beat) student page

- **Prepare:**

  - This is the most challenging activity in the lab, and so it is optional; but it is also a natural extension of the activities so far. If your students are interested and prepared enough for tougher activity, read through this page before offering it to students so you are prepared to support them as they work through it.

- **Learning Goals:**

  - Use the higher order function `map` to shift the pitches in a song stored as a table with both pitch and beat information about each note.
  - Use an abstract data type (the `♪ pitch beats` constructor and the `pitch from ♪` and `beats from ♪` selectors) to create the input function for the `map` block.

- **Activity Plan:**

  - Students first read a detailed passage describing code for mapping over a table of song data. (5-10 minutes)
  - They then reread and discuss the passage with a partner (5-10 minutes) before building their own version and using it to create a more complex song with the same musical sequence repeated a different pitches. (5-10 minutes)
  - Optionally, students who may be skeptical that this complex process is necessary are invited to investigate their own approach, and students are invited to try adjusting the beats instead of only the pitches in their song. (5-30 minutes)

- **Tips:**

  - After students complete the activity page, consider doing one or more of the following:

    - Discussing how this map function works (reviewing the ideas presenting in the pre-exercise reading) to check for and improve student understanding (perhaps having several students explain it in their own words would be valuable)
    - Allowing several students share their creations
    - Invite students to co-create a song remix as a group

- **Standards:**

  - **(CSTA 2017) 2-AP-13:** Decompose problems and subproblems into parts to facilitate the design, implementation, and review of programs.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

- **Solutions:** The example song on the student activity page serves as a model submission.

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-AP-11: Create clearly named variables that represent different data types and perform operations on their values.** A variable is like a container with a name, in which the contents may change, but the name (identifier) does not. When planning and developing programs, students should decide when and how to declare and name new variables. Students should use naming conventions to improve program readability. Examples of operations include adding points to the score, combining user input with words to make a sentence, changing the size of a picture, or adding a name to a list of people.
- **(CSTA 2017) 2-AP-12: Design and iteratively develop programs that combine control structures, including nested loops and compound conditionals.** Control structures can be combined in many ways. Nested loops are loops placed within loops. Compound conditionals combine two or more conditions in a logical relationship (e.g., using AND, OR, and NOT), and nesting conditionals within one another allows the result of one conditional to lead to another. For example, when programming an interactive story, students could use a compound conditional within a loop to unlock a door only if a character has a key AND is touching the door.
- **(CSTA 2017) 2-AP-13: Decompose problems and subproblems into parts to facilitate the design, implementation, and review of programs.** Students should break down problems into subproblems, which can be further broken down to smaller parts. Decomposition facilitates aspects of program development by allowing students to focus on one piece at a time (e.g., getting input from the user, processing the data, and displaying the result to the user). Decomposition also enables different students to work on different parts at the same time. For example, animations can be decomposed into multiple scenes, which can be developed independently.
- **(CSTA 2017) 2-AP-14: Create procedures with parameters to organize code and make it easier to reuse.** Students should create procedures and/or functions that are used multiple times within a program to repeat groups of instructions. These procedures can be generalized by defining parameters that create different outputs for a wide range of inputs. For example, a procedure to draw a circle involves many instructions, but all of them can be invoked with one instruction, such as “drawCircle.” By adding a radius parameter, the user can easily draw circles of different sizes.
- **(CSTA 2017) 2-AP-19: Document programs in order to make them easier to follow, test, and debug.** Documentation allows creators and others to more easily use and understand a program. Students should provide documentation for end users that explains their artifacts and how they function. For example, students could provide a project overview and clear user instructions. They should also incorporate comments in their product and communicate their process using design documents, flowcharts, and presentations.
- **MS-ALG-PS-01: Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.** Students should design and explain an algorithm that uses multiple variables with different data types (e.g., integers, string, Boolean) to solve a problem or express an idea. The algorithm should show how variables are created, updated, and used (e.g., tracking a score, storing a name, checking a true/false condition, responding to user input, calculating a result). Representations may be verbal, visual, physical, pseudocode, or block-based and should emphasize the logic and data changes rather than producing executable code.
- **MS-ALG-PS-03: Verify the accuracy of an algorithm for given inputs.** Students should test whether a given algorithm produces expected outputs for specific inputs by tracing steps or running the algorithm. For example, students could check whether a sorting algorithm correctly orders numbers or whether a set of instructions builds a shape as intended.
- **(Partial coverage) MS-ALG-PS-04: Justify whether a problem is best solved using procedural instructions, rule-based logic, data-driven methods, or a combination of these approaches.** Students should justify whether a problem is best solved using explicit step-by-step instructions, pattern-based rules, data-driven approaches, or a combination of these. Examples may include explaining why a procedural approach fits a fixed and predictable task (e.g., calculating a total score), why rule-based logic supports responsive or conditional behavior (e.g., enforcing game rules), or why a data-driven approach is appropriate when patterns are identified from collected data (e.g., recommending a song based on listening history). Students may also justify combining approaches when a solution requires both defined procedures and conditional or data-based decision-making. The emphasis is on evaluating and explaining the reasoning behind the chosen approach.
- **MS-PRO-PD-12: Use a procedure to structure code for clarity and reusability.** Students should use procedures to make code easier to read and reuse by grouping a set of steps under a clear, descriptive name and calling the procedure in one or more places in the program. Students should recognize an opportunity for a procedure (e.g., repeated or logically grouped steps), create the procedure, replace repeated code with procedure calls, and describe how this improves clarity and reusability (e.g., reduces duplication, makes updates easier, helps organize the program). Procedures may be teacher-provided, student-created, or developed from starter code.
- **MS-PRO-PD-13: Use reference documentation in program development.** Students should use reliable documentation that helps write, debug, and refine their programs. They should use teacher-provided or self-selected documentation to understand functions or blocks and search for common error messages to identify causes and solutions.
- **MS-PRO-VD-16: Use variables of multiple data types to store, access, and manipulate data within a program.** Students should create programs that use variables of multiple data types (e.g., integers, strings, Booleans) to store, access, and change data during execution. Students should be able to update individual values, use selection to make decisions based on variable values, and use iteration to repeat a process over time (e.g., repeated input/updates, repeated calculations, repeated checks) without requiring collections. Students should perform basic manipulations such as incrementing and decrementing, accumulating a running total, tracking a maximum or minimum, counting occurrences, and transforming values (e.g., converting between types or combining text).
- **MS-PRO-RD-17: Analyze the roles of iteration, selection, variables, and procedures in a segment of code.** Students should demonstrate how a segment of code works. Tracing the execution of a code segment and the value of variables through sequences of code (e.g., step-by-step in order), iteration (e.g., repeated sections of code), selection, and procedures (e.g., separate modules of code) are appropriate.
- **MS-PRO-TR-19: Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.** Students should select and implement a variety of techniques to find and fix errors, explain code, refine a user interface, and give and receive constructive feedback during code review. Appropriate techniques might include testing input and output, using watchers, testing individual procedures, or using AI to make suggestions for alignment with design specifications.
:::
