# Lab 2: Supervised ML with Teachable Machine

:::{todo}
(from CITE (do you mean CISE or SITE? -JK) AI Proposal)\
a. Introduction to AI and machine learning\
b. Computer vision – what do computers “see”?\
c. Use Teachable Machine – consider different classes of images you want to build a program around (e.g., awake vs sleeping people, pointing up vs pointing right, etc.) and use Teachable Machine to train a model\
d. Import that model into a program and then use the classes of images (and the probabilities associated with new data) to build a project (e.g., it plays an alarm if it sees the user is sleeping, or a character on the screen moves up on the screen if the user points their finger upwards, etc.)
:::

:::{todo}
[https://experiments.withgoogle.com/teachable-machine](https://experiments.withgoogle.com/teachable-machine)
:::

:::{todo}
Maybe build in some discussion of bias? (From PD: "I use teachable machine in my class to teach them AI needs lots of info to become accurate. We use Healthy and Unhealthy foods, but I supply the images to use. All the healthy food is green. I ask if they notice any problems with the two classes and they usually no. Then I ask it to classify a green gummy bear and the kids guess it will put it in unhealthy and laugh when teachable machine guesses it healthy. Then the activity is for them to try to train it to be accurate using more photos.") --MF, 7/30/26

Also add Isabella's Tips/tricks: equal training data, with as much diversity as possible; clean backgrounds; “none” category; it’s okay if your “signal” needs to look a certain way – that’s why we write documentation! --MF, 7/30/26

Dan's idea: "Another best practice is moving your hand around when training so that the input is “resilient” to different hand positions between training and inference."--MF, 7/30/26
:::

:::{todo}
Check that we make it clear that testing is important before exporting. Someone else may look different (or be in a different location) and the project might not work. This can help students appreciate how important that user testing/gather feedback cycle is *early* in the development process. --MF, 7/30/26
:::

:::{todo}
A4 might work better on some computers with a separate webcam. Also might be glitchy if simultaniously using camera for zoom. --MF, 7/30/26
:::

In this introduction to AI and machine learning, students conduct a hands-on exploration in computer vision by using Google's Teachable Machine to train a model to recognize different classes of images they will build a program around (e.g., awake vs. sleeping people, pointing up vs. pointing right, etc.). They then import the trained model into Snap! and use it to categorize camera input so the user can control a project with gestures (and probabilities of image recognition accuracy) to build a project (e.g., to plays an alarm if the user is sleeping, or to make a character moves up on the screen if the user points their upwards, etc.)

A word about data privacy: This project requires use of Google's Teachable Machine and the computer's webcam to analyze camera images. No images are in the exported trained model file that is imported into Snap!, however, some schools or districts may not allow use of this tool, and this entire lab is optional for this reason. If you can't adapt this lab to run it in your classroom, you may skip to the following lab.

## Pacing

This lab may take your students about 3-5 class periods (**100–220 minutes**).

- [Activity 1: Computer Vision](02-teachable-machine.md#a1) 10–20 minutes
- [Activity 2: How Does This Work?](02-teachable-machine.md#a2) 10–20 minutes
- [Activity 3: Planning Your Project](02-teachable-machine.md#a3) 10–20 minutes
- [Activity 4: Training Your ML Model](02-teachable-machine.md#a4) 20–40 minutes
- [Activity 5: Importing Your ML Model](02-teachable-machine.md#a5) 10–20 minutes
- [Activity 6: Building Your ML Project](02-teachable-machine.md#a6) 30–60 minutes

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Computer Vision

```{image} ../../../sparks/img/U4/lab02/classifier-demo.png
:alt: "Image classifier demo"
:class: imageRight
```

- **Materials:** [Computer Vision](course:sparks/u4/l2/computer-vision) student page

- **Prepare:**

  - Check with your school IT support to ensure that your students will be able to use Google's Teachable Machine.
  - You may wish to prepare to walk through this first activity together as a class.

- **Learning Goals:**

  - Students consider how classifying images is different for a computer than for a human.

- **Activity Plan:**

  - Image Classifier Demo: You may want to lead this first activity. Launch the [classifier demo](https://demystifyingai.techlit.tools/classifier/) and explain that these are real images students would recognize, but their pixels are scrambled and they have to sort the "Test Data" images into the 2 classes like a computer would—by analyzing a bunch of pixels. After students sort the images, click "Check." In small groups or as a class, students discuss the reflection questions to consider the challenge of classifying images without human sight.

- **Standards:**

  - **MS-ALG-ML-06:** Hypothesize how a machine learning model generates classifications or predictions.
  - **MS-DAT-DC-24:** Analyze options to address a data quality issue.
  - **MS-DAT-IM-29:** Analyze how decisions made at different stages of working with data can lead to biased data, misleading conclusions, and compromised AI models.

{anchor}`a2`

## Activity 2: How Does This Work?

- **Materials:** [How Does This Work?](course:sparks/u4/l2/project-intro) student page

- **Learning Goals:**

  - Students consider how a Snap! project could be controlled by analyzing input from a camera.

- **Activity Plan:**

  - Students watch a brief video of a person controlling a Snap! project by how they move in front of the camera and reflect on how video input can be used to control a computer.

- **Standards:**

  - **(CSTA 2017) 2-CS-02:** Design projects that combine hardware and software components to collect and exchange data.
  - **MS-ALG-ML-06:** Hypothesize how a machine learning model generates classifications or predictions.
  - **MS-ALG-IM-09:** Evaluate which human-centered design principles are present or missing in an existing computing technology.

{anchor}`a3`

## Activity 3: Planning Your Project

- **Materials:** [Planning Your Project](course:sparks/u4/l2/planning-project) student page

- **Prepare:**

  - Ensure access to students' preferred writing tools (ideally a programming journal, whether digital or paper).

- **Learning Goals:**

  - Students learn about classes in machine learning.
  - Students plan a camera-controlled Snap! project by choosing classes and their actions.

- **Activity Plan:**

  - Students consider that a computer can recognize classes of images and think of a Snap! project that could be controlled by the camera input.

- **Standards:**

  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-IM-09:** Evaluate which human-centered design principles are present or missing in an existing computing technology.
  - **MS-PRO-PD-15:** Develop a program utilizing inclusive collaboration practices.

{anchor}`a4`

## Activity 4: Training Your ML Model

```{image} ../../../sparks/img/U4/lab02/TM-dog-class.png
:alt: "Teachable Machine with webcam images of someone create a 'dog' class"
:class: imageRight
```

- **Materials:** [Training Your ML Model](course:sparks/u4/l2/training-ml-model) student page

- **Prepare:**

  - Encourage students to bring any props necessary for recording training images for the classes needed by their project.

- **Learning Goals:**

  - Students learn that to train an image classifier, they must provide several model images from each class, allow the model to train, and test and refine the model as needed before they can use it.

- **Activity Plan:**

  - In Google's Teachable Machine, students set up classes and record model images for each class. They then train, refine, and export the model for use in Snap!.

- **Tips:**

  - Confirm that each student exports (and saves) their trained model before closing their Teachable Machine window.

- **Standards:**

  - **MS-ALG-PS-05:** Use an AI tool to generate outputs that assist in solving a computational problem.
  - **MS-ALG-ML-06:** Hypothesize how a machine learning model generates classifications or predictions.
  - **MS-ALG-ML-07:** Investigate ways to improve the accuracy of a machine learning model and reduce bias by refining the quality of examples and nonexamples in the training data.
  - **MS-ALG-ML-08:** Evaluate the features and limitations of a machine learning model.
  - **MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.
  - **MS-DAT-DC-21:** Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.
  - **MS-DAT-DC-24:** Analyze options to address a data quality issue.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.
  - **MS-DAT-IM-29:** Analyze how decisions made at different stages of working with data can lead to biased data, misleading conclusions, and compromised AI models.

{anchor}`a5`

## Activity 5: Importing Your ML Model

- **Materials:** [Importing Your ML Model](course:sparks/u4/l2/importing-model) student page and [Teachable Machine Snap! project](snap:sparks/prog/U4/lab02/teachable-machine.xml&editMode)

- **Prepare:**

  - Remember that the JavaScript extensions must be turned on in the Snap! settings menu in order for the starter project to work.

- **Learning Goals:**

  - Students learn that the imported trained model will make decisions based on probabilities.
  - Students learn that probabilities are the chance or likelihood that something will happen.

- **Activity Plan:**

  - Students import their model into the starter Snap! project, explore the key blocks, and discuss the probability thresholds they will use in their project.

- **Tips:**

  - Students may open the dropdown menu in the <img src="../../../img/blocks/item.png" alt="item (1) of {}" class="nopadtb"> block and need a reminder that it's possible to *type* a different item number into that first input slot.

- **Standards:**

  - **MS-ALG-PS-04:** Justify whether a problem is best solved using procedural instructions, rule-based logic, data-driven methods, or a combination of these approaches.
  - **MS-ALG-PS-05:** Use an AI tool to generate outputs that assist in solving a computational problem.
  - **MS-ALG-ML-06:** Hypothesize how a machine learning model generates classifications or predictions.
  - **MS-ALG-ML-08:** Evaluate the features and limitations of a machine learning model.
  - **MS-DAT-DC-21:** Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.
  - **MS-DAT-DC-24:** Analyze options to address a data quality issue.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.

{anchor}`a6`

## Activity 6: Building Your ML Project

- **Materials:** [Building Your ML Project](course:sparks/u4/l2/building-ml-project) student page

- **Prepare:**

  - It may be helpful to share an example project.

- **Learning Goals:**

  - Students learn how to use the predictions of a trained model to control their program.

- **Activity Plan:**

  - Students build the code to utilize the probabilities provide by the model to control their project.

- **Standards:**

  - **MS-ALG-PS-01:** Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.
  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-ALG-PS-04:** Justify whether a problem is best solved using procedural instructions, rule-based logic, data-driven methods, or a combination of these approaches.
  - **MS-ALG-PS-05:** Use an AI tool to generate outputs that assist in solving a computational problem.
  - **MS-ALG-ML-08:** Evaluate the features and limitations of a machine learning model.
  - **MS-PRO-PD-15:** Develop a program utilizing inclusive collaboration practices.
  - **MS-PRO-TR-19:** Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.
  - **MS-PRO-TR-20:** Refine a computing technology based on user feedback to improve its usability and accessibility.
  - **MS-DAT-DC-21:** Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-CS-02: Design projects that combine hardware and software components to collect and exchange data.** Collecting and exchanging data involves input, output, storage, and processing. When possible, students should select the hardware and software components for their project designs by considering factors such as functionality, cost, size, speed, accessibility, and aesthetics. For example, components for a mobile app could include accelerometer, GPS, and speech recognition. The choice of a device that connects wirelessly through a Bluetooth connection versus a physical USB connection involves a tradeoff between mobility and the need for an additional power source for the wireless device.
- **MS-ALG-PS-01: Design an algorithm that includes variables of multiple data types to solve a problem or express an idea.** Students should design and explain an algorithm that uses multiple variables with different data types (e.g., integers, string, Boolean) to solve a problem or express an idea. The algorithm should show how variables are created, updated, and used (e.g., tracking a score, storing a name, checking a true/false condition, responding to user input, calculating a result). Representations may be verbal, visual, physical, pseudocode, or block-based and should emphasize the logic and data changes rather than producing executable code.
- **MS-ALG-PS-03: Verify the accuracy of an algorithm for given inputs.** Students should test whether a given algorithm produces expected outputs for specific inputs by tracing steps or running the algorithm. For example, students could check whether a sorting algorithm correctly orders numbers or whether a set of instructions builds a shape as intended.
- **MS-ALG-PS-04: Justify whether a problem is best solved using procedural instructions, rule-based logic, data-driven methods, or a combination of these approaches.** Students should justify whether a problem is best solved using explicit step-by-step instructions, pattern-based rules, data-driven approaches, or a combination of these. Examples may include explaining why a procedural approach fits a fixed and predictable task (e.g., calculating a total score), why rule-based logic supports responsive or conditional behavior (e.g., enforcing game rules), or why a data-driven approach is appropriate when patterns are identified from collected data (e.g., recommending a song based on listening history). Students may also justify combining approaches when a solution requires both defined procedures and conditional or data-based decision-making. The emphasis is on evaluating and explaining the reasoning behind the chosen approach.
- **MS-ALG-PS-05: Use an AI tool to generate outputs that assist in solving a computational problem.** Students should use age-appropriate AI tools or prebuilt models to generate outputs that support solving a computational problem. Examples include generating text to brainstorm ideas, using image recognition to classify objects, or asking a chatbot for troubleshooting help. Students should focus on interpreting and assessing AI outputs, not building or programming AI systems. Students can validate teacher generated output without generating outputs themselves if students are prohibited from using generative AI.
- **MS-ALG-ML-06: Hypothesize how a machine learning model generates classifications or predictions.** Students should develop a hypothesis about how a machine learning model might be processing information based on the observed inputs and outputs of the model. Students should focus on forming credible, evidence-based inferences from experimentation and observation. For example, students might test an image classification tool by submitting several pictures of animals and, after noticing that it consistently labels striped animals as "tiger," hypothesize that the model is prioritizing visible patterns like stripes over other features such as size or habitat.
- **MS-ALG-ML-07: Investigate ways to improve the accuracy of a machine learning model and reduce bias by refining the quality of examples and nonexamples in the training data.** Students should test a machine learning model to evaluate the outputs, identify overrepresented or missing examples in the training data, and suggest improvements to increase accuracy or reduce bias. Students should focus on testing, interpreting results, and suggesting refinements based on evidence. For example, students might notice that a model misidentifies certain objects and propose adding more diverse examples, then retest to see if performance improves.
- **MS-ALG-ML-08: Evaluate the features and limitations of a machine learning model.** Students should examine machine learning model documentation, including model cards, to determine the model's features and limitations. Students should review information about the machine model, including (a) datasets used for training, including potential sources of bias; (b) the contexts or scenarios in which the model should or should not be used; (c) the computing power or time required for operation; and (d) potential risks, ethical concerns, privacy considerations, and recommendations for fair and responsible use. Students should evaluate the observable inputs and outputs of a machine learning model for utility and reliability. Students should focus on reviewing documentation and analysis, not implementation or debugging.
- **MS-ALG-IM-09: Evaluate which human-centered design principles are present or missing in an existing computing technology.** Students should analyze familiar computing technologies (e.g., websites, mobile apps, video games, school platforms, recommendation systems) to determine how human-centered design principles are reflected in their features. Students should identify evidence of empathy, accessibility, user needs, fairness, sustainability, and accountability and explain where these principles are effectively incorporated or overlooked. Students should consider how different users (e.g., multilingual users, users with disabilities, users with limited internet access) might experience the technology differently and evaluate the potential impacts of design choices. Students may suggest improvements to the computing technologies examined.
- **MS-PRO-PD-15: Develop a program utilizing inclusive collaboration practices.** Students should actively share ideas during planning, provide and receive constructive feedback in all stages of program development, and collaborate effectively on shared digital tools. Students should focus on productive teamwork and inclusive communication. Practicing equal participation, clear communication, and respect for others' contributions is appropriate.
- **MS-PRO-TR-19: Use systematic strategies to test, refine, and document changes to a computing technology to meet the intended purpose.** Students should select and implement a variety of techniques to find and fix errors, explain code, refine a user interface, and give and receive constructive feedback during code review. Appropriate techniques might include testing input and output, using watchers, testing individual procedures, or using AI to make suggestions for alignment with design specifications.
- **MS-PRO-TR-20: Refine a computing technology based on user feedback to improve its usability and accessibility.** Students should discuss user feedback with peers, consider the needs of diverse users, and identify which suggestions would most improve a computing technology's usability or accessibility. Students should focus on developing awareness of others' needs and incremental improvement.
- **MS-DAT-DC-21: Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.** Students should explain the difference between precision and granularity in data collection and evaluate how these choices affect data accuracy, storage requirements, and interpretation. Students should identify and explain situations in which higher precision or granularity might be more important. For example, students might compare tracking daily step counts (lower granularity, less storage) versus tracking steps every minute (higher granularity, more storage) or recording ages in years (lower precision) versus years and months (higher precision). Comparing medical monitoring data (requiring high precision and granularity for patient safety) with casual fitness tracking data (where lower precision and granularity are sufficient) is appropriate.
- **MS-DAT-DC-24: Analyze options to address a data quality issue.** Students should be able to identify common data quality issues, such as missing data and incorrect formatting, as well as investigate their causes. Students should also be able to develop multiple approaches for addressing data quality issues, such as deleting records with a lot of missing attributes, reformatting data that doesn't conform to expected values, or leaving the data as is. Students should evaluate the outcomes of each approach to addressing data quality and consider how removing data can introduce bias into a data set. Students should be focused on the human oversight of errors in data to prepare them to understand how decisions made by humans in the development of automation tools can impact others. Students can be provided with a data set to analyze.
- **MS-DAT-DI-25: Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.** Students should use spreadsheets or programming tools to identify relationships between different variables in a large dataset. Once a relationship is identified, it can be used to make a prediction. Students should critically analyze their predictions to see if they make sense for unknown conditions or input. Students should recognize that many artificial intelligence systems work by identifying relationships and making predictions.
- **MS-DAT-IM-29: Analyze how decisions made at different stages of working with data can lead to biased data, misleading conclusions, and compromised AI models.** Students should be able to recognize that decisions made during data collection, data processing, data analysis, and data presentation all involve human choices and that those choices can, often unintentionally, introduce bias or distort results. Students should examine simple examples to identify how limitations or assumptions at different stages can affect interpretations and conclusions and how those same limitations may influence the performance of AI models trained on the data. Students should be able to explain how these limitations shape conclusions and outcomes.
:::
