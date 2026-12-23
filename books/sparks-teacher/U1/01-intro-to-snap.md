# Lab 1: Introduction to Snap!

This lab introduces Snap! programming through a fun and simple activity designed to engage students and give them an experience of success with programming right away as they explore various blocks that greet the user in different languages and fancy formatting. Students learn about the Snap! programming language, interface, and terminology (reporter blocks, input parameters) as they change input parameters to observe the impact on outputs and snap blocks together to create more complicated expressions.

In the second page of this lab, students begin saving their work to a Snap! account. Students can create accounts on their own, but ideally you, as their teacher, set up accounts for each student ahead of time and provide each student with a username and password on the first day.

## Pacing

:::{take-note}
**All expected times in this Teacher Guide are for planning purposes only** and are **not intended to constrain class time spent**. The appropriate time for your students to spend on any activity may vary from these guidelines and may vary from student to student. BJC Sparks labs include optional "If There Is Time" extensions and "Take It Further" challenge exercises for differentiation.
:::

This lab may take your students about 1 class period (**20–50 minutes**).

- [Activity 1: Say Hello to Snap!](01-intro-to-snap.md#a1) 10–20 minutes
- [Activity 2: Saving Snap! Projects](01-intro-to-snap.md#a2) 5–20 minutes
- [Activity 3: Customizing Snap!](01-intro-to-snap.md#a3) 5–10 minutes

{anchor}`a1`

## Activity 1: Say Hello to Snap!.

- **Materials:** [Say Hello to Snap!](course:sparks/u1/l1/say-hello-to-snap) student page

- **Prepare:**

  - Take a few minutes to explore the blocks in the Snap! project to understand what they do.

- **Learning Goals:**

  - Understand that a block is a piece of code that can be run by a computer and it can be run by clicking it.
  - Understand that reporter blocks are blocks that report outputs.
  - Understand that block can have inputs, those inputs can change the output, and the output of one block can be used as the input to another.
  - Explore changing inputs by typing different text into the input slots, by selecting different dropdown menu options, and by dragging other blocks into the input slots.

- **Activity Plan:**

  - Students explore two blocks that manipulate text strings (5-10 minutes):

    - The block <img src="../../../sparks/img/U1/lab01/say-hello.png" alt="say hello to () in (&#x27;English&#x27;)" class="inline-block"> takes a name and a language as input and reports a greeting to that person in the selected language: ![say hello to (Amira) in (English) reporting 'hello, Amira'](../../../sparks/img/U1/lab01/say-hello-english-with-inputs-reporting.png)
    - The block <img src="../../../sparks/img/U1/lab01/fancy.png" alt="fancy ()" class="inline-block"> takes text as input and reports the same text with any letters changed to fancy Unicode letters: ![fancy (Esperanza) reporting 'Esperanza' written in fancy Unicode letters](../../../sparks/img/U1/lab01/fancy-reporting.png)

  - Students then explore nesting the `fancy` and `say hello` blocks inside each other and observe how the output of one block becomes the input to the other. (5-10 minutes)

- **Tips:**

  - In this first hands-on exploration with Snap!, students may hesitate with basics such as clicking a block to make it run, typing into input slots, etc. The simplicity of this project allows for debugging these simple challenges of the absolute beginner so that they are resolved by the time students move on to more complex use of the Snap! interface such as dragging blocks into each other, creating input parameters, and creating and editing blocks.
  - Students trace the flow of data through nested reporters. In this lab, students apply their intuition and logic to describe and explain the difference between the two nested expressions. Some students may make mathematical connections to nested parentheses or even composition of functions. Acknowledge these student ideas if they come up, but do not spend too much time formally explaining these ideas. It is enough to say that the outer function acts on the entire output of the inner function.

- **Standards:**

  - **(Partial coverage) MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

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

{anchor}`a3`

## Activity 3: Customizing Snap!

- **Materials:** [Customizing Snap!](course:sparks/u1/l1/customizing) student page

- **Prepare:**

  - You may find it helpful to explore the Snap! customization features before class.

- **Learning Goal:**

  - Customize the Snap! programming environment.

- **Activity Plan:**

  - Students customize several basic Snap! settings (language and appearance). (5–10 minutes)

- **Standards:**

  - None covered in this activity since it focuses on getting set up with Snap!.

:::::::{todo}
::::{todo}
Still needed:

- Initial offline activity needs cleanup
- Mary to include this video (WHERE?): [code.org video: Computer Science is Changing Everything](https://www.youtube.com/watch?v=QvyTEx1wyOY) and introduce functions

:::{todo}
After a quick video from the curriculum developers, the class shares their experience and interest in computer science and then explores a simple offline activity designed to introduce the basics of how computers process data in functional programming.
:::

In this course, the curriculum will provide students with starter projects for them to save to their accounts. It's also possible to create new projects, and students may wish to explore that on their own time.
::::

{anchor}`a1`

## Activity 1: BJC Culture and Norms.

- **Materials:** [BJC Culture and Norms](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L1/01-culture-and-norms.html?topic=sparks%2F1-functions-data.topic&course=middle-school-teacher.html&novideo&noassignment) student page

- **Prepare:**

  - :::{sidenote}
    If your connection blocks YouTube, [watch the video here](http://scratch.mit.edu/discuss/youtube/WUEfxgzFTTk).
    :::

    Set up a screen for showing the [BJC Sparks Introduction](https://youtu.be/WUEfxgzFTTk) video.

  - Plan some way to collaboratively develop a list of classroom norms (whiteboard, chart paper, projected document, etc.).

  - If you are new to creating classroom norms, consider reading an article or two on the practice.

- **Activity Plan:**

  1. After welcoming students to the class and addressing any administrative matters, share the [BJC Sparks Introduction](https://youtu.be/WUEfxgzFTTk) video. (5 minutes)

- :::{comment}
  We might want to include a feedback form for teachers to tell us what they learn about student programming experience and hopes for the class. --MF
  :::

  **Tips:**

  - Assure students that all levels of computing experience are welcome in this class. You are asking these questions so that you and the curriculum developers can tailor the class to the experience and interests of students.

## Activity 2: Draw Like a Computer.

- **Materials:**

  - [Draw Like a Computer](https://bjc.edc.org/bjc-r/sparks/student-pages/U1/L1/02-draw-like-a-computer.html) student page
  - Each student will need several pieces of paper and a writing implement.
  - [<img src="../../../sparks/img/U1/lab01/draw-like-shrinking-wide-T.png" alt="&#x27;shrinking wide T&#x27; picture" class="imageRight noshadow" height="200">](../../../sparks/img/U1/lab01/draw-like-shrinking-wide-T.png) Hard copy printouts of the [12-up "shrinking wide T"](../../../sparks/img/U1/lab01/draw-like-shrinking-wide-T-12up.pdf) sheets (one sheet needed for every 24 students).

- **Prepare:**

  - Print and cut out enough [12-up "shrinking wide T"](../../../sparks/img/U1/lab01/draw-like-shrinking-wide-T-12up.pdf) sheets so that you have one "shrinking wide T" picture (clickable image shown right) for every other student.

  - Watch Josh Darnit's videos [Peanut Butter and Jelly](https://youtu.be/Ct-lOOUqmyY) and [Exact Instructions Challenge](https://youtu.be/fjF2ALrdd5A) to appreciate the spirit of the activities; you'll be doing the drawing activity in class today.

    :::{endnote}
    This is a re-imagining of the [CS Unplugged](https://csunplugged.org/) activity called ["Marching Orders"](https://classic.csunplugged.org/wp-content/uploads/2014/12/unplugged-12-programming_languages.pdf) done as a *functional-programming* activity.

    As you can see, the key is that the person doing the drawing tries to mess up as much as possible *while still following the directions specified*. For example, if the programmer (the student creating the instructions) says to draw a square, the computer (the student drawing) could draw a very tiny square if the programmer didn't specify how big it should be.
    :::

- **Activity Plan:**

  1. Work together as a class before students open their computers.

     1. Explain the activity, describing the roles of programmer (provide a list of instructions that is *as precise as possible* for the computer to replicate some original drawing) and computer (deviate *as much as possible* from the programmer's intentions while still following the instructions precisely).

     2. Ask the students to take out a piece of paper out and play the role of the computer. Read the following instructions and ask students to follow them, trying to mess them as much as possible while still doing what exactly what they say.

        - Draw a square.
        - Draw a circle on top of that.
        - Draw a triangle on top of that.

        ::::::{endnote}
        :::::{dropdown} Here's an example of what might happen.
        ::::{div}
        :class: borderless-table two-col

        :::{div}
        :class: center

        **Programmer's Original Drawing**

        ```{image} ../../../sparks/img/U1/lab01/draw-like-triangle-circle-square.png
        :alt: "a drawing of three shapes of the same width stacked in a column with each one touching the next one at a single point: an equilateral triangle with a vertex up, a circle, and a square with its sides parallel to the sides of the browser window"
        :class: noshadow
        :width: 100px
        ```
        :::

        :::{div}
        :class: center

        **Two Possible Computer Drawings**

        ```{image} ../../../sparks/img/U1/lab01/draw-like-triangle-circle-square-computer.png
        :alt: "two drawings that don't match the original: 1) the same three shapes from the original drawing but overlapping as much as possible so that their topmost points are all aligned; and 2) a square titled to the left with a very tiny circle resting on its top near the left corner, and a long irregular triangle with its most-extended vertex touching the circle and the other two vertices above and to the right of the square and circle"
        :class: noshadow
        :width: 296px
        ```
        :::
        ::::
        :::::
        ::::::

     3. Show them [the programmer's original drawing](../../../sparks/img/U1/lab01/draw-like-triangle-circle-square.png), and let students share their pictures. Celebrate those that are farthest from the original drawing but still followed the instructions precisely.

  2. Then, have students work through the student-facing web page for this activity.

     1. Students create their own drawing (using a small set of geometric primitives: a straight line, a polygon, a circle, and an arc) and write computer instructions for re-creating it.
     2. In pairs, they take turns as "programmer", reading their list of commands while the other pretends to be a "computer", drawing the picture.
     3. Bring them back together and have a debrief with them. Which programmer was able to get their drawings faithfully duplicated, and what were their secrets? Have student stand and show the class the originals and the replicas. Emphasize that the goal of today is to appreciate that computers need very specific directions to do what you want them to do.

  3. Then as a class...

     1. [<img src="../../../sparks/img/U1/lab01/draw-like-shrinking-wide-T.png" alt="&#x27;shrinking wide T&#x27; picture" class="imageRight noshadow" height="200">](../../../sparks/img/U1/lab01/draw-like-shrinking-wide-T.png) Call over into a huddle the last programmer from every team. Pass out a "shrinking wide T" picture (clickable image shown right; [handout here](../../../sparks/img/U1/lab01/draw-like-shrinking-wide-T-12up.pdf)) to each of them. Request that they not show their partner, but to spread out in class and sit, back-to-back with their "computer", and describe the picture to their partner.

     2. Again regroup the class for a debrief, how did they do? Did the computer or programmer win? Have the computers show their pictures to the class.

     3. One last drawing for everyone -- but this time you're going to be the programmer. Read the following program to them:

        1. Draw a square centered on the paper, with the edges aligned with the edges of the paper, and whose width is about half the width of the paper (so about 4.25 inches). Imagine you're drawing the top view of a "pen" designed to hold animals. The concept of an "inner pen" is the pen an animal would see if they were at the center of the paper; all pens are made up of four straight-line fences at right angles.
        2. To draw a *new* "inner" pen, draw a pen such that the corners of the fences are connected to the midpoints of the *old* inner pen.
        3. Draw three successive inner pens.

     4. Have everyone compare pictures, did anyone get what was intended? (Click image below to load in new window.)\
        [<img src="../../../sparks/img/U1/lab01/draw-like-pens.png" alt="Drawing of squares within squares rotated by 45 degress." class="indent noshadow" height="200">](../../../sparks/img/U1/lab01/draw-like-pens.png)

  :::{todo}
  Insert Dan video of commands vs. functions to play here. (in the video, explain that the picture that they drew could also be thought of as coming from a function, like 2\*(3+7). We’d show how that expression can be seen another way, as smaller one-task machines cascading into each other. I sometimes called the lower part of the picture below "funnel functions" because they look like funnels and return only one thing at the bottom and they are functions.) DG, 2021-08-18
  :::

- **Tips:**

  - Students may be inclined to write instructions that a computer couldn't follow (unless it were programmed to) such as "draw a smiley face." Make sure students only write instructions using the list of commands provided.
  - This activity has been done for years as the [Peanut Butter and Jelly](https://youtu.be/Ct-lOOUqmyY) activity in which the teacher asks the students to describe how to make a PB&J sandwich *as precisely* as possible. As you saw in the [Exact Instructions Challenge](https://youtu.be/fjF2ALrdd5A), the key to the whole activity is that the "computer" is supposed to try to find ways to mess up.
:::::::

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(Partial coverage) MS-PRO-RD-17: Analyze the roles of iteration, selection, variables, and procedures in a segment of code.** Students should demonstrate how a segment of code works. Tracing the execution of a code segment and the value of variables through sequences of code (e.g., step-by-step in order), iteration (e.g., repeated sections of code), selection, and procedures (e.g., separate modules of code) are appropriate.
:::
