# Lab 1: Introduction to AI with Coin Game

:::{todo}
For 4.1.3, consider including the arrows on the completed table here in the TG like Dan did in the PD (see my DM to JK on Slack 7/30). --MF, 7/30/26
:::

To introduce AI, students first spend time playing a hands-on coin game:

- Start with 10 coins.
- Take turns. On your turn, take either 1 or 2 coins.
- Whoever takes the **last coin wins**!

Students seek the best strategy by researching which positions allow the player to win and then analyze code for an AI coin game strategy seeker and complete key unfinished blocks. This type of algorithm is often described as "good old fashion AI" (a kind of AI from before the AI boom of the 2020s). In the most advanced labs of this unit, students explore AI coin game strategy seeking algorithms that use a different kind of AI: reinforcement learning (e.g., Q-learning).

## Pacing

This lab may take your students about 2–9 class periods (**70–370 minutes**).

- [Activity 1: Playing the Coin Game](01-into-to-ai.md#a1) 20–90 minutes
- [Activity 2: Coin Game Strategies](01-into-to-ai.md#a2) 10–60 minutes
- [Activity 3: Discovering the Win/Lose Pattern](01-into-to-ai.md#a3) 10–60 minutes
- [Activity 4: Coding the Coin Game](01-into-to-ai.md#a4) 20–90 minutes

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Playing the Coin Game

:::{div}
:class: imageRight

![coin](../../../sparks/img/U4/lab01/coin.png) ![coin](../../../sparks/img/U4/lab01/coin.png) ![coin](../../../sparks/img/U4/lab01/coin.png) ![coin](../../../sparks/img/U4/lab01/coin.png) ![coin](../../../sparks/img/U4/lab01/coin.png)\
![coin](../../../sparks/img/U4/lab01/coin.png) ![coin](../../../sparks/img/U4/lab01/coin.png) ![coin](../../../sparks/img/U4/lab01/coin.png) ![coin](../../../sparks/img/U4/lab01/coin.png) ![coin](../../../sparks/img/U4/lab01/coin.png)
:::

- **Materials:** [Playing the Coin Game](course:sparks/u4/l1/playing-coin-game) student page

- **Prepare:**

  - Each pair of students will need 10 counters (e.g., coins).
  - Consider working through Activity 4 before or early in your teaching of this lab so you understand the AI algorithm students are working towards throughout the lab.

- **Learning Goals:**

  - Students build intuition for the coin game.

- **Activity Plan:**

  - Hand out counters and explain the rules. (less than 5 minutes)
  - Students play repeatedly, taking turns who starts first and playing against other players. (ideally, 1–2 classes)

- **Tips:**

  - The next page is all about building a strategy, so no need to introduce strategy seeking as they are just learning the game, though students may naturally think about strategy.

- **Standards:**

  - None covered in this activity since is an off line activity that sets the stage for using a computer to seek a game-playing strategy.

{anchor}`a2`

## Activity 2: Coin Game Strategies

- **Materials:** [Coin Game Strategies](course:sparks/u4/l1/coin-game-strategies) student page

- **Prepare:**

  - Students may benefit from access to their preferred writing method (paper, notebook, word processor) for notes and strategy documentation.

- **Learning Goals:**

  - Students develop, test, and refine a strategy for the coin game.

- **Activity Plan:**

  - Students reflect on and describe their strategies, compare and compete their strategies, and consider which strategies work best.

- **Tips:**

  - There are different ways to think about the coin game which can result in different-looking theories that are still fundamentally implementing the optimal strategy (spoiler hint).

    :::{dropdown} (spoiler hint)
    One way to think of the optimal strategy: always give the other player a multiple of 3 coins so that you can give them another multiple of 3 next time by playing the opposite of their play until you take the last coin(s) giving them the lowest possible multiple (0).
    :::

- **Standards:**

  - None covered in this activity since is an off line activity that sets the stage for using a computer to seek a game-playing strategy.

{anchor}`a3`

## Activity 3: Discovering the Win/Lose Pattern

:::{div}
:class: bjc-table bordered

| Position | Win or Lose? |
| --- | --- |
| 1 | Win |
| 2 | Win |
| 3 | Lose |
| 4 | Win |
| 5 | Win |
| 6 | Lose |
| 7 | Win |
| 8 | Win |
| 9 | Lose |
| 10 | Win |
:::

- **Materials:** [Discovering the Win/Lose Pattern](course:sparks/u4/l1/discover-pattern) student page

- **Prepare:**

  - Get clear on how the activity uses the labels "Win" and "Lose" before teaching. While simple, confusion about these definitions can distract key learning. A winning position is what you want to receive on your turn; you want to leave your opponent with a losing position.

- **Learning Goals:**

  - Students precisely document a strategy for ideal game-play.

- **Activity Plan:**

  - Students consider which positions allow a perfect player to win and which guarantee they will lose against another perfect player.

- **Tips:**

  - Consider wrapping up this activity page with a class discussion where the students reason through the table themselves on the blackboard (or whiteboard) and find the strategy together.
  - Another way to think about coin game strategy is to consider the ideal move in each position (1 or 2). While valid, this activity presents the win/lose approach to prepare students for the coin game strategy Snap! project they will soon analyze.

- **Standards:**

  - **MS-ALG-PS-02:** Model a given algorithm with a flowchart or pseudocode that includes a combination of control structures and procedures.

{anchor}`a4`

## Activity 4: Coding the Coin Game

- **Materials:** [Coding the Coin Game](course:sparks/u4/l1/coding-coin-game) student page

- **Prepare:**

  - Before teaching, work through the student page, reviewing the code and completing the unfinished blocks to specification. Aim to understand how the `initialize` and `get machine move` blocks use each of the blocks that the students complete (above) to create the win/lose pattern table.

    :::{todo}
    Maybe include a walk-through of these blocks on the TG. See the recording of Dan's talk right before the first break on 7/30. --MF, 7/30/26
    :::

    :::{dropdown} the `initialize` and `get machine move` blocks
    ```{image} ../../../sparks/img/U4/lab01/initialize-script.png
    :alt: "initialize state values up to state (max state) block definition"
    :class: indent
    ```

    ```{image} ../../../sparks/img/U4/lab01/get-machine-move-script.png
    :alt: "get machine move from state (state) using {state values} block definition"
    :class: indent
    ```
    :::

- **Learning Goals:**

  - Students learn how an algorithm can figure out a game-play strategy.

- **Activity Plan:**

  - Students analyze nearly complete code for a "good-old-fashioned AI" algorithm for finding the win/lose pattern in the coin game.
  - Students complete the code for the AI algorithm by following specifications for unfinished blocks that highlight the key processes in the AI algorithm.

- **Tips:**

  - Students may not achieve perfect understanding of the AI algorithm. The key idea is that code they *could* understand can find a game-play strategy just like they did in previous activities.

- **Standards:**

  - **(CSTA 2017) 2-AP-13:** Decompose problems and subproblems into parts to facilitate the design, implementation, and review of programs.
  - **MS-PRO-PD-12:** Use a procedure to structure code for clarity and reusability.
  - **MS-PRO-VD-16:** Use variables of multiple data types to store, access, and manipulate data within a program.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

- :::{todo}
  Include the specs for each block from the student materials. --MF, 7/30/26
  :::

  :::{dropdown} Solutions
  ```{image} ../../../sparks/img/U4/lab01/moves-available-definition.png
  :alt: "moves available from state (state): if (state < 2) {report (list(1))} else {report (list(1, 2))}"
  :class: indent
  ```

  ```{image} ../../../sparks/img/U4/lab01/do-move-definition.png
  :alt: "do move (move) on state (state): report (state - move)"
  :class: indent
  ```

  ```{image} ../../../sparks/img/U4/lab01/game-over-definition.png
  :alt: "game over at state (state)?: report (state < 1)"
  :class: indent
  ```
  :::

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-AP-13: Decompose problems and subproblems into parts to facilitate the design, implementation, and review of programs.** Students should break down problems into subproblems, which can be further broken down to smaller parts. Decomposition facilitates aspects of program development by allowing students to focus on one piece at a time (e.g., getting input from the user, processing the data, and displaying the result to the user). Decomposition also enables different students to work on different parts at the same time. For example, animations can be decomposed into multiple scenes, which can be developed independently.
- **MS-ALG-PS-02: Model a given algorithm with a flowchart or pseudocode that includes a combination of control structures and procedures.** Students should model a teacher- or peer-provided algorithm using either a flowchart or clearly structured pseudocode that shows how the algorithm runs. The model should include a combination of control structures (i.e., sequence, iteration, and selection) and should represent at least one procedure (a named, reusable set of steps) being used within the algorithm. Models may include variables and other supporting details only as needed to accurately represent the algorithm's logic. Teacher-provided templates or agreed-upon formats are appropriate.
- **MS-PRO-PD-12: Use a procedure to structure code for clarity and reusability.** Students should use procedures to make code easier to read and reuse by grouping a set of steps under a clear, descriptive name and calling the procedure in one or more places in the program. Students should recognize an opportunity for a procedure (e.g., repeated or logically grouped steps), create the procedure, replace repeated code with procedure calls, and describe how this improves clarity and reusability (e.g., reduces duplication, makes updates easier, helps organize the program). Procedures may be teacher-provided, student-created, or developed from starter code.
- **MS-PRO-VD-16: Use variables of multiple data types to store, access, and manipulate data within a program.** Students should create programs that use variables of multiple data types (e.g., integers, strings, Booleans) to store, access, and change data during execution. Students should be able to update individual values, use selection to make decisions based on variable values, and use iteration to repeat a process over time (e.g., repeated input/updates, repeated calculations, repeated checks) without requiring collections. Students should perform basic manipulations such as incrementing and decrementing, accumulating a running total, tracking a maximum or minimum, counting occurrences, and transforming values (e.g., converting between types or combining text).
- **MS-PRO-RD-17: Analyze the roles of iteration, selection, variables, and procedures in a segment of code.** Students should demonstrate how a segment of code works. Tracing the execution of a code segment and the value of variables through sequences of code (e.g., step-by-step in order), iteration (e.g., repeated sections of code), selection, and procedures (e.g., separate modules of code) are appropriate.
:::
