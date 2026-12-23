# Lab 2: Super Short Stories

This lab builds student understanding of reporter functions and their inputs. In the introductory story-building activity, students change the inputs to a `super short story` block (procedure) that takes multiple inputs, use random word generator blocks as inputs to the `super short story` block, and edit the code behind the random word generator blocks.

```{image} ../../../sparks/img/U1/lab02/super-short-story-with-inputs-reporting.png
:alt: "super short story, job: (random job) action: (random action ) number: (pick random (5) to (10)) plural animal: (plural of (random animal))"
:class: indent
```

Editing the list of possible random words for the generator blocks serves as students' first introduction to block-editing, randomness, and lists. As the lab progresses, students use the operators <img src="../../../img/blocks/pick-random-1-to-10-full-size.png" alt="pick random from (1) to (10)" class="inline-block"> and <img src="../../../img/blocks/join()().png" alt="join () ()" class="inline-block"> as inputs to `super short story` then create a simple `plural of` block to abstract away the `join` function, and finally edit the `super short story` itself to customize it with their own story structure and create their own random word generator blocks. Along the way, students learn about nesting functions, creating and editing functions, and input parameters and arguments, and they build facility with the Snap! interface.

## Pacing

:::{comment}
In the [high school BJC Teacher Guide](course:csp-teacher/), these are links to the student-facing pages, but here they are links to the sections of this teacher guide page. Thoughts? --MF, 8/13/21
:::

This lab may take your students 1-3 class periods (**45–110 minutes**).

- [Daily Activity: Computing in the News](02-storytelling.md#da) 5–15 minutes each day
- [Activity 1: Super Short Story Builder](02-storytelling.md#a1) 10–30 minutes
- [Activity 2: Editing a Block](02-storytelling.md#a2) 5–15 minutes
- [Activity 3: Using a Random Number](02-storytelling.md#a3) 5–10 minutes
- [Activity 4: Modifying Inputs with `Join`](02-storytelling.md#a4) 5–10 minutes
- [Activity 5: Creating a Block](02-storytelling.md#a5) 5–10 minutes
- [Activity 6: Adding an Input to Your Block](02-storytelling.md#a6) 5–15 minutes
- [Activity 7: Editing the Story Structure](02-storytelling.md#a7) 15–30 minutes
- [Activity 8: Sharing Your Story Project](02-storytelling.md#a8) 5–10 minutes

{anchor}`da`

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

- **First Time Tip:** Prepare your own quick synopsis as an example for the first day of Computing in the News.

{anchor}`a1`

## Activity 1: Super Short Story Builder.

- **Materials:** [Super Short Story Builder](course:sparks/u1/l2/super-short-story-builder) student page

  :::{comment}
  OLD: [Super Short Story Builder Google Doc](https://docs.google.com/document/d/1jN8z20zNWQkvMEr4B2xrOHTHqsCiKCAgTH7srjktMZ4/edit)
  :::

- **Prepare:**

  - For an example of the type of project students are exploring, review the [Wikipedia article on Mad Libs](https://en.wikipedia.org/wiki/Mad_Libs).
  - Consider working through this activity before class (at least creating a block that has multiple inputs and that uses the `join` block to generate a story).
  - If you intend to do the Optional Offline Pre-Activity described under Activity Plan below (creating a super short story together), prepare a single-sentence story, select several words to vary, and chose a variable/category to describe the type of words that could replace each original word.
  - This project allows for some creativity to unfold, and with that creativity comes the potential for problematic text being added to student projects. You may wish to review briefly your classroom norms at the start of class.

- **Learning Goals:**

  - Learn to change block inputs by *typing different text* into the input slots.
  - Learn to change block inputs by *dragging other blocks* into the input slots.
  - Observe how changing a reporter's inputs influences its output.
  - Learn that blocks can have random outputs.

- **Activity Plan:**

  - Optional Offline Pre-Activity (5–10 minutes):

    - Tell students you have made up a super short story and you need their help to fill in some blanks.
    - Ask them for a word from each of the categories you prepared (see Prepare above). Consider recording their responses on the board similarly to how they will enter inputs into blocks later (e.g., job: *teacher*).
    - Read the resulting story out loud (with their words in place of your removed words).
    - Repeat this process with the same story and/or with a second story, and explain that they will be coding ways for the computer to create silly stories like this.
    - As an extension, consider having students make up their own story on paper in a similar way (they can then use these when they code their own story in Activity 7).

  - Students explore a `super short story` block that generates a short story from its inputs. Students change the inputs and observe the impact on the reported sentence. (5–10 minutes)

    ```{image} ../../../sparks/img/U1/lab02/super-short-story-reporting.png
    :alt: "Super Short Story block with a variety of inputs reporting a single-sentence story using those inputs"
    :class: indent
    ```

  - Students then explore several blocks that report random words from various categories (eg, action, job, animal) and use these random word generators inside the `super short story` block. (5–10 minutes)

- **Tips:**

  - This activity avoids using parts of speech (eg, adjective, adverb, verb) in order to reduce English language prerequisites. If using this lesson to support ELA goals, consider reviewing parts of speech with students.
  - The sentences generated by the `super short story` block might not always make sense (eg, if the form of a verb does not match). There will be opportunities for students to address some of these issues.

- **Standards:**

  - None covered in this activity.

{anchor}`a2`

## Activity 2: Editing a Block.

:::{todo}
More great stuff in the [Storytelling Lab](https://docs.google.com/document/d/1GnNzjmy2Mj1oh9Xl3zydsiDOl86JuDVQGdH_XGKpnaY).
:::

- **Materials:** [Editing a Block](course:sparks/u1/l2/editing-a-block) student page

  :::{comment}
  OLD: [Refining the Story Google Doc](https://docs.google.com/document/d/12GtjpO8cawrWDrR-qTwy4kRTn3M4kF6WW-hW_x7JWtk/edit)
  :::

- **Learning Goals:**

  - Explore the code behind a block with random outputs.
  - Learn to modify an existing block.

- **Activity Plan:**

  - Students edit the options for one of the `random` blocks to customize the story. (5–15 minutes)

    ```{image} ../../../sparks/img/U1/lab02/random-job-block-editor.png
    :alt: "random job: {report (item (random) of (list (artist) (computer programmer) (cashier) (musician) (landscaper) (nurse) (plumber)))}"
    :class: indent
    ```

- **Standards:**

  - **(CSTA 2017) 2-AP-14:** Create procedures with parameters to organize code and make it easier to reuse.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.

{anchor}`a3`

## Activity 3: Using a Random Number.

- **Materials:** [Using a Random Number](course:sparks/u1/l2/using-random-number) student page

- **Learning Goals:**

  - Use Snap!'s random number procedure, <img src="../../../img/blocks/pick-random-1-to-10-full-size.png" alt="pick random (1) to (10)" class="nopadtb">, to generate random numbers.

- **Activity Plan:**

  - Students explore the `pick random` block to determine what it does, and then use it in `super short story`. (5–10 minutes)

- **Standards:**

  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.

{anchor}`a4`

## Activity 4: Modifying Inputs with `Join`.

- **Materials:** [Modifying Inputs with `Join`](course:sparks/u1/l2/modifying-inputs-with-join) student page

- **Learning Goals:**

  - Concatenate text using the `join` block.

- **Activity Plan:**

  - Students explore the `join` block to determine what it does, and then use it to pluralize the output of `random animal`. (5–10 minutes)

- **Standards:**

  - **(CSTA 2017): 2-AP-14:** Create procedures with parameters to organize code and make it easier to reuse.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.

{anchor}`a5`

## Activity 5: Creating a Block.

- **Materials:** [Creating a Block](course:sparks/u1/l2/creating-a-block) student page

- **Learning Goals:**

  - Learn to create a custom block.

- **Activity Plan:**

  - Students create a `plural of` block that will soon hide the code `join ()(s)` code. (5–10 minutes)

- **Standards:**

  - **(CSTA 2017) 2-AP-14:** Create procedures with parameters to organize code and make it easier to reuse.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.

{anchor}`a6`

## Activity 6: Adding an Input to Your Block.

- **Materials:** [Adding an Input to Your Block](course:sparks/u1/l2/adding-an-input) student page

- **Learning Goals:**

  - Learn to create a block input and use the local variable in its code.

- **Activity Plan:**

  - Students edit their `plural of` block to contain the code `join ()(s)` code and then use it with `random animal` in `super short story`. (5–15 minutes)

- **Standards:**

  - **(CSTA 2017) 2-AP-14:** Create procedures with parameters to organize code and make it easier to reuse.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.

{anchor}`a7`

## Activity 7: Editing the Story Structure.

:::{comment}
Need to decide when/how to include abstraction. --MF
:::

- **Materials:** [Editing the Story Structure](course:sparks/u1/l2/creating-editing-blocks) student page

- **Prepare:**

  - Practice the processes described on the student page before teaching.
  - You may wish to quickly model the process of changing, deleting, and adding labels and input variables before students work through this activity (see the student page for instructions).

- **Learning Goals:**

  - Create and use input variables to customize the story.
  - Create additional custom blocks by duplicating existing code.

- **Activity Plan:**

  - Students continue with the same project.
  - They write their own short story and edit the underlying structure of the `super short story` block to match. (15–30 minutes)
  - If they have time, they may also write their own `random` blocks.

- **Tips:**

  - If you have students with proficiency in another language, invite them to create their story in the language of their preference. They might even want to share how their language differs from English and how they had to adapted their project.

- **Standards:**

  - **(CSTA 2017) 2-AP-14:** Create procedures with parameters to organize code and make it easier to reuse.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.

{anchor}`a8`

## Activity 8: Sharing Your Project.

::::{todo}
# FROM CSP

{anchor}`a2`

## Activity 2: Saving Snap! Projects

- **Materials:** [Saving Snap! Projects](course:sparks/u1/l1/snap-accounts) student page

- **Prepare:**

  - If you haven't already, [**create your own Snap! account**](http://snap.berkeley.edu/sign_up) and [sign up for access to BJC solutions and assessments](http://teachers.bjc.berkeley.edu/).

  - Plan for students' Snap! use. This activity lists three options for how to save Snap! projects. The option you direct students to use will depend on your school and district's policies. Visit the [Student Accounts and Privacy page](course:csp-teacher/resources/privacy-contracts) for details behind these options.

    - The best option for most schools is Option B, which requires you to set up student accounts in bulk well before the first day of class. Directions are on the [Student Accounts and Privacy page](course:csp-teacher/resources/privacy-contracts).
    - Option A is listed first as it is the only option that does not involve student Snap! accounts. If you are not ready for students to set up accounts yet, Option A will let them proceed with their project without losing their work. Students can always import and save their projects later if they make accounts.

  - You may find it helpful to review the beginning of the [Beauty and Joy of Computing: Snap! Crash Course](course:csp/snap-crash-course) and perhaps also to familiarize yourself with the structure of the [Snap! Reference Manual](https://snap.berkeley.edu/snap/help/SnapManual.pdf), which is accessible by clicking the Snap! logo in the top left corner of any Snap! window.

- **Learning Goals:**

  - Save their Snap! project.
  - If applicable, access or create a Snap! account.
  - Learn to navigate the Snap! interface.

- **Activity Plan:**

  - Students save their Snap! project. If applicable, students will also access their Snap! accounts. (5–20 minutes)

- **Tips:**

  - As mentioned in the "Prepare" section above, the best option for most schools will be Option B, which requires you to set up students account in bulk prior to the lab. See the [Student Accounts and Privacy page](course:csp-teacher/resources/privacy-contracts).

  - Some students may already have personal Snap! accounts or would prefer to make their own. Encourage personal use of Snap!, but also insist that students use a student account for their school work.

  - If students set up Snap! accounts in class using Option C, consider asking students to enter in your (the teacher's) email address instead of their own. One advantage is that all password reset requests will then go to the teacher, instead of a student email that students may also have trouble accessing. Students' school email addresses may also be more short-lived than teacher addresses, so this potentially reduces instances where students lose access to their projects after they leave a school.

  - Snap! users can change their password at any time using the Cloud menu.

  - Users can tell whether they are logged in by checking the Snap! Cloud menu:

    - If it says "Logout" and then a user name, then that user is logged in.
    - If it says "Login..." then no one is logged in.

    If students are using shared computers, they should log out of Snap! when they are done.

  - You can also tell at a glance whether anyone is logged into Snap! because the cloud icon will be filled in (white) when someone is logged in.

  - Make note of any questions or difficulties that arise, and please share them with the curriculum developers:

    :::{div}
    :class: btn btn-primary

    [Submit Feedback](http://bjc.link/msfeedback)
    :::

- **Standards:**

  - None covered in this activity since it focuses on getting set up with Snap!.
::::

- **Materials:** [Sharing Your Project](course:sparks/u1/l2/sharing) student page

- **Prepare:**

  - Review the sharing process described on the student page that corresponds with the project saving process your students are using.
  - Decide how you will have students share reactions and feedback with each other. As students try each other's projects, consider having students write down one thing they liked about the project and one thing they would try next. Once students receive feedback from their peers, help students think about whether they agree or disagree with the feedback (they don't have to like every suggestion) and what they would do next in their project if they had more time.

- **Learning Goals:**

  - Learn how to share Snap! projects.

- **Activity Plan:**

  - Students perform the save process appropriate for your class. (5–10 minutes)
  - Give an opportunity for students to share their projects with others, or in front of the class. Have students share one thing they are proud of about their project.

- **Standards:**

  - None covered in this activity since it focuses on using Snap!.

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-AP-14: Create procedures with parameters to organize code and make it easier to reuse.** Students should create procedures and/or functions that are used multiple times within a program to repeat groups of instructions. These procedures can be generalized by defining parameters that create different outputs for a wide range of inputs. For example, a procedure to draw a circle involves many instructions, but all of them can be invoked with one instruction, such as “drawCircle.” By adding a radius parameter, the user can easily draw circles of different sizes.
- **MS-ALG-PS-01: Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.** Students should design and explain an algorithm that uses multiple variables with different data types (e.g., integers, string, Boolean) to solve a problem or express an idea. The algorithm should show how variables are created, updated, and used (e.g., tracking a score, storing a name, checking a true/false condition, responding to user input, calculating a result). Representations may be verbal, visual, physical, pseudocode, or block-based and should emphasize the logic and data changes rather than producing executable code.
- **MS-ALG-PS-03: Verify the accuracy of an algorithm for given inputs.** Students should test whether a given algorithm produces expected outputs for specific inputs by tracing steps or running the algorithm. For example, students could check whether a sorting algorithm correctly orders numbers or whether a set of instructions builds a shape as intended.
- **MS-PRO-PD-12: Use a procedure to structure code for clarity and reusability.** Students should use procedures to make code easier to read and reuse by grouping a set of steps under a clear, descriptive name and calling the procedure in one or more places in the program. Students should recognize an opportunity for a procedure (e.g., repeated or logically grouped steps), create the procedure, replace repeated code with procedure calls, and describe how this improves clarity and reusability (e.g., reduces duplication, makes updates easier, helps organize the program). Procedures may be teacher-provided, student-created, or developed from starter code.
- **MS-PRO-VD-16: Use variables of multiple data types to store, access, and manipulate data within a program.** Students should create programs that use variables of multiple data types (e.g., integers, strings, Booleans) to store, access, and change data during execution. Students should be able to update individual values, use selection to make decisions based on variable values, and use iteration to repeat a process over time (e.g., repeated input/updates, repeated calculations, repeated checks) without requiring collections. Students should perform basic manipulations such as incrementing and decrementing, accumulating a running total, tracking a maximum or minimum, counting occurrences, and transforming values (e.g., converting between types or combining text).
:::
