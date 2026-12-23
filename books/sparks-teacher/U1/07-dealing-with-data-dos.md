# Lab 7: Dealing with Data Dos

This lab culminates students' introduction to functional programming with a data processing project using higher-order functions and two-dimensional lists. Students design a survey with multiple questions on a topic of their choosing. They then review `item of` and the higher-order function `map` and learn about `ask` and `add` as they create tools to collect data from other students, friends, or family. After collecting data, they review arithmetic operators and `if then else` and learn about `all but first`, `length of list`, and the higher-order functions `keep` and `combine` as they create various list processing tools to analyze their data and investigate their research topic.

:::{endnote}
As a reminder, **functional programming** is a programming paradigm in which computation is achieved by composing functions (*reporter* and *predicate* blocks) together rather than sequencing (i.e., ordering) *command* blocks. Instead of using iteration to process lists, it uses **higher-order functions**, which are functions that takes a function *itself* as input. Functional programming also treats data as immutable, so data cannot be changed once it is created. For example after their initial creation, lists cannot be modified with the `add`, `insert`, and `delete` command blocks.
:::

This unit endeavors to prioritize functional programming as much as possible. This final lab starts off with *imperative* programming (using commands to change the program's state) for gathering the data before switching to a strictly *functional* approach for data processing. We believe this is the first time a introductory blocks-based programming course has taught functional programming *first*, and we seek to understand what works (i.e., engages, inspires, etc.) and what doesn't (i.e., confuses, frustrates, etc.).

:::{div}
:class: btn btn-primary

[Submit Feedback](http://bjc.link/msfeedback)
:::

## Pacing

This lab is designed for 4–11 class periods (**165–460 minutes**).

- [Daily Activity: Computing in the News](07-dealing-with-data-dos.md#da) 5–15 minutes each day
- [Activity 1: Planning Your Survey](07-dealing-with-data-dos.md#a1): 25–50 minutes
- [Activity 2: Setting Up Your Survey](07-dealing-with-data-dos.md#a2): 10–20 minutes
- [Activity 3: Collecting Your Data](07-dealing-with-data-dos.md#a3): 30–60 minutes
- [Activity 4: Accessing Your Data](07-dealing-with-data-dos.md#a4): 10–20 minutes
- [Activity 5: `Keep`ing Specific Data](07-dealing-with-data-dos.md#a5): 10–20 minutes
- [Activity 6: `Combine`-ing Data](07-dealing-with-data-dos.md#a6): 20–40 minutes
- [Activity 7: Visualizing and Reflecting on Your Results](07-dealing-with-data-dos.md#a7): 40–160 minutes

{anchor}`da`

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Planning Your Survey.

- **Materials:** [Planning Your Survey](course:sparks/u1/l7/planning-research) student page

- **Prepare:**

  - Review the student page so that you understand the constraints on the student-selected research plans that will work well with this lab. Investigation topics should be complex enough to support two or more survey questions, and data processing strategies should rely on actual Snap! capabilities (described in the student page). Students should be encouraged to go beyond the options they are presented with, but these minimum constraints are designed to ensure that students are in a position to create a successful data processing project with this lab design.
  - Consider whether it will help your students to use this [Planning Your Survey](https://docs.google.com/document/d/1uSDU7iI4oeaHnTRF7UtynKDbq6dgsOCuWbz0i-kO5M4/copy) worksheet, and if so, prepare to share it with your class.

- **Learning Goals:**

  - Design a survey with multiple questions to investigate a specific topic.
  - Create a data processing strategy to investigate the research question.

- **Activity Plan:**

  - Designing a Research Plan: Students choose an investigation topic, and design a survey with two or more questions to research it. (10–20 minutes)
  - Designing a Data Processing Strategy: Students briefly consider the capabilities of Snap! that may be relevant to processing the data they collect, develop a rough plan for data collection (primarily to help ensure that their topic of investigation will yield a feasible project, and discuss their plan with a classmate. (15–30 minutes)

- **Tips:**

  - You may prefer to discuss the constraints on students' research plans and co through the examples as a group before students begin working on the activity page to create plans of their own.
  - You may also opt to pause to discuss the capabilities of Snap! before students rough out their data processing strategy
  - You may wish to review students' research plans to check that they their plan will work well as a Snap! project with this lab.

- **Standards:**

  - **(CSTA 2017) 2-DA-08:** Collect data using computational tools and transform the data to make it more useful and reliable.
  - **(Partial coverage) MS-DAT-DC-22:** Explain how data and its associated metadata can be used to answer questions.
  - **(Partial coverage) MS-DAT-IM-28:** Explain the benefits and risks of allowing personal data and metadata to be collected and used in datasets, including issues of data ownership, privacy, and sovereignty.

- **Solutions**: This activity is creative and offline. Example investigation topics, survey questions, and strategies for investigating a question are included on the student activity page.

{anchor}`a2`

## Activity 2: Setting Up Your Survey.

- **Materials:** [Setting Up Your Survey](course:sparks/u1/l7/setting-up) student page

- **Prepare:**

  - You may wish to create a survey of your own and explore the Snap! survey setup tools before leading this activity with students.

  - Decide whether you plan to collect and review student Snap! project files at the end of the lab and set any expectations necessary about how students should organize their project file for your review.

  - Consider data collection alternatives.

    :::{endnote}
    You may wish to have students work with a larger data set than they are able to collect (e.g., in small classes or just for additional exploration). Here are some alternatives:

    - Use a [Google Form](https://forms.google.com) to collect data from a larger group of people
    - Select a dataset from an online source such as [kaggle](https://www.kaggle.com/datasets?search=survey) or [CORGIS](https://corgis-edu.github.io/corgis/csv/)

    In their case, download the data as a CSV file, and drag the CSV file into the Snap! window.
    :::

    If you opt for one of these methods en lieu of the exercises on student-facing Activities 2 and 3, be mindful of the material presented on those pages. In particular, students should still learn the meaning of the terms *variable* and *table*; and you may wish to review the `map` block and at least demonstrate the use of the `add` block to add data to a table.

- **Learning Goals:**

  - Learn about variables and tables.
  - Use a variable to store a table that contains the list of survey questions as the first row and that will contain the survey responses as additional rows.
  - Learn how to use a Snap! watcher to see the value of a variable.

- **Activity Plan:**

  - Students save the Snap! project file to their account, learn about the survey setup script, and populate the first row of the table with their survey questions. (10–20 minutes)

- **Tips:**

  - You may wish to discuss how the script that sets up the survey works as a class.

- **Standards:**

  - **(CSTA 2017) 2-DA-08:** Collect data using computational tools and transform the data to make it more useful and reliable.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

- **Solutions**: The results of this activity will vary based on students' investigation topics and survey questions.

{anchor}`a3`

## Activity 3: Collecting Your Data.

- **Materials:** [Collecting Your Data](course:sparks/u1/l7/collecting-data) student page

- **Prepare:**

  - Before class, decide on the logistics for data collection. You may wish to have students leave their code open and rotate seats around the room or in small groups answering each other's questions. Or you may wish to have students remain in their seats, verbally collect data and enter it into their own surveys. In an online format, students may collect data in break-out rooms, or they may collect data from family and friends. You may wish to set a target number of people to collect data from based on the number of students and classroom dynamics.

- **Learning Goals:**

  - Learn how to access a subset of values from a table.
  - Learn how to ask the user a question.
  - Review the higher-order function `map`, and use it to create a new survey response.
  - Learn how to add data to a table.

- **Activity Plan:**

  - Asking the User a Question: Students review the structure of their table (a list of lists with only one list so far: their survey questions), learn how the `questions only` and `ask` blocks work, and discuss how to use these tools to populate their table of data. (10–20 minutes)
  - Adding New Responses to Your Table: Students use the `map` block to create a `new response` block that takes survey data as input, asks the user each question in the survey, and reports a list of the user's responses. They then use the `add` block to append a user response to the end of the {var}`my survey` list, and test their code by adding a few responses to the survey. (10–20 minutes)
  - Collecting Data: Students remove their test data from the survey and then collect the actual data they will process to investigate their topic. (10–20 minutes)

- **Tips:**

  - You may wish to pause to review the `map` block, which they learned about in [Lab 4 Activity 4: Transforming Every Pixel](course:sparks/u1/l4/pixel-mapper), and/or to discuss how to use it to create the code for the `new response` block.

    ```{image} ../../../sparks/img/U1/lab07/new-response-definition.png
    :alt: "new response for (survey data) { report (map (ask ( )) over (questions only from survey (survey data))) }"
    :class: indent
    ```

    :::{todo}
    Should we have them look at the watcher in [list view](course:csp/complexity/data-structures-art/quizzes) so they can see what the structure behind the table is? It seems hard to explain and doesn't always perform as expected...

    "Snap! has two different views for data in tables. You can switch which view you see by right-clicking (or control-clicking) on the {var}`my survey` watcher on the stage."

    Eh, its pretty finicky to use, took me a while to even get my mouse in the right spot to get the option, and then even harder to switch back. I think the table view still looks like a 2D list to me, though the pretend lettering of A/B/C (versus 1/2/3) feels a little trying-to-hard-to-be-a-spreadsheet. But I still think I'd vote for just sticking to table view. Could mention in TG? -PF 11/27
    :::

- **Standards:**

  - **(CSTA 2017) 2-DA-08:** Collect data using computational tools and transform the data to make it more useful and reliable.
  - **(CSTA 2017) 2-IC-22:** Collaborate with many contributors through strategies such as crowdsourcing or surveys when creating a computational artifact.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.

- :::{dropdown} **Solutions**
  ```{image} ../../../sparks/img/U1/lab07/new-response-definition.png
  :alt: "new response for (survey data) { report (map (ask ()) over (questions only from survey (survey data))) }"
  :class: indent
  ```
  :::

{anchor}`a4`

## Activity 4: Accessing Your Data.

- **Materials:** [Accessing Your Data](course:sparks/u1/l7/accessing-data) student page

- **Prepare:**

  - Work through this activity page on your own before your students.

- **Learning Goals:**

  - Learn about and use the `all but first` block.
  - Review the higher-order function `map`, and use it to access a single column of data.

- **Activity Plan:**

  - ```{image} ../../../sparks/img/U1/lab07/my-survey-sports-3-rows-augmented.png
    :alt: "a table with four rows and two columns. Row 1 has the values: 'Favorite sport?' and 'Years played?'. Row 1 is circled and labeled 'Questions only,' and the remaining three rows are circled together and labeled 'Responses only.' Row 2 has the values: 'soccer' and '4'. Row 3 has the values 'basketball' and '3'. Row 4 values: 'soccer' and '5'."
    :class: imageRight
    ```

    In the preliminary reading, students review the structure of the data in their table (using the image at right), see how the code for `questions only` uses the `item of` block, read about the intended functionality of the `responses only` block, and learn about the `all but first`. They then write and test code for the `responses only` block. (5–10 minutes)

  - Students then complete the code for the `responses to question` block to select a column of data by using `map` to apply `item of` to each row in the set of responses, and then they test their code. (5–10 minutes)

- **Tips:**

  - Before moving on, you may wish to review students' code for `responses only` and `responses to question`.

- **Standards:**

  - **(CSTA 2017) 2-DA-08:** Collect data using computational tools and transform the data to make it more useful and reliable.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **(Partial coverage) MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.

- :::{dropdown} **Solutions**
  ```{image} ../../../sparks/img/U1/lab07/responses-only-definition.png
  :alt: "responses only from survey (survey data) { report (all but first of (survey data)) }"
  :class: indent
  ```

  ```{image} ../../../sparks/img/U1/lab07/responses-to-question-defintion.png
  :alt: "responses to question (question number) from survey (survey){ report (map (item (question number) of 'list input slot') over (responses only from survey (survey))) }"
  :class: indent
  ```
  :::

{anchor}`a5`

## Activity 5: `Keep`ing Specific Data.

- **Materials:**

  - [`Keep`ing Specific Data](course:sparks/u1/l7/keeping-specific-data) student page
  - [Recording Your Results](https://docs.google.com/document/d/13AnQRZ4XuLnCxu5aCqVXweKMToPBcsXlBSf6ispsKx0/copy) worksheet

- **Prepare:**

  - Review the [Recording Your Results](https://docs.google.com/document/d/13AnQRZ4XuLnCxu5aCqVXweKMToPBcsXlBSf6ispsKx0/copy) worksheet, and decide if and how you plan to use this optional organizational tool with students (online or on paper).
  - You may wish to review the functionality of the higher-order function `keep` before leading this activity.

- **Learning Goals:**

  - Create expressions to filter data using the higher-order function `keep`.
  - Use the `length of list` block together with `keep` to learn specific things about the collected data.

- **Activity Plan:**

  - Students try out the `length` block, learn about and try the `keep` block, use the two together to learn something about their data, and articulate what they have learned. (10–20 minutes)

- **Tips:**

  - If students have trouble constructing their Snap! expressions, you may wish to work through one or two examples together as a class.
  - The prompt "Describe what your code does," is left open-ended in terms of deliverable so that you can decide how you want students to respond to the prompt (out loud to a partner, as a Snap! comment in their saved file, in another document, on paper, etc.).

- **Standards:**

  - **(CSTA 2017) 2-DA-08:** Collect data using computational tools and transform the data to make it more useful and reliable.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **MS-DAT-DC-23:** Use a computational tool to sort, filter, group, and summarize structured data.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.

- **Solutions**: Example solutions provided on the student activity page.

{anchor}`a6`

## Activity 6: `Combine`-ing Data.

- **Materials:**

  - [`Combine`-ing Data](course:sparks/u1/l7/combining-data) student page
  - [Recording Your Results](https://docs.google.com/document/d/13AnQRZ4XuLnCxu5aCqVXweKMToPBcsXlBSf6ispsKx0/copy) worksheet

- **Prepare:**

  - You may wish to review the functionality of the higher-order function `combine` before leading this activity.
  - You may find it helpful to build all four blocks yourself before students work on this page.

- **Learning Goals:**

  - Create functions using a higher-order function (`combine`).
  - Use custom blocks to gain additional insights about the collected data.
  - Practice building a block based on another custom-built block.

- **Activity Plan:**

  - Students use the `max` and `min` blocks with `combine` to complete the block definitions for `maximum of list` and `minimum of list` blocks, and design and answer additional questions about their data using these blocks. (10–20 minutes)
  - Finding a Sum: Students learn about the `combine` block, use it to develop code for a `sum of list` block, and apply it to their data set. (5–10 minutes)
  - Finding a Average: Students reflect on the process for finding the average of a data set, develop code for an `average of list` block, and apply it to their data set. (5–10 minutes)

- **Tips:**

  - Students may need a reminder of how to find the average value of a set of data. There are hints included on the page.

- **Standards:**

  - **(CSTA 2017) 2-DA-08:** Collect data using computational tools and transform the data to make it more useful and reliable.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **MS-DAT-DC-23:** Use a computational tool to sort, filter, group, and summarize structured data.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.

- :::{dropdown} **Solutions**
  ```{image} ../../../sparks/img/U1/lab07/maximum-of-list-definition.png
  :alt: "maximum of (data) { report (combine (data) using (maximum of () and ())) }"
  :class: indent
  ```

  ```{image} ../../../sparks/img/U1/lab07/minimum-of-list-definition.png
  :alt: "minimum of (data) { report (combine (data) using (minimum of () and ())) }"
  :class: indent
  ```

  ```{image} ../../../sparks/img/U1/lab07/sum-of-list-definition.png
  :alt: "sum of (data) { report (combine (data) using (() + ())) }"
  :class: indent
  ```

  ```{image} ../../../sparks/img/U1/lab07/average-of-list-definition.png
  :alt: "average of (data) { report ((sum of (data)) / (('length') of (data)))"
  :class: indent
  ```
  :::

{anchor}`a7`

## Activity 7: Visualizing and Reflecting on Your Results.

- **Materials:**

  - [Visualizing and Reflecting on Your Results](course:sparks/u1/l7/gathering-visualizing) student page
  - [Recording Your Results](https://docs.google.com/document/d/13AnQRZ4XuLnCxu5aCqVXweKMToPBcsXlBSf6ispsKx0/copy) worksheet

- **Prepare:**

  - You may wish to review the process of exporting and importing blocks before your students work on this activity page.
  - Depending on time and student interest, consider whether you want some, none, or all of your students to import their data visualization blocks from their prior data project and use them to process this data.
  - Decide how you want students to respond to the reflection questions at the end (out loud to a partner, in the Google doc, on paper, etc.)
  - Consider whether you'd like to end the lab with students sharing their work, and if so, how you'd like to structure it. Sharing could be in the form of quick small-group shares or more formal presentations to the class.

- **Learning Goals:**

  - Identify questions that can be answered using Snap! tools.
  - Import blocks from another project.
  - Use data visualization tools to create a pictograph of data.
  - Reflect on the research process.

- **Activity Plan:**

  - Asking Additional Questions: Students create and answer additional questions about their data. (5–10 minutes)
  - Importing Blocks from Another Project: Students export blocks from their "Visualizing Data" project, import them into this project, and use them to create a pictograph of their data. (10–20 minutes)
  - Reflecting on Your Results: Students consider what they have learned, who might benefit from the information, what else they could ask, what else they could build in Snap! to support research, and what other topics they'd like to research? (5–20 minutes)
  - Sharing: Allow time for students to share their investigation topic, survey questions, data, the way they processed their data, what they learned about their data, any visualizations they created, and their reflections. (20–90 minutes)

- **Tips:**

  - Note that the `sort data` block requires *counted* data as input (that is, data that has gone through the `count data` block).

- **Standards:**

  - **(CSTA 2017) 2-DA-08:** Collect data using computational tools and transform the data to make it more useful and reliable.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-DAT-DC-23:** Use a computational tool to sort, filter, group, and summarize structured data.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.
  - **MS-DAT-DI-26:** Create data visualizations to show how different design choices can impact the interpretation of the same data.
  - **MS-DAT-DI-27:** Summarize a data investigation process, including potential biases, limitations, and supporting evidence.
  - **(Partial coverage) MS-DAT-IM-29:** Analyze how decisions made at different stages of working with data can lead to biased data, misleading conclusions, and compromised AI models.

- **Solutions**: The results of this activity will vary based on students' questions and insights.

## Feedback

Your feedback is critical to the success of this pilot. Please let us know how each lab went. For this lab, you might provide feedback such as:

- How engaged were your students in the data processing theme of this lab?
- How well did your students understand the two higher-order functions presented in this unit (`keep` and `combine`)? How well did they remember the higher-order function `map` that they'd learned previously in Unit 1 Lab 4 Activity 4?
- Were any of these higher-order functions easier or harder for your students to learn about and use? Do you have any suggestions for improvements to our presentation of these functions?
- There are more activities in Lab 7 than in previous labs, and each are shorter than those for other labs. Do you have a preference for either format?
- Have you still been doing computing in the news with your students? If not, why not? If so, how is it going?
- How well do you feel like you understand the functional programming approach? (Could you explain it to a colleague?)
- Do you have any recommendations for functional programming projects that you think your students would enjoy?

:::{div}
:class: btn btn-primary

[Submit Feedback](http://bjc.link/msfeedback)
:::

## Correlation with CSTA Standards

::::{div}
:class: Standards

- **(CSTA 2017) 2-DA-08: Collect data using computational tools and transform the data to make it more useful and reliable.** As students continue to build on their ability to organize and present data visually to support a claim, they will need to understand when and how to transform data for this purpose. Students should transform data to remove errors, highlight or expose relationships, and/or make it easier for computers to process. The cleaning of data is an important transformation for ensuring consistent format and reducing noise and errors (e.g., removing irrelevant responses in a survey). An example of a transformation that highlights a relationship is representing males and females as percentages of a whole instead of as individual counts.

  :::{todo}
  Reconsider and then use or cut the following commented out standards. --MF, 3/1/22
  :::

- **(CSTA 2017) 2-IC-22: Collaborate with many contributors through strategies such as crowdsourcing or surveys when creating a computational artifact.** Crowdsourcing is gathering services, ideas, or content from a large group of people, especially from the online community. It can be done at the local level (e.g., classroom or school) or global level (e.g., age-appropriate online communities, like Scratch and Minecraft). For example, a group of students could combine animations to create a digital community mosaic. They could also solicit feedback from many people though use of online communities and electronic surveys.

  :::{todo}
  I do wonder if we might need to cover 2-IC-22 a little more deeply than we have in U1 later in another unit... --MF, 3/1/22
  :::

- **MS-ALG-PS-01: Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.** Students should design and explain an algorithm that uses multiple variables with different data types (e.g., integers, string, Boolean) to solve a problem or express an idea. The algorithm should show how variables are created, updated, and used (e.g., tracking a score, storing a name, checking a true/false condition, responding to user input, calculating a result). Representations may be verbal, visual, physical, pseudocode, or block-based and should emphasize the logic and data changes rather than producing executable code.

- **MS-ALG-PS-03: Verify the accuracy of an algorithm for given inputs.** Students should test whether a given algorithm produces expected outputs for specific inputs by tracing steps or running the algorithm. For example, students could check whether a sorting algorithm correctly orders numbers or whether a set of instructions builds a shape as intended.

- **MS-PRO-PD-12: Use a procedure to structure code for clarity and reusability.** Students should use procedures to make code easier to read and reuse by grouping a set of steps under a clear, descriptive name and calling the procedure in one or more places in the program. Students should recognize an opportunity for a procedure (e.g., repeated or logically grouped steps), create the procedure, replace repeated code with procedure calls, and describe how this improves clarity and reusability (e.g., reduces duplication, makes updates easier, helps organize the program). Procedures may be teacher-provided, student-created, or developed from starter code.

- **MS-PRO-VD-16: Use variables of multiple data types to store, access, and manipulate data within a program.** Students should create programs that use variables of multiple data types (e.g., integers, strings, Booleans) to store, access, and change data during execution. Students should be able to update individual values, use selection to make decisions based on variable values, and use iteration to repeat a process over time (e.g., repeated input/updates, repeated calculations, repeated checks) without requiring collections. Students should perform basic manipulations such as incrementing and decrementing, accumulating a running total, tracking a maximum or minimum, counting occurrences, and transforming values (e.g., converting between types or combining text).

- **MS-PRO-RD-17: Analyze the roles of iteration, selection, variables, and procedures in a segment of code.** Students should demonstrate how a segment of code works. Tracing the execution of a code segment and the value of variables through sequences of code (e.g., step-by-step in order), iteration (e.g., repeated sections of code), selection, and procedures (e.g., separate modules of code) are appropriate.

- **(Partial coverage) MS-PRO-TR-19: Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.** Students should select and implement a variety of techniques to find and fix errors, explain code, refine a user interface, and give and receive constructive feedback during code review. Appropriate techniques might include testing input and output, using watchers, testing individual procedures, or using AI to make suggestions for alignment with design specifications.

- **(Partial coverage) MS-DAT-DC-22: Explain how data and its associated metadata can be used to answer questions.** Students should be able to explain how data and metadata serve different but complementary purposes when answering questions. Students should understand that metadata is data about data (i.e., it provides context that helps interpret the primary data content). For example, a photo's image data shows what was captured, whereas its metadata (e.g., timestamp, location, camera settings) provides context about when, where, and how the photo was taken. Students should be able to use computational tools to view metadata (e.g., viewing file properties, examining web page source code). Students should recognize that metadata can be collected automatically without their explicit knowledge (e.g., their phone adding location and time data to photos).

- **MS-DAT-DC-23: Use a computational tool to sort, filter, group, and summarize structured data.** Students should use a spreadsheet or other age-appropriate computational tool to apply basic operations such as sorting, filtering, grouping, and calculating simple summaries (e.g., counts, averages) on a structured dataset. Students can work with a pre-existing data set of a grade-level-appropriate size. Students should explain why they are using each operation and how it helps answer their data question (e.g., "I am filtering the data to show only results from 2023 so I can analyze recent trends," "I am grouping by product type and calculating total sales to find our best-selling category.")

- **MS-DAT-DI-25: Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.** Students should use spreadsheets or programming tools to identify relationships between different variables in a large dataset. Once a relationship is identified, it can be used to make a prediction. Students should critically analyze their predictions to see if they make sense for unknown conditions or input. Students should recognize that many artificial intelligence systems work by identifying relationships and making predictions.

- **MS-DAT-DI-26: Create data visualizations to show how different design choices can impact the interpretation of the same data.** Students should generate multiple visualizations for the same data to highlight a key insight they discovered. Students should critically analyze whether the different visualizations are equally clear and accurate, visually appealing, and accessible to all people, including those with visual or auditory disabilities. Students should also critically analyze the visualizations to see if they convey the same message despite different design choices. Students can use representations other than visual to communicate insights from data. Students can work with pre-existing data.

- **MS-DAT-DI-27: Summarize a data investigation process, including potential biases, limitations, and supporting evidence.** Students should describe a data investigation, including the original question, how the data was collected and analyzed, and the key decisions made during the process. They can describe an investigation they completed individually or with a team or they can interview someone else and report on that person's process. Students should explain the motivation for the investigation, evaluate whether the results were expected or satisfactory, and identify potential sources of bias and limitations. They should clearly connect their conclusions to the evidence gathered during the investigation.

- **(Partial coverage) MS-DAT-IM-28: Explain the benefits and risks of allowing personal data and metadata to be collected and used in datasets, including issues of data ownership, privacy, and sovereignty.** Students should be able to explain the benefits and risks of allowing personal data and metadata to be collected by websites, apps, and other computing technologies. Students should understand that benefits may include personalized recommendations, improved services based on user data, or free access to platforms in exchange for data collection. Students should recognize risks including loss of privacy (e.g., location tracking, browsing history collection), unauthorized sale or sharing of personal data, and reduced control over how information is used (data ownership). Students should also understand basic concepts of data sovereignty, such as how data collected in one country may be stored or governed under another country's laws.

- **(Partial coverage) MS-DAT-IM-29: Analyze how decisions made at different stages of working with data can lead to biased data, misleading conclusions, and compromised AI models.** Students should be able to recognize that decisions made during data collection, data processing, data analysis, and data presentation all involve human choices and that those choices can, often unintentionally, introduce bias or distort results. Students should examine simple examples to identify how limitations or assumptions at different stages can affect interpretations and conclusions and how those same limitations may influence the performance of AI models trained on the data. Students should be able to explain how these limitations shape conclusions and outcomes.
::::
