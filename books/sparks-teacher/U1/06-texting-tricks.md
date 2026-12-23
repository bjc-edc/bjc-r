# Lab 6: Texting Tricks

At this point, students have learned a variety of functional programming techniques. In Lab 1, they nested blocks to use the output of one block as the input to another. In Lab 2, they used lists to store a selection of possible words, used `join` to add an "s" to the end of a word, and created new blocks that accept inputs. In Lab 4, they learned how images are stored as a list of lists (a list of pixels each containing a list of color values), and they used the higher-order function `map` to select a single color value from every pixel in a list. In Lab 5, they nested a more complex series of blocks to encode and decode messages.

Here in Lab 6, students extend their growing facility with functional programming to create and analyze code with nested functions. They learn several new blocks: the relatively simple `split` block, which students use to divide a text string into a list of letters; the `if then else` block, which they use to make decisions based on a predicate (testing function); and the higher-order function `find first`, which identifies the first list item that passes a predicate test.

```{image} ../../../sparks/img/U1/lab06/emojify-i-love-rain-reporting.png
:alt: "emojify ('I love rain) reporting 'I ❤️ ☔️ '"
:class: imageRight
```

These more advanced concepts are developed in the playful context of embellishing text with emojis and alternate spellings used in texting and on the Internet, and the lab culminates with a non-programming opportunity to consider issues of bias in the range of emojis available and with students designing an emoji of their own.

## Pacing

This lab is designed for 2–11 class periods (**70–460 minutes**).

- [Daily Activity: Computing in the News](06-texting-tricks.md#da) 5–15 minutes each day
- [Activity 1: Texting Time](06-texting-tricks.md#a1): 20–115 minutes
- [Activity 2: L33t Text](06-texting-tricks.md#a2): 25–90 minutes
- (Optional) [Activity 3: Emojify](06-texting-tricks.md#a3): 35–75 minutes
- [Activity 4: Emoji Deep Dive](06-texting-tricks.md#a4): 15–90 minutes

{anchor}`da`

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Texting Time.

- **Materials:** [Activity: Texting Time](course:sparks/u1/l6/texting-time) student page

  :::{comment}
  OLD: [Texting Time and L33t Text](https://docs.google.com/document/d/1QuTEL_B3tHSpkJhKFdw0ZzWzk4f0Nb8Mfc1pepFeE_M/edit#)
  :::

- **Prepare:**

  - If you aren't familiar with using comments to create block help text in Snap!, you may wish to create the "Adding Program Documentation" section of the student-facing activity page before class.
  - Review the slides, and consider how you plan to lead the post-activity discussion.
  - There are a number of optional "If There Is Time" exercises on this page. Consider whether you plan to use some or all of them with all students or just with those students who are moving more quickly through the materials or express additional interest.

- **Learning Goals:**

  - Determine what several blocks do and write descriptions of them.
  - Create block help text using Snap! comments.

- **Activity Plan:**

  - :::{comment}
    Mary: give teachers the worksheet. --MF, 10/19/21
    :::

    Styling Your Text Messages: Students experiment with several text processing blocks and write descriptions of what they do. You may choose to have students write their descriptions on paper or on the computer; later they will refine their descriptions as they write "help text" for one or more of the blocks. (10–25 minutes)

  - Adding Program Documentation: Students learn about program documentation, how to use comments in Snap!, and how to use comments to create help text for blocks. (10–30 minutes)

  - Export Text Messages: Students export the output of their text processing blocks so they can paste the results outside of Snap!. (Optional: 5–10 minutes, if used)

  - Draw a Conversation: Students use a `draw convo with messages` block to create a simulation of a text conversation on the Snap! stage. (Optional: 5–10 minutes, if used)

  - [Post-activity Slides and Discussion](https://docs.google.com/presentation/d/1lExLC1NH1pN185Y5pnprqQd7khyRJnhuXffnVe-z0IA/edit#slide=id.gde44b43ed5_0_0): After students have completed the For You To Do prompts on the student-facing activity page, use these slides to guide a class discussion. (Optional: 5–40 minutes) You may wish to:

    - Do a Show & Tell where students share the conversation they drew.
    - Review block nesting (e.g., when/whether nesting order matters, how many blocks can be nested).
    - Discuss the equity issues of software used in different languages and by people of different cultures.

- **Standards:**

  - **(CSTA 2017) 2-AP-19:** Document programs in order to make them easier to follow, test, and debug.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-PD-13:** Use reference documentation in program development.

- :::{dropdown} **Solutions**
  - Nest blocks to get target output strings. (Students may nest blocks differently and still get the correct output.)

    - ![clapify (uppercase (just do it)) reporting 'J👏🏽U👏🏽S👏🏽T👏🏽 👏🏽D👏🏽O👏🏽 👏🏽I👏🏽T👏🏽'](../../../sparks/img/U1/lab06/just-do-it-solution.png)
    - ![songify (emojify (Oh Mister Golden Sun - please come out and play)) reporting '🎶 oh mister golden ☀️ - please come out and play 🎶'](../../../sparks/img/U1/lab06/oh-mister-sun-solution.png)

  - Sample block descriptions. (Students may word things differently and still have a correct description.)

    - The `songify` block adds random music emojis at the start and end of the text.
    - The `emojify` block replaces particular words with corresponding emojis and leaves the rest of the text unchanged.
    - The `clapify` block inserts a clap emoji between each of the letters in the text.
    - The `shorthand` block removes all of the vowels from the text.

  - Sample help text. (Again, students may word things differently, but it is nice to describe inputs and outputs.)

    - `lowercase`: This block takes a string of text as input and reports the same text but with all of the uppercase letters changed to lowercase.
    - `songify`: This block takes a string of text as input and reports the same text but with random music emojis added to the start and end of the text.
    - `emojify`: This block takes a string of text as input and reports the same text but with particular words replaced by corresponding emojis.
    - `clapify`: This block takes a string of text as input and reports the same text but with clap emoji inserted between each of the letters.
    - `shorthand`: This block takes a string of text as input and reports the same text but with all of the vowels removed.
  :::

{anchor}`a2`

## Activity 2: L33t Text.

- **Materials:** [L33t Text](course:sparks/u1/l6/l33t-text) student page

  :::{comment}
  OLD: [Texting Time and L33t Text](https://docs.google.com/document/d/1QuTEL_B3tHSpkJhKFdw0ZzWzk4f0Nb8Mfc1pepFeE_M/edit#)
  :::

- **Prepare:**

  - There is a good deal of reading on this page, you may wish to walk through that content together as a class.
  - If you are not familiar with using the `if` reporter, you may want to review that section of the student page.

- **Learning Goals:**

  - Use a conditional (`if then else`) together with a predicate to control which letters are `map`ped to numbers.
  - Practice creating blocks with inputs.
  - Practice with the `split`, `map`, and `join` blocks.

- **Activity Plan:**

  - What is L33t? Students learn about leet, a modified spelling system created in the 1980s, and what it will take to build a block that converts text into leet. Consider whether reading this as a class or in small groups might be more effective for your students than reading individually would be. (5–10 minutes)
  - Creating a Letter-Changing Function. Students use the reporter form of the `if` conditional together with a predicate to create a function that takes one letter as input and if the letter the target for their change (such as "e"), then it reports the replacement character (such as "3"), and otherwise reports the input letter. (10–20 minutes)
  - `Map`ping the Letter-Changing Function Over All the Letters. Students use their `change letter` block together with `split`, `map`, and `join` to create a block that takes a word or phrase as input and reports the same word or phrase with all instances of one letter replaced by a number. This section includes several optional extension activities. (10–40 minutes)
  - Post-activity Show & Tell. You may wish to have students share the their `l33t` blocks, any project extensions they completed, and any ideas for project extensions they have. (Optional: 10–20 minutes)

- **Tips:**

  - You may wish to read and perhaps even share the [Wikipedia article on leet](https://en.wikipedia.org/wiki/Leet), but be aware that it contains a paragraph on the leet words for pornography toward the end.

- **Standards:**

  - **(CSTA 2017) 2-AP-13:** Decompose problems and subproblems into parts to facilitate the design, implementation, and review of programs.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

- :::{dropdown} **Solutions**
  - The following are examples for the case of changing the letter "e" to a "3". Students may have correct code that looks different.

    - ![change e to 3 for letter (letter) { report (if (letter = e) then (3) else (letter)) }](../../../sparks/img/U1/lab06/change-e-to-3-solution.png)
    - ![l33t (text) { report (join (map (change e to 3 for letter ()) over (split (text) by (letter)))) }](../../../sparks/img/U1/lab06/l33t-solution.png)

  - An additional letter-changing function:

    ```{image} ../../../sparks/img/U1/lab06/change-s-to-5-solution.png
    :alt: "change s to 5 for letter (letter) { report (if (letter = s) then (5) else (letter)) }"
    :class: indent
    ```

  - Replacing a letter with an emoji:

    ```{image} ../../../sparks/img/U1/lab06/change-k-to-key-solution.png
    :alt: "change k to 🔑 for letter (letter) { report (if (letter = k) then (🔑) else (letter)) }"
    :class: indent
    ```

  - Replacing a letter with multiple letters:

    ```{image} ../../../sparks/img/U1/lab06/change-x-to-ks-solution.png
    :alt: "change x to ks for letter (letter) { report (if (letter = x) then (ks) else (letter)) }"
    :class: indent
    ```

  - Replacing multiple letters at once by nesting multiple letter-changing functions:

    ```{image} ../../../sparks/img/U1/lab06/l33t-nested-solution.png
    :alt: "l33t (text) { report (join (map (change s to 5 for letter ()) over (map (change e to 3 for letter ()) over (split (text) by (letter))))) }"
    :class: indent
    ```
  :::

{anchor}`a3`

## Activity 3: Emojify.

:::{todo}
Pamela, given our new helper block setup, I didn't see a good way to integrate this project extension, but if you do, please LMK. --MF, 10/28/21

You can change emojify to generate random emojis by changing: ![](../../../sparks/img/U1/lab06/item-2-of-word-emoji-pair.png) to: ![](../../../sparks/img/U1/lab06/item-random-of-all-but-first-of-word-emoji-pair.png) Then you can add additional emojis to each list, and it will pick randomly from them.

We'll consider adding this next year (also need to add `all but first` to XML) to do this. --MF, 11/2/21

![emoji from pair (pair) otherwise (word) { report (if (is (pair) in ('list')?) then (item ('random') of (all but first of (pair))) else (word)) }](../../../sparks/img/U1/lab06/emojify_word_extension.png)
:::

- **Materials:** [Emojify](course:sparks/u1/l6/emojify) student page

  :::{comment}
  OLD: [Emojify Google Doc](https://docs.google.com/document/d/17nP6GrZCilc2jLDNe4QAU5bU5ph7EaKcMV0IK7jGsA8/edit#heading=h.kck2l6av9eau)
  :::

- **Prepare:**

  - This activity is optional, review it and decide whether you will use it with your students.
  - If you opt to use this activity, read through the student page and the links with optional reading, and be sure you understand how the `emojify`, `emojify word`, `emoji from pair`, and `find first` blocks work before leading this activity with students.
  - Consider how you plan to run this activity. You could have students work through the page in pairs or small groups discussing as they go. You could work through the whole page together as a class. Or you would have students work in pairs or groups and then bring the class together periodically for discussions to make sure they understand each block before moving on.

- **Learning Goals:**

  - Analyze a set of three nested functions: `emojify`, `emojify word`, and `emoji from pair`.
  - Understand how the `find first` higher-order function works both on a list and on a list of lists.
  - Review use of the `if then else` block.

- **Activity Plan:**

  - Using `Find First` to Make `Emojify Word`. Students learn the functionality of the `find first` block and analyze it's use in `emojify word` to search a list of lists. (10–20 minutes)
  - Using `If Then Else` to Make `Emoji from Pair`. Students learn the `is () a ()?` block and review the `if then else` and `item of` blocks as they analyze the `emoji from pair` block used by `emojify word`. (5–10 minutes)
  - Using `Emojify Word` to Make `Emojify`. Students review `map`, `join`, and `split` as they analyze how the `emojify` block uses `emojify word`. After a discussion, they write a description and help text for the block, and then edit `emojify word` to add one or more word/emoji pairs of their choosing. (10–25 minutes)

  :::{todo}
  Pamela, I'm leaving this out for now since it uses the old, pre-helper version of the blocks. If we determine that people need it, we can rewrite it accordingly. --MF, 10/28/21

  **Tips:**

  - If students struggle to understand the code in the `emojify`, you may find it helpful to use this [Emojify Breakdown project](<https://snap.berkeley.edu/snap/snap.html#present:Username=pamelafox-ucb&ProjectName=Emojify Deep Dive&editMode>). Students can click each of the expressions to see what they output, understanding the individual blocks then nested blocks until the whole `emojify block` makes sense. You may opt to give this directly to students or to work through it together as a class.
  :::

- **Standards:**

  - **(CSTA 2017) 2-AP-13:** Decompose problems and subproblems into parts to facilitate the design, implementation, and review of programs.
  - **(CSTA 2017) 2-AP-19:** Document programs in order to make them easier to follow, test, and debug.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

- ::::{dropdown} **Solutions**
  - Write a paragraph describing how the `emojify` block works. Example paragraph:

    :::{div}
    :class: indent

    The `emojify` block takes a sentence (more precisely, a string of text) as input. It splits that input sentence into a list of words. Then it applies the `emojify word` block, which searches for a matching emoji for any input word, to each word in the list (and adds a space after it). Finally, it joins all the list items (both words and emojis) back into a sentence (string of text), which is reported by the block (that is, it is the output).
    :::

  - Create help text for `emojify` that describes the input and output. Example help text:

    :::{div}
    :class: indent

    This block takes a sentence as input and it reports back the same sentence but with particular words replaced by corresponding emojis.
    :::

  - Change the code inside `emojify word` to make `emojify` translate a word of your choosing into an emoji of your choosing. Example addition of a cookie/🍪 pair:

    ```{image} ../../../sparks/img/U1/lab06/emojify-word-solution.png
    :alt: "emojify (word) { script variables (word emoji pair) set (word emoji pair) to (find first item ((item (1) of 'list input slot') = lowercase (word)) in ('list of 20 two-item lists, each containing a word, such as love, and an emoji, such as ❤️; this list has one additional list: cookie, 🍪 as an example student response')) report (if (is (word emoji pair) a ('list')?) then (item (2) of (word emoji pair)) else (word)) }"
    :class: indent
    ```
  ::::

{anchor}`a4`

## Activity 4: Emoji Deep Dive.

- **Materials:** [Activity: Emoji Deep Dive](course:sparks/u1/l6/emoji-deep-dive) student page

  :::{comment}
  OLD: [Emojify Google Doc](https://docs.google.com/document/d/17nP6GrZCilc2jLDNe4QAU5bU5ph7EaKcMV0IK7jGsA8/edit#heading=h.kck2l6av9eau)
  :::

- **Prepare:**

  - Review the optional videos and determine if you want to use them with students.
  - Students will need paper and various implements for drawing (pencils and erasers, pens, colored pencils, etc.)
  - There are two optional worksheet pages: [Emoji Analysis and Emoji Design](https://docs.google.com/document/d/190yVNU5b2PCJGTNpYU7FY4FztQ71P7M_OLjeHmhkxXA/edit#). Consider whether you want to use either of these worksheets with students.

- **Learning Goals:**

  - Appreciate the history of emojis
  - Consider issues of bias in emojis
  - Design a new emoji and consider its potential meaning and use

- **Activity Plan:**

  - A Brief History of Emojis. Students read a quick introduction to the creation of emojis. You may opt to have students read this individually, in small groups, or as a class. (\<5 minutes)

  - (Optional) Watch one or more videos included on the student activity page (10–25 minutes):

    - [TEDx Talk: Language of the Future](https://www.youtube.com/watch?v=Dzlek8nMrc8) on the cultural aspects of emojis and the importance of emojis in text-based conversations by entrepreneur, attorney, inventor and speaker Tracey Pickett (10:37)
    - [TEDx Talk: How emoji replaced QWERTY as the world's most popular keyword](https://www.youtube.com/watch?v=bsZBziJVzNA) covering history and issues of bias in emojis by professional emoji historian Jeremy Burge (14:07)

  - Analyzing Emojis. Students choose a word/emoji pair from `emojify word` (it may be a pair they added, or one they want to add), and discuss the assumptions of the emoji and alternate meanings of the word and emoji. You may choose to bring the class together for a discussion, and you may consider extending the prompts into a [writing activity](https://docs.google.com/document/d/190yVNU5b2PCJGTNpYU7FY4FztQ71P7M_OLjeHmhkxXA/edit#heading=h.mtnv7jn0y1be). (5–20 minutes)

  - Designing an Emoji. Students reflect on and then [design](https://docs.google.com/document/d/190yVNU5b2PCJGTNpYU7FY4FztQ71P7M_OLjeHmhkxXA/edit#heading=h.6ek647pod3c5), discuss, and share an emoji they think the world needs. Depending on student interest, you may choose to extend the sharing into a whole-class discussion about students' designs, their meaning, and potential use. (10–40 minutes)

- **Tips:**

  - This activity is a chance for socially oriented and artistically inclined students to shine and for students to bring their own cultures and experiences to the classroom. Make room for their voices.

- **Standards:**

  - **(CSTA 2017) 2-IC-21:** Discuss issues of bias and accessibility in the design of existing technologies.
  - **MS-ALG-IM-09:** Evaluate which human-centered design principles are present or missing in an existing computing technology.
  - **MS-ALG-IM-10:** Examine evidence of beneficial and harmful impacts, ethical issues, and biases of algorithms encountered in daily life.
  - **MS-SYS-IM-36:** Collaborate to improve the design of a computing system to meet the needs of diverse users.
  - **MS-SOC-ET-41:** Evaluate how the decisions made while designing an emerging technology influence user experiences differently across different communities.
  - **MS-SOC-HU-43:** Analyze how the decisions humans make when using computing technologies have ethical and social consequences.

## Feedback

Your feedback is critical to the success of this pilot. Please let us know how each lab went. For this lab, you might provide feedback such as:

- How has the computing in the news been going with your students?
- How engaging did students find the emoji/texting context?
- Did it seem like your students understand how the `emojify` block worked?
- How did your students connect to questioning emojis for bias and designing one of their own?

:::{div}
:class: btn btn-primary

[Submit Feedback](http://bjc.link/msfeedback)
:::

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-AP-13: Decompose problems and subproblems into parts to facilitate the design, implementation, and review of programs.** Students should break down problems into subproblems, which can be further broken down to smaller parts. Decomposition facilitates aspects of program development by allowing students to focus on one piece at a time (e.g., getting input from the user, processing the data, and displaying the result to the user). Decomposition also enables different students to work on different parts at the same time. For example, animations can be decomposed into multiple scenes, which can be developed independently.
- **(CSTA 2017) 2-AP-19: Document programs in order to make them easier to follow, test, and debug.** Documentation allows creators and others to more easily use and understand a program. Students should provide documentation for end users that explains their artifacts and how they function. For example, students could provide a project overview and clear user instructions. They should also incorporate comments in their product and communicate their process using design documents, flowcharts, and presentations.
- **(CSTA 2017) 2-IC-21: Discuss issues of bias and accessibility in the design of existing technologies.** Students should test and discuss the usability of various technology tools (e.g., apps, games, and devices) with the teacher's guidance. For example, facial recognition software that works better for lighter skin tones was likely developed with a homogeneous testing group and could be improved by sampling a more diverse population. When discussing accessibility, students may notice that allowing a user to change font sizes and colors will not only make an interface usable for people with low vision but also benefits users in various situations, such as in bright daylight or a dark room.
- **MS-ALG-PS-01: Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.** Students should design and explain an algorithm that uses multiple variables with different data types (e.g., integers, string, Boolean) to solve a problem or express an idea. The algorithm should show how variables are created, updated, and used (e.g., tracking a score, storing a name, checking a true/false condition, responding to user input, calculating a result). Representations may be verbal, visual, physical, pseudocode, or block-based and should emphasize the logic and data changes rather than producing executable code.
- <strong>MS-ALG-PS-03: Verify the accuracy of an algorithm for given inputs.</strong>Students should test whether a given algorithm produces expected outputs for specific inputs by tracing steps or running the algorithm. For example, students could check whether a sorting algorithm correctly orders numbers or whether a set of instructions builds a shape as intended.
- **MS-ALG-IM-09: Evaluate which human-centered design principles are present or missing in an existing computing technology.** Students should analyze familiar computing technologies (e.g., websites, mobile apps, video games, school platforms, recommendation systems) to determine how human-centered design principles are reflected in their features. Students should identify evidence of empathy, accessibility, user needs, fairness, sustainability, and accountability and explain where these principles are effectively incorporated or overlooked. Students should consider how different users (e.g., multilingual users, users with disabilities, users with limited internet access) might experience the technology differently and evaluate the potential impacts of design choices. Students may suggest improvements to the computing technologies examined.
- **MS-ALG-IM-10: Examine evidence of beneficial and harmful impacts, ethical issues, and biases of algorithms encountered in daily life.** Students should identify and describe common ethical issues and biases in AI systems using familiar examples (e.g., photo apps misidentifying people, voice assistants misunderstanding accents, recommendation systems reinforcing prior interests). They should evaluate whether the outcomes of these systems seem fair and inclusive and explain why biases may occur in simple, concrete terms.
- **MS-PRO-PD-12: Use a procedure to structure code for clarity and reusability.** Students should use procedures to make code easier to read and reuse by grouping a set of steps under a clear, descriptive name and calling the procedure in one or more places in the program. Students should recognize an opportunity for a procedure (e.g., repeated or logically grouped steps), create the procedure, replace repeated code with procedure calls, and describe how this improves clarity and reusability (e.g., reduces duplication, makes updates easier, helps organize the program). Procedures may be teacher-provided, student-created, or developed from starter code.
- **MS-PRO-PD-13: Use reference documentation in program development.** Students should use reliable documentation that helps write, debug, and refine their programs. They should use teacher-provided or self-selected documentation to understand functions or blocks and search for common error messages to identify causes and solutions.
- **MS-PRO-VD-16: Use variables of multiple data types to store, access, and manipulate data within a program.** Students should create programs that use variables of multiple data types (e.g., integers, strings, Booleans) to store, access, and change data during execution. Students should be able to update individual values, use selection to make decisions based on variable values, and use iteration to repeat a process over time (e.g., repeated input/updates, repeated calculations, repeated checks) without requiring collections. Students should perform basic manipulations such as incrementing and decrementing, accumulating a running total, tracking a maximum or minimum, counting occurrences, and transforming values (e.g., converting between types or combining text).
- **MS-PRO-RD-17: Analyze the roles of iteration, selection, variables, and procedures in a segment of code.** Students should demonstrate how a segment of code works. Tracing the execution of a code segment and the value of variables through sequences of code (e.g., step-by-step in order), iteration (e.g., repeated sections of code), selection, and procedures (e.g., separate modules of code) are appropriate.
- **MS-SYS-IM-36: Collaborate to improve the design of a computing system to meet the needs of diverse users.** Students should recognize that computing systems need to be designed with accessibility and inclusivity in mind so they can be better used by people with different needs, abilities, and ways of thinking. Examples include providing options for closed captions, adjusting font sizes or colors for readability, providing alternative input devices (like voice control or adaptive keyboards), and including features that support the needs of neurodiverse users. Students should collaborate in teams to propose and refine designs that make a system more inclusive. Students may conduct simple peer testing to evaluate design improvements. Students are not expected to design hardware from scratch or write complex code for accessibility features. Students do not need to perform professional-level usability testing.
- **MS-SOC-ET-41: Evaluate how the decisions made while designing an emerging technology influence user experiences differently across different communities.** Students should be able to identify and evaluate examples of how design decisions in new and emerging technologies influence user experiences across different communities. They analyze how selected design choices (e.g., accessibility, language, cost, connectivity, geographic context, device availability) can create benefits or barriers for different groups of users. Students may focus on one or more of these factors rather than addressing all dimensions simultaneously.
- **MS-SOC-HU-43: Analyze how the decisions humans make when using computing technologies have ethical and social consequences.** Students should analyze how human choices in the design and use of computing technologies influence fairness, equity, privacy, and social well-being. They should investigate how decisions such as what data to collect, which algorithms to use, or how results are interpreted can lead to different outcomes for individuals and communities. Students should explain how intentional human decisions, rather than the technologies alone, shape these ethical and social impacts and propose ways to use computing more responsibly.
:::
