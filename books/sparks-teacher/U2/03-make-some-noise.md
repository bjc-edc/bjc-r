# Lab 3: Make Some Noise

This lab covers the basics of visualizing and generating sound waves. Students first create an oscilloscope (first image below) to graph **sound intensity over *time*** for data picked up by the computer microphone. They then build a spectrum analyzer (second image below) which graphs the **sound intensity of each *frequency***.

```{image} ../../../sparks/img/U2/lab03/sound-visualizer-with-labels.gif
:alt: "animation of an oscilloscope in Snap! that looks like a rapidly changing, horizontal wavey line; the horizontal axis is labeled 'volume intensity' and the vertical axis is labeled 'time'"
:class: indent
```

```{image} ../../../sparks/img/U2/lab03/spectrum-analyzer-with-labels.gif
:alt: "animation of an oscilloscope in Snap! that looks like a rapidly changing, horizontal wavey line; the horizontal axis is labeled 'volume intensity' and the vertical axis is labeled 'time'"
:class: indent
```

Students then create their own sounds first by generating and playing a set of random intensity values to make white noise, then by *repeating* a short set of random intensity values to make a note (where pitch depends on the set length, which controls the frequency with which the set repeats); and finally (if there is time) by repeating a short set of *specific* intensity values to make an instrument.

:::{div}
:class: btn btn-primary

[Submit End-of-Lab or General Feedback](http://bjc.link/msfeedback)
:::

## Pacing

This lab is designed for 2–7 class periods (**90–305 minutes**). You may opt to focus on some activities in this lab more than others.

- [Activity 1: Visualizing Sound Data](03-make-some-noise.md#a1): 20–50 minutes
- [Activity 2: Creating an Oscilloscope](03-make-some-noise.md#a2): 25–55 minutes
- [Activity 3: Creating a Spectrum Analyzer](03-make-some-noise.md#a3): 15–45 minutes
- (Optional) [Activity 4: Switching Back and Forth](03-make-some-noise.md#a4): 5–15 minutes
- [Activity 5: Making Noise](03-make-some-noise.md#a5): 10–20 minutes
- [Activity 6: Making Notes and Instruments](03-make-some-noise.md#a6): 10–60 minutes

## Prepare

- For a fantastic 5-minute overview of the Snap! projects covered in this lab, see [Making a Guzdial Style Uke Demo with Snap! in 5 Minutes](https://www.youtube.com/watch?v=9o6II1-jjkc) by Snap! creator, Jens Mönig.
- For more technical preparation on the sound science in this lab, check out [Electrical & Electronic Waveforms: sine, square, triangular, sawtooth, ramp](https://www.youtube.com/watch?v=2RoIG8DEt_8) by ElectronicsNotes. The first two and a half minutes covers the difference between oscilloscopes and spectrum analyzers. If you aren't interested in the math, you can skip the next section called "Sine Wave Mathematical Formula." The rest of this 9-minute video covers the basic waveforms: sine, square, triangular, sawtooth, ramp, which are optional extensions for this lab.

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Visualizing Sound Data.

- **Materials:**

  - [Visualizing Sound Data](course:sparks/u2/l3/visualizing-sound-data) student page

- **Prepare:**

  - :::{sidenote}
    :size: big

    You can right-click the `microphone` block and choose "help..." to learn more about how the Snap! `microphone` block works.

    ```{image} ../../../sparks/img/U2/lab03/microphone(volume).png
    :alt: "microphone (volume)"
    :class: indent
    ```
    :::

    This lab is all about sound. Each pair of students will need a computer with a microphone for the first 4 lab activities. (Speakers and/or headphones are not needed until Activity 5.

  - Before you work on this lab with students, **work through the first two pages of the lab yourself** to check your microphone and familiarize yourself project. You may also want to load your Snap! project on a student computer and to test out the microphone on a student machine.

- **Learning Goals:**

  - Learn about oscilloscopes.
  - Access sound data from a microphone.
  - Learn to use basic Snap! drawing tools.

- **Activity Plan:**

  - Learning about oscilloscopes: Students read about oscilloscopes and sound waves. You may choose to take this introduction further such as by demonstrating a completed oscilloscope project, sharing online videos, etc. (5–20 minutes)
  - Exploring the Tools: Students try out the microphone block with various inputs and experiment with Snap! drawing tools. (15–30 minutes)

- **Tips:**

  - Your students may be better at **troubleshooting microphone issues** than you are. If the `microphone` block isn't detecting sound, here are some things to try:

    - Give it a few seconds and try again. As described on the student page, "You may get zeros as output at first. It can take a moment for Snap! to tell your browser to tell your computer to listen to the microphone."
    - For external microphones, check the physical connection of microphone to the computer.
    - Check system settings to see that the microphone works with the computer.
    - Check the browser settings to see that the microphone works with the browser.
    - As is often recommended for technical issues, try restarting the browser; if that doesn't work, try restarting the computer.

- **Standards:**

  - **(CSTA 2017) 2-CS-02:** Design projects that combine hardware and software components to collect and exchange data.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.

{anchor}`a2`

## Activity 2: Creating an Oscilloscope.

- **Materials:**

  - [Creating an Oscilloscope](course:sparks/u2/l3/oscilloscope) student page

- **Learning Goals:**

  - Review creating and using global variables.
  - Review list traversal with the `for each` block.
  - Use the Snap! drawing tools to visualize data.

- **Activity Plan:**

  - Unplugged Introduction: In order to clarify the axes of an oscilloscope plot, do this quick unplugged activity where you graph volume intensity over time on the board:

    - **Make a plot based on a sound.** Draw a coordinate axis on the board with "intensity" as the label on the vertical axis and "time" as the label on the horizontal axis. Have one person (a student or you) sing a pitch (or just say a vowel for a long time: "oooooooooo") and vary the volume (quiet, loud, medium, etc.). As the volume varies, plot the intensity over time. (That is, while moving the pen from left to right across the board, move the pen higher when the sound is louder and lower when the sound is quieter.)
    - **Make sound based on a plot.** Then do the opposite: draw and label a new axis ("intensity" over "time"), and ask a student (or the class) to sing (or say a vowel) at the volume level you are indicating on a new graph. Start with your pen at the middle of the vertical-axis, and while moving the pen from left to right, draw the line higher or lower to indicate the volume at which they should vocalize.

    This will help students understand what an oscilloscope shows and also helps to distinguish "higher and lower volume" from "higher and lower frequency" which will become relevant in the next activity. (5–10 minutes)

  - Writing Code to Draw One Set of Samples: Students create a global variable to store the width that each sample gets on the stage, create the `for each` code that will move the sprite to the correct place on the Snap! stage for each volume sample, and discuss how the `for each` code works. The `for each` block is the core of the code for this algorithm, and specific changes to this code make the difference between an oscilloscope and a spectrum analyzer, as students will see in the next activity. After students have had a chance to discuss with their partner how the `for each` code will work, you may opt to facilitate a similar discussion with the whole class. (10–30 minutes)

  - Drawing Microphone Samples Continuously: Students build out the rest of the project, troubleshoot any issues with their code, and add comments to help them remember how their code works. (10–20 minutes)

  - Extensions: Students conduct some simple experiments with the vertical scaling factor. (about 5 minutes)

- **Tips:**

  - If the oscilloscope doesn't appear nicely on the Snap! stage, check that the vertical scale factor (the 150 multiplier in the *y* input to the `goto` block) is an appropriate value to make the oscilloscope's oscillations both be visible and fit within the Snap! stage (the idea scale value may be vary across devices).

- **Standards:**

  - **(CSTA 2017) 2-CS-02:** Design projects that combine hardware and software components to collect and exchange data.
  - **(CSTA 2017) 2-AP-11:** Create clearly named variables that represent different data types and perform operations on their values.
  - **(CSTA 2017) 2-AP-19:** Document programs in order to make them easier to follow, test, and debug.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-PD-13:** Use reference documentation in program development.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.
  - **MS-DAT-DI-26:** Create data visualizations to show how different design choices can impact the interpretation of the same data.

{anchor}`a3`

## Activity 3: Creating a Spectrum Analyzer.

- **Materials:**

  - [Creating a Spectrum Analyzer](course:sparks/u2/l3/spectrum-analyzer) student page

- **Prepare:**

  - You may find it helpful to work through the contents of this page by yourself before teaching. At a minimum, make sure (using this Teacher Guide together with the student activity pages) that you understand the differences (and the reasons behind the differences) between the `for each` code for the oscilloscope (shown first below) and for the spectrum analyzer (shown second):

    ```{image} ../../../sparks/img/U2/lab03/oscilloscope-core-2.png
    :alt: "for each (volume sample) in (microphone (samples)) { go to x: (x position + sample width) y: (volume sample × 150) }"
    :class: indent
    ```

    ```{image} ../../../sparks/img/U2/lab03/spectrum-analyzer-core.png
    :alt: "for each (frequency) in (microphone (spectrum)) { go to x: (x position + sample width) y: (frequency - 150) }"
    :class: indent
    ```

- **Learning Goals:**

  - Understand the difference between an oscilloscope and a spectrum analyzer.
  - Modify the oscilloscope code to create a spectrum analyzer.

- **Activity Plan:**

  - Reading about spectrum analysis and exploring the `microphone` block: Students learn the difference between an oscilloscope and a spectrum analyzer and explore the {var}`spectrum` input to the `microphone` block. (5–10 minutes)
  - Re-purposing the code from `show volume samples` to create a new `show frequencies` block: Students duplicate their existing block and modify the inputs of the `for each` block and the `go to` block inside it to make their program draw a intensity-over-frequency plot rather than an intensity-over-time plot. You may wish to wrap up class with a discussion of these changes to ensure that all students successfully updated their code and understand how it works. (10–30 minutes)
  - Extension: Students play music while using the spectrum analyzer. (\<5 minutes)

- **Tips:**

  - You may find the following prompts helpful for class discussion about the difference between the oscilloscope and spectrum analyzer code:

    - How are an oscilloscope and a spectrum analyzer similar? How are they different?
    - How do these differences appear in the inputs at the top of the `for each` block for each visualizer?
    - How do the differences appear in the inputs to the `go to` block?

- **Standards:**

  - **(CSTA 2017) 2-CS-02:** Design projects that combine hardware and software components to collect and exchange data.
  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.
  - **MS-DAT-DI-26:** Create data visualizations to show how different design choices can impact the interpretation of the same data.

{anchor}`a4`

## Activity 4: Switching Back and Forth.

- **Materials:**

  - [Switching Back and Forth](course:sparks/u2/l3/switching) student page

- **Learning Goals:**

  - Create a toggle that controls which code runs.
  - Review the use of global variables, event blocks, and the `if else` conditional.

- **Activity Plan:**

  - Students create a simple toggle to switch back and forth between the oscilloscope and the spectrum analyzer. (5–15 minutes)

- **Standards:**

  - **(CSTA 2017) 2-AP-11:** Create clearly named variables that represent different data types and perform operations on their values.
  - **(CSTA 2017) 2-AP-12:** Design and iteratively develop programs that combine control structures, including nested loops and compound conditionals.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.
  - **MS-DAT-DI-26:** Create data visualizations to show how different design choices can impact the interpretation of the same data.

{anchor}`a5`

## Activity 5: Making Noise.

- **Materials:**

  - [Making Noise](course:sparks/u2/l3/making-noise) student page

- **Prepare:**

  - ```{image} ../../../img/icons/headphones.png
    :alt: "Set Up Your Headphones or Speakers"
    :class: imageRight
    ```

    Students will need headphones for this activity. You may need to debug issues with the headphones, such as volume, browser, or system audio input settings.

- **Learning Goals:**

  - Reinforce understanding of what sound is and how it can be stored on a computer.
  - Understand the difference in behavior of the `pick random` block when given integer vs. decimal inputs.

- **Activity Plan:**

  - Setting up and discussing how the code will work: Students review what sound is, create and initialize a variable called {var}`noise` to store intensity values, experiment the inputs to the `pick random block`, and analyze code that will load random values into the {var}`noise` variable. (5–10 minutes)
  - Building the code: Students build, run, and debug their code. (5–10 minutes)

- **Standards:**

  - **(CSTA 2017) 2-CS-02:** Design projects that combine hardware and software components to collect and exchange data.
  - **(CSTA 2017) 2-AP-11:** Create clearly named variables that represent different data types and perform operations on their values.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.
  - **MS-DAT-DC-21:** Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.

{anchor}`a6`

## Activity 6: Making Notes and Instruments.

- **Materials:**

  - [Making Notes and Instruments](course:sparks/u2/l3/making-notes) student page

- **Prepare:**

  - This activity draws together three products of this lab: oscilloscope, spectrum analyzer, and sound generation. You may wish to develop a complete version of the project (including all the optional exercises from this activity page to share with students before or after they work through the exercises themselves.

- **Learning Goals:**

  - Learn that notes are created by repeating a set of volume intensities.
  - (Optional) Learn that different pitches are created by repeating a set of volume intensities of different lengths.

- **Activity Plan:**

  - Making a Note: Students create and load values into two new variables: `short noise` and `repeated short noise`. Optionally, students may discuss how the code works. If your class has the time and inclination, you may wish to make this a group discussion. (5–20 minutes)
  - Making Other Notes: Optionally, students may create an additional pair of variables to store fewer intensity values, thus creating a higher pitch. (5–10 minutes)
  - Making Other Instruments: Optionally, students may explore using short noises that are not made of random values in order to control the timbre (character) of their sounds. (5–20 minutes)
  - Making a Note: Students play their sound(s) while using their sound visualizers (oscilloscope and the spectrum analyzer) and discuss what they see. (5–10 minutes)

- **Tips:**

  - The visualization will be particularly effective if students have created different notes or instruments that they can compare. If there isn't time for this, a demonstration of your own work an produce a similar effect.

- **Standards:**

  - **(CSTA 2017) 2-CS-02:** Design projects that combine hardware and software components to collect and exchange data.
  - **(CSTA 2017) 2-AP-11:** Create clearly named variables that represent different data types and perform operations on their values.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.
  - **MS-DAT-DC-21:** Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.
  - **MS-DAT-DI-26:** Create data visualizations to show how different design choices can impact the interpretation of the same data.

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-CS-02: Design projects that combine hardware and software components to collect and exchange data.** Collecting and exchanging data involves input, output, storage, and processing. When possible, students should select the hardware and software components for their project designs by considering factors such as functionality, cost, size, speed, accessibility, and aesthetics. For example, components for a mobile app could include accelerometer, GPS, and speech recognition. The choice of a device that connects wirelessly through a Bluetooth connection versus a physical USB connection involves a tradeoff between mobility and the need for an additional power source for the wireless device.
- **(CSTA 2017) 2-AP-11: Create clearly named variables that represent different data types and perform operations on their values.** A variable is like a container with a name, in which the contents may change, but the name (identifier) does not. When planning and developing programs, students should decide when and how to declare and name new variables. Students should use naming conventions to improve program readability. Examples of operations include adding points to the score, combining user input with words to make a sentence, changing the size of a picture, or adding a name to a list of people.
- **(CSTA 2017) 2-AP-12: Design and iteratively develop programs that combine control structures, including nested loops and compound conditionals.** Collecting and exchanging data involves input, output, storage, and processing. When possible, students should select the hardware and software components for their project designs by considering factors such as functionality, cost, size, speed, accessibility, and aesthetics. For example, components for a mobile app could include accelerometer, GPS, and speech recognition. The choice of a device that connects wirelessly through a Bluetooth connection versus a physical USB connection involves a tradeoff between mobility and the need for an additional power source for the wireless device.
- **(CSTA 2017) 2-AP-19: Document programs in order to make them easier to follow, test, and debug.** Documentation allows creators and others to more easily use and understand a program. Students should provide documentation for end users that explains their artifacts and how they function. For example, students could provide a project overview and clear user instructions. They should also incorporate comments in their product and communicate their process using design documents, flowcharts, and presentations.
- **MS-ALG-PS-01: Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.** Students should design and explain an algorithm that uses multiple variables with different data types (e.g., integers, string, Boolean) to solve a problem or express an idea. The algorithm should show how variables are created, updated, and used (e.g., tracking a score, storing a name, checking a true/false condition, responding to user input, calculating a result). Representations may be verbal, visual, physical, pseudocode, or block-based and should emphasize the logic and data changes rather than producing executable code.
- **MS-ALG-PS-03: Verify the accuracy of an algorithm for given inputs.** Students should test whether a given algorithm produces expected outputs for specific inputs by tracing steps or running the algorithm. For example, students could check whether a sorting algorithm correctly orders numbers or whether a set of instructions builds a shape as intended.
- **MS-PRO-PD-12: Use a procedure to structure code for clarity and reusability.** Students should use procedures to make code easier to read and reuse by grouping a set of steps under a clear, descriptive name and calling the procedure in one or more places in the program. Students should recognize an opportunity for a procedure (e.g., repeated or logically grouped steps), create the procedure, replace repeated code with procedure calls, and describe how this improves clarity and reusability (e.g., reduces duplication, makes updates easier, helps organize the program). Procedures may be teacher-provided, student-created, or developed from starter code.
- **MS-PRO-PD-13: Use reference documentation in program development.** Students should use reliable documentation that helps write, debug, and refine their programs. They should use teacher-provided or self-selected documentation to understand functions or blocks and search for common error messages to identify causes and solutions.
- **MS-PRO-VD-16: Use variables of multiple data types to store, access, and manipulate data within a program.** Students should create programs that use variables of multiple data types (e.g., integers, strings, Booleans) to store, access, and change data during execution. Students should be able to update individual values, use selection to make decisions based on variable values, and use iteration to repeat a process over time (e.g., repeated input/updates, repeated calculations, repeated checks) without requiring collections. Students should perform basic manipulations such as incrementing and decrementing, accumulating a running total, tracking a maximum or minimum, counting occurrences, and transforming values (e.g., converting between types or combining text).
- **MS-PRO-RD-17: Analyze the roles of iteration, selection, variables, and procedures in a segment of code.** Students should demonstrate how a segment of code works. Tracing the execution of a code segment and the value of variables through sequences of code (e.g., step-by-step in order), iteration (e.g., repeated sections of code), selection, and procedures (e.g., separate modules of code) are appropriate.
- **MS-PRO-TR-19: Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.** Students should select and implement a variety of techniques to find and fix errors, explain code, refine a user interface, and give and receive constructive feedback during code review. Appropriate techniques might include testing input and output, using watchers, testing individual procedures, or using AI to make suggestions for alignment with design specifications.
- **MS-DAT-DC-21: Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.** Students should explain the difference between precision and granularity in data collection and evaluate how these choices affect data accuracy, storage requirements, and interpretation. Students should identify and explain situations in which higher precision or granularity might be more important. For example, students might compare tracking daily step counts (lower granularity, less storage) versus tracking steps every minute (higher granularity, more storage) or recording ages in years (lower precision) versus years and months (higher precision). Comparing medical monitoring data (requiring high precision and granularity for patient safety) with casual fitness tracking data (where lower precision and granularity are sufficient) is appropriate.
- **MS-DAT-DI-26: Create data visualizations to show how different design choices can impact the interpretation of the same data.** Students should generate multiple visualizations for the same data to highlight a key insight they discovered. Students should critically analyze whether the different visualizations are equally clear and accurate, visually appealing, and accessible to all people, including those with visual or auditory disabilities. Students should also critically analyze the visualizations to see if they convey the same message despite different design choices. Students can use representations other than visual to communicate insights from data. Students can work with pre-existing data.
:::
