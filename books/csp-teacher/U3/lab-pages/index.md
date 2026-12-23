# Teaching Guide for Unit 3: Data Structures

## Purpose

**Programming Focus:** Complexity and Abstraction, Lists and Higher Order Functions

This unit continues the study of abstraction as the means to control complexity. Lab 1 explores several examples of complexity in different contexts. Labs 2 and 3 focus on two applications of lists, an *aggregate* data type for storing multiple items of any type, including numbers, strings, other lists, or even blocks and scripts. Just as functions can take numbers and strings as inputs, they can also take lists as input, or produce lists as output. A list is an ordered, numbered sequence of items. Similar data types in other programming languages may be called "arrays," "sequences," or "vectors."

<span class="imageRight">![map () over 'list input slot'](../../../../img/blocks/map.png)\
![keep items () from 'list input slot'](../../../../img/blocks/keep.png)\
![combine 'list input slot' using ()](../../../../img/blocks/combine.png)\
![find first item () in 'list input slot'](../../../../img/blocks/find-first.png)</span>Our approach to lists emphasizes the use of the **higher-order functions** `map`, `keep`, and `combine`, which allow programmers to think about a list as a single value, rather than looping explicitly through the items in the list one at a time. These functions are called "higher order" because, along with other data, they take functions as inputs. For example, often a programmer wants to compute some function of each item in a list. Instead of writing separate procedures such as "take the first letter of each item," "add 3 to each item," etc., the `map` function generalizes the "... of each item" part, and takes another function as input to specify the "first letter of" or "add 3 to" part.

One of several design features that distinguishes BJC from other CS Principles curricula is that we emphasize *functional* programming. One virtue of the higher order list functions is that they generate new lists to report, rather than mutate existing lists. This is in contrast with the imperative, looping, mutation-based programming that is more common, but more error-prone, in dealing with sequential data. No attention (for now) needs to be placed on the idea of procedures as data; the Snap! visual representation of higher order functions makes the use of a function (rather than the value it reports) as input apparent at a glance. The gray ring that represents a procedure as data is already in the higher order function block, and the user of the higher order function doesn't have to do anything else to make the function itself, rather than a value it reports, be taken as the input. Near the end of the course, students build these higher order functions for themselves.

```{image} ../../../../img/blocks/for-each.png
:alt: "for each (item) in 'list input slot' {}"
:class: imageRight
```

In situations in which imperative programming is needed, we still use a higher order procedure, `for each item`, a C-shaped block that takes a list and a script to be run for each item in the list. This avoids the need for index variables.

The problems students are expected to solve in this unit are harder than what they saw in the first two units. It may be a good idea to tell students to expect that. Nothing in the unit requires superhuman programming ability, but we expect that students will have to struggle to understand the ideas. Encourage them by letting them know that you think they are ready for the challenge.

**Social Implications Focus:** Robots and AI; Computers and Work

Lab 4: Robots and Artificial Intelligence. Students are introduced to some ideas and issues in artificial intelligence and discuss the challenges and consequences of this technology. As always, discourage "is this technology good or bad?" questions, and instead encourage "What's good about this technology? What's bad about it? How can we change the design of this technology or of its social context to make it better?"

Lab 5: Computers and Work. There are two related but separate issues in this lab: How do computers affect the conditions of work, and how do they affect the availability of jobs? The first of these includes things like computer-based surveillance of workers, for example to ensure that they're meeting sales quotas. On the other hand, some of the mindless parts of jobs have been taken over by computers, leaving the more interesting parts for the human workers. The second issue, about automation and jobs, has a conventional answer that jobs are just shifted, not lost, but that seems not to be true, or at least the available jobs are part-time and low-paying.

## Big Ideas: CRD, AAP, IOC; and Computational Thinking Practices and Skills: 2.A, 3.A, 3.B, 3.C, 5.C, 5.E

This unit opens with an unplugged lab page, in which students develop an algorithm for navigating a maze without using a programming language (Skill: **2.A**; Big Idea: **AAP**). Next, they use procedural abstraction to manage the complexity of drawing a fractal, a brick wall, and a tic-tac-toe board (Skills: **3.B**, **3.C**; Big Idea: **AAP**). In the second lab, students use nested abstract data types and list traversal to manage data inputted by a user and to output requested data and explain how using abstract data types helps manage complexity (Skills: **3.A**, **3.C**; Big Ideas: **CRD**, **AAP**). At the end of the unit, students consider the beneficial and harmful impacts of robots and AI, including the role of bias (Skills: **5.C**, **5.E**; Big Ideas: **IOC**).

## Enduring Understandings: CRD-2, AAP-1, AAP-2, AAP-3, IOC-1

In Lab 1: Dealing with Complexity, students extend their use of sequencing, selection, and iteration to create an algorithm without using a programming language; and they extend and formalize their use of procedural abstraction (**AAP-2**, **AAP-3**). In Lab 2: Contact List, students learn to receive and process user input to determine program output; and they extend their use of data abstraction to include nested abstract data types (**CRD-2**, **AAP-1**). In Lab 4: Robots and Artificial Intelligence, students deepen their study of the unintended consequences of computing to include developing technologies and the risks of built-in bias (**IOC-1**). Lab 5: Computers and Work, extends the story of the benefits and unintended consequences of new technologies to include changes to the workplace (**IOC-1**).

## Teacher Guides for Student Labs

- [Lab 1: Dealing with Complexity](1-layers-abstraction.md)

  - 3–5 days (110–220 minutes)

- [Lab 2: Contact List](2-contact-list.md)

  - 2–4 days (85–170 minutes) for required pages

- [Lab 3: Tic-Tac-Toe](3-tic-tac-toe.md)

  - no required pages

- [Lab 4: Robots and Artificial Intelligence](4-robots-ai.md)

  - 2–4 days (85–170 minutes) for required pages

- [Lab 5: Computers and Work](5-work.md)

  - 2–4 days (70–140 minutes)

- [Lab 6: Optional Projects](6-optional-projects.md)

## AP Classroom

After Unit 3, the following AP CSP topics have been covered completely. You may choose to use the [AP Classroom](https://myap.collegeboard.org/login) formative assessment practice questions for the following topics:

- **3.2 Data Abstraction** (covered in [Unit 2 Lab 2: Making Lists](../../U2/lab-pages/2-data-art.md); [Unit 2 Lab 3: Making Decisions](../../U2/lab-pages/3-predicates-game.md); and [Unit 3 Lab 2: Contact List](2-contact-list.md))
- **3.3 Mathematical Expressions** (covered in [Unit 2 Lab 1: Making Games](../../U2/lab-pages/1-variables-games.md); [Unit 2 Lab 3: Making Decisions](../../U2/lab-pages/3-predicates-game.md); [Unit 2 Lab 4: Making Computers Do Math](../../U2/lab-pages/4-making-computers-do-math.md); and [Unit 3 Lab 1: Dealing with Complexity](1-layers-abstraction.md))
- **3.6 Conditionals** (covered in [Unit 2 Lab 3: Making Decisions](../../U2/lab-pages/3-predicates-game.md); [Unit 2 Lab 4: Making Computers Do Math](../../U2/lab-pages/4-making-computers-do-math.md); and [Unit 3 Lab 1: Dealing with Complexity](1-layers-abstraction.md))
- **3.8 Iteration** (covered in [Unit 2 Lab 2: Making Lists](../../U2/lab-pages/2-data-art.md) and [Unit 3 Lab 1: Dealing with Complexity](1-layers-abstraction.md))
- **3.9 Developing Algorithms** (covered in [Unit 2 Lab 3: Making Decisions](../../U2/lab-pages/3-predicates-game.md); [Unit 2 Lab 4: Making Computers Do Math](../../U2/lab-pages/4-making-computers-do-math.md); and [Unit 3 Lab 1: Dealing with Complexity](1-layers-abstraction.md))
- **3.13 Developing Procedures** (covered in [Unit 3 Lab 1: Dealing with Complexity](1-layers-abstraction.md) and [Unit 3 Lab 2: Contact List](2-contact-list.md))
- **5.3 Computing Bias** (covered in [Unit 3 Lab 4: Robots and Artificial Intelligence](4-robots-ai.md))

## Assessments and Solutions

The [Unit 3 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-3-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).

## Optional Teaching Resources

:::{sidenote}
:size: big

Please note: These documents will automatically open as *copies* in Google Drive.
:::

- [Snap! Project URL Submission Form](https://docs.google.com/document/d/17DHVz-m9_xUDAJx8y2XsBSv43St1p1lESeFj1UbAgeY/copy)

- [Vocabulary Activities](https://docs.google.com/document/d/1cQQ1qiT7UrqFqLUzwNYmmTVF8r79A_m1X8UL2ymkik8/copy)

- [Formative Assessment Questions](https://docs.google.com/document/d/1iuA0jMj9v6VMvh5dMwwUTtrT3uqXoE0plZ38XtjX8t8/copy)

- [AP CSP Preparation Prompts](https://docs.google.com/document/d/142qFzzZDhd7amu840X16HNt8T3N-Hch4yVnnRr94SmY/copy)

- [Supplemental Journal Pages](https://docs.google.com/document/d/1xv6MRQe50CnW9MS8BOofWRhXrrK3OQUn8TqKGVqNjm0/copy)
