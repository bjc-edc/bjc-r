# Lab 3: Generative AI with n-Grams

Generative AI (abbreviated as GenAI) is a form of artificial intelligence that creates original content to meet a user's request by using models trained on patterns in large datasets of existing content. This lab explores an early form of GenAI: n-grams. An n-gram is a connected sequence of items (such as letters or musical notes) from an ordered set (such as a sentence or a song). For example, below are 1-grams, 2-grams, and 3-grams for the sentence "This is a sentence."

```{image} ../../../sparks/img/U4/lab04/this-is-a-sentence.png
:alt: "This is a sentence. Unigrams: This, is, a, sentence. Bigrams: This is, is a, a sentence. Trigrams: This is a, is a sentence."
:class: indent noshadow
```

Students reflect on text generation approaches in several offline activities before learning about n-grams and then using a Snap! GenAI project to create stories, songs, and art (as in the animation shown below where a user draws a pattern and the computer creates a similar pattern in the same style.

```{image} ../../../sparks/img/U4/lab04/ngram-drawing-example.gif
:alt: "Animation of a Snap! project. The user draws a picture, then the program generates a drawing in the style of the user's drawing."
:class: indent
```

## Pacing

This lab is designed for 3–7 class periods (**110–275 minutes**).

- [Activity 1: Generating Text](03-n-grams.md#a1): 10–30 minutes
- [Activity 2: How Does This Work?](03-n-grams.md#a2): 5–15 minutes
- [Activity 3: Build a Story](03-n-grams.md#a3): 10–25 minutes
- [Activity 4: Setting Up n-grams](03-n-grams.md#a4): 10–25 minutes
- [Activity 5: The Generation Algorithm](03-n-grams.md#a5): 20–40 minutes
- [Activity 6: Generate a Story](03-n-grams.md#a6): 20–40 minutes
- [Activity 7: Generate a Song](03-n-grams.md#a7): 10–25 minutes
- [Activity 8: Generate a Drawing](03-n-grams.md#a8): 10–25 minutes

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Generating Text

- **Materials:** [Generating Text](course:sparks/u4/l3/generating-text) student page

- **Prepare:**

  - Skim the student page and decide how you will structure discussion: in pairs, small groups, or as a class.

- **Learning Goals:**

  - Students begin considering the complexity of the problem of generating language.

- **Activity Plan:**

  - Students first reflect on the writing style of their favorite authors or songwriters. (5–15 minutes minutes)
  - They then consider practical and ethical considerations of GenAI: how a computer could use data from existing content to generate new content, impacts of GenAI, and the "feel" of computer-generated content. (5‐15 minutes)

- **Tips:**

  - If you look online, you can probably find a few quizzes about distinguishing text from Shakespeare and Taylor Swift—it's harder than you might think! Students may enjoy this.
  - This is not meant to be a comprehensive discussion but just a taste of the problem of content generation to help students see that generating new content is a difficult computational problem. Students are not expected to come up with any "answers" but may have thought about trying to mimic their favorite artists and may share interesting insights about how different artists use language.
  - If a student doesn't resonate with authors or songwriters and wants to think about visual artists, feel free to let them explore that as well—this lab incorporates image generation too.

- **Standards:**

  - **MS-ALG-ML-06:** Hypothesize how a machine learning model generates classifications or predictions.
  - **MS-ALG-IM-10:** Examine evidence of beneficial and harmful impacts, ethical issues, and biases of algorithms encountered in daily life.

{anchor}`a2`

## Activity 2: How Does Text Generation Work?

- **Materials:** [How Does Text Generation Work?](course:sparks/u4/l3/how-does-this-work) student page

- **Prepare:**

  - As with Activity 1, consider the format of discussion before class.

- **Learning Goals:**

  - Students become familiar with the story generation project they will soon use in Snap!.
  - Students reflect on how a story generation project might work and on the sensibility of a generated story.

- **Activity Plan:**

  - Students view and discuss a preview of the story generator project they will soon explore in Snap!. (5–15 minutes)

- **Standards:**

  - **MS-ALG-ML-06:** Hypothesize how a machine learning model generates classifications or predictions.

{anchor}`a3`

## Activity 3: Build a Story

- **Materials:** [Build a Story](course:sparks/u4/l3/build-a-story-game) student page

- **Prepare:**

  - The instructions for this activity are long, but the concept is simple. Review the student page as you plan your lesson and consider how you will present the instructions to your students (eg, having then read vs. explaining the process to them). The key idea is to build a story by each adding one word while only reading the last two; that is, each next person will reads the last two words of the story so far, adds a third word, folds over the first word they read, and passes the paper.

- **Learning Goals:**

  - Students reflect on how they use data and context to select the next candidate word in a story and on how computers might do the same thing.

- **Activity Plan:**

  - Students co-create a story. (5–15 minutes)
  - Students reflect on the process of creating the story and how a computer might generate a story.(5–10 minutes)

- **Standards:**

  - **MS-ALG-ML-06:** Hypothesize how a machine learning model generates classifications or predictions.

{anchor}`a4`

## Activity 4: Setting Up n-grams

- **Materials:** <img src="../../../sparks/img/U4/lab04/this-is-a-sentence.png" alt="This is a sentence. Unigrams: This, is, a, sentence. Bigrams: This is, is a, a sentence. Trigrams: This is a, is a sentence." class="imageRight noshadow">

  - [Setting Up n-grams](course:sparks/u4/l3/setting-up-n-grams) student page
  - [n-gram Table](https://go.edc.org/NgramAlg)

- **Prepare:**

  - You may wish to project or print copies of the [n-gram Table](https://go.edc.org/NgramAlg) provided in the student page.

- **Learning Goals:**

  - Students learn about n-grams: how to identify them and how to use them to identify candidate next words in a new story.

- **Activity Plan:**

  - Students consider learn to identify 1-grams, 2-grams, and 3-grams in a story. (5–10 minutes)
  - Students predict the number of 5-grams for a story by counting the number of 1-grams, 2-grams, and 3-grams for that story and then identify candidate next words after specific 2-grams. (5–15 minutes)

- **Standards:**

  - None covered in this activity since it formally introduces the n-gram technique taught in the remainder of this lab.

{anchor}`a5`

## Activity 5: The Generation Algorithm

- **Materials:** [The Generation Algorithm](course:sparks/u4/l3/the-algorithm) student page

- **Prepare:**

  - You may wish to have the [n-gram Table](https://go.edc.org/NgramAlg) table available again today.
  - You may wish to review the student page and consider how to want to organize the class for the various discussion prompts. For this activity, you may wish to have students work in pairs and then bring the class together to discuss some of the questions at the end.

- **Learning Goals:**

  - Students develop an algorithm for using n-grams to generate the next word of a story.

- **Activity Plan:**

  - Students are guided through decisions about each next word of the story, reflecting on the process as they go. (20–40 minutes)

- **Standards:**

  - **MS-ALG-PS-02:** Model a given algorithm with a flowchart or pseudocode that includes a combination of control structures and procedures.

{anchor}`a6`

## Activity 6: Generate a Story

- **Materials:** [Generate a Story](course:sparks/u4/l3/generate-a-story) student page

- **Prepare:**

  - This page introduces a [Snap! project](snap:sparks/prog/U4/lab03/n-gram.xml&editMode) that students analyze as they explore this implementation of the n-gram story-generating algorithm. Review the student page as you explore how the code works before leading this activity.

- **Learning Goals:**

  - Students examine code for a story generator to appreciate how the algorithm for generating a next word works with a larger dataset.

- **Activity Plan:**

  - Students review n-grams by predicting the number of 1-grams, 2-grams, and 3-grams for a story with 10,099 words.(5–10 minutes)
  - They then load a Snap! project and explore the code inside by getting the know the code, predicting its behavior, and considering advantages and disadvantages of the algorithm. (20–40 minutes)

- **Standards:**

  - **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
  - **MS-ALG-PS-05:** Use an AI tool to generate outputs that assist in solving a computational problem.
  - **MS-ALG-ML-08:** Evaluate the features and limitations of a machine learning model.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
  - **MS-DAT-DC-23:** Use a computational tool to sort, filter, group, and summarize structured data.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.

{anchor}`a7`

## Activity 7: Generate a Song

- **Materials:** [Generate a Song](course:sparks/u4/l3/generate-a-song) student page

- **Prepare:**

  - Consider whether you want to use the "If There Is Time" exercise at the end of the activity to wrap up the class.

- **Learning Goals:**

  - Students extend their understanding of the n-gram story-generating algorithm to using n-grams to generate a song.

- **Activity Plan:**

  - Students revisit the key concepts of this algorithm in the context of song generation. (10–25 minutes)

- **Standards:**

  - **MS-ALG-PS-05:** Use an AI tool to generate outputs that assist in solving a computational problem.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.

{anchor}`a8`

## Activity 8: Generate a Drawing

- **Materials:** [Generate a Drawing](course:sparks/u4/l3/generate-a-drawing) student page

- **Learning Goals:**

  - Students consider how the same next-token-generating algorithm can be modified to generate images.

- **Activity Plan:**

  - Students explore the code for image generation, reflecting on the n-grams used in this context. (10–25 minutes)

- **Standards:**

  - **MS-ALG-PS-05:** Use an AI tool to generate outputs that assist in solving a computational problem.
  - **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **MS-ALG-PS-02:** Model a given algorithm with a flowchart or pseudocode that includes a combination of control structures and procedures.
- **MS-ALG-PS-03:** Verify the accuracy of an algorithm for given inputs.
- **MS-ALG-PS-05:** Use an AI tool to generate outputs that assist in solving a computational problem.
- **MS-ALG-ML-06:** Hypothesize how a machine learning model generates classifications or predictions.
- **MS-ALG-ML-08:** Evaluate the features and limitations of a machine learning model.
- **MS-ALG-IM-10:** Examine evidence of beneficial and harmful impacts, ethical issues, and biases of algorithms encountered in daily life.
- **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.
- **MS-DAT-DC-23:** Use a computational tool to sort, filter, group, and summarize structured data.
- **MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.
:::
