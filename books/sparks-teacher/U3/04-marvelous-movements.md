# Lab 4: Marvelous Movements

:::{todo}
Lots of notes in PD 2023 papers. --MF, 7/27/23

include link to [https://www.sparkfun.com/servos](https://www.sparkfun.com/servos)
:::

:::{todo}
Troubleshooting notes from PD:

- Make sure the arm is connected so you can see the movement.
- Some servos are not continuous so you won't be able to go in a full circle.
- Sometimes one or more pins on the micro:bit doesn't work, so if your servo doesn't work on one pin, try a different pin.
- Double check that the pin number you are connected to is actually the servo number in the `set servo` block in MicroBlocks.
- All screws in and snug.
- Some servos just don't work at all due to manufacturing issues

--MF, 7/30/26
:::

Students create unique moving creations using servo motors. They learn how to program them using servo commands, including `set servo to degrees`, `set servo to speed`, and `stop servo`. Then, students will make their own projects inspired by servo movement that builds on their learning in previous labs.

:::{div}
:class: btn btn-primary

[Submit Feedback](http://bjc.link/msfeedback)
:::

## Pacing

This lab is designed for 2–4 class periods (**65–135 minutes**).

- [Daily Activity: Computing in the News](04-marvelous-movements.md#da) 5–15 minutes each day
- [Activity 1: Make It Move](04-marvelous-movements.md#a1): 25–50 minutes
- [Activity 2: Servo Project](04-marvelous-movements.md#a2): 35–70 minutes

{anchor}`da`

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Make It Move.

- **Materials:** [Make It Move](course:sparks/u3/l4/make-it-move) student page

- **Prepare:**

  - Set up a zone for all of the crafting materials that's easy for students to access.
  - Consider supplementing materials based on what you have available in your space.
  - Clear off work surfaces so students have space to program and build in the same location.
  - Connecting servos generally poses fewer issues than connecting the micro:bits themselves (or at least, less challenging ones), but it's still a good idea to review the "Troubleshooting" section below (under "Tips") before class.

- **Learning Goals:**

  - Create movement by programming a servo motor.
  - Use a breakout board to control a servo motor using micro:bit.

- **Activity Plan:**

  - Walk through setting up the Bit Booster board as a class.
  - Make one servo move and attach that movement to a micro:bit input.
  - Make another servo movement connected to another input.

- **Tips:**

  - There is a sound switch on the basic:bit board. You may want to turn that off (down) or ask students to do so.

  - **Troubleshooting** servos:

    1. Check that the micro:bit is connected by sending a simple command like <img src="../../../sparks/img/U3/L4/is-this-on.png" alt="scroll text (Is this on?)" class="nopadtb">. If it's not connected, review the troubleshooting section from [Lab 1](http://localhost:8000/bjc-r/sparks/teaching-guide/U3/01-meet-microbit.html?topic=sparks%2F3-teaching-guide.topic&course=sparks-teacher.html&novideo&noassignment) Activity 1.

    2. Check that the servo really isn't working:

       - If you have a detachable servo arm, connect it to the servo shaft so that it's easy to see whether the servo is moving.

       - Then build and run this script (using the correct servo pin number for your setup):

         ```{image} ../../../sparks/img/U3/L4/servo-test.png
         :alt: "forever { set servo (0) to (random (-90) to (90)) degrees (-90 to 90) wait (500) millisecs }"
         :class: indent
         ```

    3. Check that the servo number in the code matches the number beside pins that the servo is connected to on the board.

    4. Check the direction of the servo wires (orange is positive, brown is negative).

    5. If using a basic:bit board, check that all five screws have been screwed in. (The screws serve as wires connecting the two boards together; there is one for each set of servo pins, one for the 3 volts, and one for the ground.)

    6. Try a different set of pins (sometimes one doesn't work) and update the script to the new pin number.

    7. Try a different servo to check that it's not a broken servo issue.

    8. If disconnected from the computer, check the direction of the battery wires (red is positive, black is negative).

- **Standards:**

  - **MS-SYS-HW-31:** Describe computing devices used in various industries, their basic functions, and how they are used to accomplish tasks or solve problems.

{anchor}`a2`

## Activity 2: Servo Project.

- **Materials:** [Servo Project](https://bjc.edc.org/bjc-r/sparks/student-pages/U3/L3/02-servo-project.html) student page

- **Learning Goals:**

  - Learn how to control a servo motor using code.
  - Make an interactive project that uses servo motion.
  - Incorporate previous learning goals into a multi-faceted project.

- **Activity Plan:**

  - Students decide what project to make and share their ideas with a partner for feedback.
  - Students build their project using code and physical materials.
  - Students share their projects for feedback, and incorporate changes into the next version of their design.

- **Standards:**

  - **(CSTA 2017) 2-CS-01.** Recommend improvements to the design of computing devices, based on an analysis of how users interact with the devices.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-IM-09:** Evaluate which human-centered design principles are present or missing in an existing computing technology.
  - **MS-PRO-PD-15:** Develop a program utilizing inclusive collaboration practices.
  - **MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.
  - **MS-PRO-TR-20:** Refine a computing technology based on user feedback to improve its usability and accessibility.

## Feedback

Your feedback is critical to the success of this pilot. Please let us know how each lab went. For this lab, you might provide feedback such as:

- Did you experience any challenges working with servo motors? If so, what were they?
- Did students make a variety of projects with servos? If so, what were they? If not, why do you think this was the case?
- Were students able to move the servo motor as intended? If not, please explain their intended movement.

:::{div}
:class: btn btn-primary

[Submit Feedback](http://bjc.link/msfeedback)
:::

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-CS-01: Recommend improvements to the design of computing devices, based on an analysis of how users interact with the devices.** The study of human–computer interaction (HCI) can improve the design of devices, including both hardware and software. Students should make recommendations for existing devices (e.g., a laptop, phone, or tablet) or design their own components or interface (e.g., create their own controllers). Teachers can guide students to consider usability through several lenses, including accessibility, ergonomics, and learnability. For example, assistive devices provide capabilities such as scanning written information and converting it to speech.
- **MS-ALG-PS-01: Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.** Students should design and explain an algorithm that uses multiple variables with different data types (e.g., integers, string, Boolean) to solve a problem or express an idea. The algorithm should show how variables are created, updated, and used (e.g., tracking a score, storing a name, checking a true/false condition, responding to user input, calculating a result). Representations may be verbal, visual, physical, pseudocode, or block-based and should emphasize the logic and data changes rather than producing executable code.
- **MS-ALG-IM-09: Evaluate which human-centered design principles are present or missing in an existing computing technology.** Students should analyze familiar computing technologies (e.g., websites, mobile apps, video games, school platforms, recommendation systems) to determine how human-centered design principles are reflected in their features. Students should identify evidence of empathy, accessibility, user needs, fairness, sustainability, and accountability and explain where these principles are effectively incorporated or overlooked. Students should consider how different users (e.g., multilingual users, users with disabilities, users with limited internet access) might experience the technology differently and evaluate the potential impacts of design choices. Students may suggest improvements to the computing technologies examined.
- **MS-PRO-PD-15: Develop a program utilizing inclusive collaboration practices.** Students should actively share ideas during planning, provide and receive constructive feedback in all stages of program development, and collaborate effectively on shared digital tools. Students should focus on productive teamwork and inclusive communication. Practicing equal participation, clear communication, and respect for others' contributions is appropriate.
- **MS-PRO-TR-19: Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.** Students should select and implement a variety of techniques to find and fix errors, explain code, refine a user interface, and give and receive constructive feedback during code review. Appropriate techniques might include testing input and output, using watchers, testing individual procedures, or using AI to make suggestions for alignment with design specifications.
- **MS-PRO-TR-20: Refine a computing technology based on user feedback to improve its usability and accessibility.** Students should discuss user feedback with peers, consider the needs of diverse users, and identify which suggestions would most improve a computing technology's usability or accessibility. Students should focus on developing awareness of others' needs and incremental improvement.
- **MS-SYS-HW-31: Describe computing devices used in various industries, their basic functions, and how they are used to accomplish tasks or solve problems.** Students should learn about computing devices used in various industries and describe their basic functions. Devices might include robots, electronic control units in vehicles, medical imaging devices, automated manufacturing equipment, and agricultural sensors. Students should identify how these devices use input, output, processing, storage, and (when applicable) mechanical interactions to accomplish specific tasks or solve problems within industries such as medicine, agriculture, or manufacturing. Students should have agency in selecting industries and devices to study.
:::
