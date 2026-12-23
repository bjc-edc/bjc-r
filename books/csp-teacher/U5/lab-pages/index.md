# Teaching Guide for Unit 5: Algorithms and Data

## Purpose

**Programming Focus:** problem analysis, algorithm analysis, efficiency, simulation, data processing and visualization

This unit focuses on several types of analysis: analysis of problems to generate algorithms for their solution; analysis of the algorithms, especially of the time it takes to execute them, to optimize them; analysis of phenomena to generate models and simulations that give insight and help one generate and test hypotheses; and analysis of data, especially including visualization.

Students have been generating algorithms to solve problems from the start of this course, but have not yet focused on analyzing them for efficiency. For small enough computational problems, such analysis isn't needed. But modeling complex phenomena and handling large data sets requires understanding that there are sometimes alternative algorithms that reduce the impact of the size of a model on the time it takes to execute. In-depth coverage of this broad domain (computational complexity, data analysis, modeling and simulation) is beyond the scope of an introductory course, but this unit's projects in each of these areas will give students a good first-approximation understanding of these issues.

In discussing the running time of programs, we use the College Board terminology: "reasonable" for polynomial time and "unreasonable" for exponential time. But you should understand that what's reasonable depends on the problem you're trying to solve. If you're looking for a particular pattern in the billions of genes in the human genome, even a linear-time search is unreasonable. DNA sequencing required contributions from biology, from electrical engineering, and so on. But the most important contribution of computer science was the development of *sublinear* search algorithms. For this reason and others, we *also* teach the more specific technical terms: linear time, quadratic time, and so on.

Many problems of practical importance can't realistically be solved because there is no known polynomial time algorithm. (For some of these problems there are partial solutions that compute a "close enough" answer in polynomial time.) But other problems can't be solved *in principle,* even if we had ultra-fast computers and all the time in the world. Computer scientists think that non-computer methods (including human reasoning) can't solve those problems either; this is the "Church/Turing Thesis." Because functions are first class data in Snap<em>!,</em> we can give a reasonably short proof of the uncomputability of the "halting function" in Lab 4. But "short" doesn't mean "easy"; this is unquestionably the hardest lab in BJC. The College Board wants your students to know that some functions are not computable, but they're happy if students take this on faith. We think that at least some students will prefer not to take on faith something that can be proved using techniques they can understand.

:::{todo}
This unit also contains the culmination of the Tic-Tac-Toe project that was started in Unit 2. (Assuming we move 3.1.5 back to U2 where it belongs!) Here we make the computer one of the players, and gradually improve its strategy.
:::

**Social Implications Focus:** Computing in War

Students learn how computing innovations impact modern warfare and reflect upon the ethics of developing technology to kill people. The question may make you uncomfortable, but we think it's unacceptable to split hairs about the more subtle effects of computing on society while ignoring the elephant in the room. Your students may conclude that there are good reasons to develop military technology, but if so, they should be able to articulate their reasons.

## Big Ideas: DAT, AAP, CSN; and Computational Thinking Practices and Skills: 1.A, 1.D, 2.B, 5.B, 5.D

Students compare the efficiency and requirements of the binary and linear search algorithms; learn about sequential, parallel, and distributed computing; and determine the contexts in which each are most useful (Skills: **1.A**, **1.D**; Big Ideas: **AAP**, **CSN**). They explore the use of simulation, consider the contexts in which simulation is useful, and implement a simple simulation (Skills: **1.A**, **1.D**; Big Idea: **AAP**). And they use Snap! data tools to generate knowledge from data, learning about metadata and the challenges of data collection and processing along the way (Skills: **2.B**, **5.B**, **5.D**; Big Ideas: **DAT**).

## Enduring Understandings: DAT-2, AAP-2, AAP-3, AAP-4, CSN-2

In Lab 1: Search Algorithms and Efficiency, students further extend their knowledge of sequencing, selection, and iteration to explore the binary search algorithm; in doing so, they learn about efficiency, decidability, and the use of heuristics for unreasonable time algorithms; and students then extend their understanding of problem solving difficulties as they learn about parallel and distributed computing as a problem solving strategy (**AAP-2**, **AAP-4**, **CSN-2**). In Lab 2: Simulations, students extend their concept of abstraction as they consider the benefits and challenges of simulating real-world phenomena (**AAP-3**). In Lab 3: Turning Data into Information, students extend their use of abstract data types and lists to process and visualize specific samples of data (**DAT-2**).

## BJC Videos from UC Berkeley

There are a number of BJC videos from the edX version of the curriculum that are relevant to Unit 5. These are available on the [Teacher Resources](../../resources/tg-resources.md#community) page.

## Teacher Guides for Student Labs

- [Lab 1: Search Algorithms and Efficiency](1-algorithms.md)

  - 4–7 days (150–300 minutes) for required pages

- [Lab 2: Simulations](2-simulations.md)

  - 1–2 days (40–80 minutes)

- [Lab 3: Turning Data into Information](3-turning-data-information.md)

  - 3–6 days (125–250 minutes)

- [Lab 4: Unsolvable and Undecidable Problems](4-unsolvable-undecidable-problems.md)

  - no required pages

- [Lab 5: Computing in War](5-war.md)

  - 3–6 days (120–240 minutes)

- [Lab 6: Tic-Tac-Toe with a Computer Player](6-tic-tac-toe.md)

## AP Classroom

After Unit 5, the following AP CSP topics have been covered completely. You may choose to use the [AP Classroom](https://myap.collegeboard.org/login) formative assessment practice questions for the following topics:

- **2.3 Extracting Information from Data** (covered in [Unit 5 Lab 3: Turning Data into Information](3-turning-data-information.md))
- **2.4 Using Programs with Data** (covered in [Unit 5 Lab 3: Turning Data into Information](3-turning-data-information.md))
- **3.10 Lists** (covered in [Unit 2 Lab 1: Making Games](../../U2/lab-pages/1-variables-games.md); [Unit 2 Lab 2: Making Lists](../../U2/lab-pages/2-data-art.md); and [Unit 5 Lab 1: Search Algorithms](1-algorithms.md))
- **3.11 Binary Search** (covered in [Unit 5 Lab 1: Search Algorithms](1-algorithms.md))
- **3.16 Simulations** (covered in [Unit 5 Lab 2: Simulations](2-simulations.md))
- **3.17 Algorithmic Efficiency** (covered in [Unit 5 Lab 1: Search Algorithms](1-algorithms.md))
- **3.18 Undecidable Problems** (covered in [Unit 5 Lab 1: Search Algorithms](1-algorithms.md))
- **4.3 Parallel and Distributed Computing** (covered in [Unit 5 Lab 1: Search Algorithms](1-algorithms.md))

## Assessments and Solutions

The [Unit 5 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-5-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).

## Optional Teaching Resources

:::{sidenote}
:size: big

Please note: These documents will automatically open as *copies* in Google Drive.
:::

- [Snap! Project URL Submission Form](https://docs.google.com/document/d/1L93GR3QR6ZQY3HqEKjyplwvO1AcjBdseh0ygrLNXNoA/copy)
- [Vocabulary Activities: Labs 1-2 Part 1](https://docs.google.com/document/d/1ucw5Es6URxIOVwJ53xtlhzTUI7iEjb-T7ClALrX7F1M/copy)
- [Vocabulary Activities: Labs 1-2 Part 2](https://docs.google.com/document/d/1WNXBqjgY9R8gBC_j-kdsJmzBx4j-KQDIjvLDrN-v9GQ/copy)
- [Vocabulary Activities: Labs 3-4](https://docs.google.com/document/d/1yMR9M466z5PNbUn_t1aP4vDC0wz9J31iK78kJUooweE/copy)
- [Formative Assessment Questions](https://docs.google.com/document/d/1x-EO_KU7gsqikAlTQP_bQGdc04rJx3fOdvBhEWvuzW0/copy)
- [AP CSP Preparation Prompts](https://docs.google.com/document/d/1Cpmh-LO7Ga9BuvABFSKCD6eRmD0HUrfBaUoN5dg3FW0/copy)
- [Supplemental Journal Pages](https://docs.google.com/document/d/1tmsS6mjZzUetAbJe6SPe3A0XxOzjAZa9z2p4mNnvRp4/copy)
