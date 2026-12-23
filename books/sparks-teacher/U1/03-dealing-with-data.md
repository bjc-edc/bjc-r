# Lab 3: Dealing with Data

After their first introduction to Snap! and functional programming, students begin to use *lists* to store cleaned qualitative data. Students begin with offline tasks: defining a research question, collecting data from classmates, and clean the data. They then input the cleaned data into Snap!, create a pictograph visualization, and communicate their results to the class. In this lab, students extend their understanding about lists from merely editing existing lists as they did in the previous lab to creating a list of their own.

:::{todo}
Do we need to discuss the command block here? --MF
:::

## Pacing

This lab is designed for 2–4 class periods (**75–160 minutes**).

- [Daily Activity: Computing in the News](03-dealing-with-data.md#da) 5–15 minutes each day
- [Activity 1: Gathering Data](03-dealing-with-data.md#a1): 25–50 minutes
- [Activity 2: Visualizing Data](03-dealing-with-data.md#a2): 40–80 minutes

{anchor}`da`

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

{anchor}`a1`

## Activity 1: Gathering Data.

- **Materials:**

  - [Gathering Data](course:sparks/u1/l3/gathering-data) student page

    :::{comment}
    OLD: [Gathering Data Google Doc](https://docs.google.com/document/d/1VuO_6s7nNFH9ll4AICPuKGXVFTH-xOVxOLPiN61bMDw/edit)
    :::

  - :::{comment}
    Why is this worksheet collecting names? Do we need them? --MF
    :::

    [Data Collection Worksheet Google Doc](https://docs.google.com/document/d/1urD1kAT2Lkdd7WvduTLUQEkiyXHeG4mU89oMzVxlvmc/edit)

- **Prepare:**

  - Decide how you will have students collect their data. (A couple of options are in the "Tips" section below.)

- **Learning Goals:**

  - Practice defining a research question and collecting data.
  - Learn how to clean data.

- **Activity Plan:**

  - Students begin by deciding on a survey-like question to research. Examples are provided in the student materials.
  - Students collect their data on paper with the Data Collection Worksheet or on the computer by using a Google Form.
  - Students clean their data so it can be processed by a computer.

- **Tips:**

  - If you have time, you might help students create a Google Form to collect their data so that respondents can answer anonymously and the data will be organized neatly.
  - The data cleaning process requires decision making. Students may have to decide, for example, whether to count "electric guitar" and "acoustic guitar" as the same category ("guitar") or as two separate categories. Some of that decision making process may depend on the number of responses or on the knowledge of the student-researcher about the topic (in this example, their knowledge of guitars).
  - As students are cleaning data collected from other students, you may wish to point out that the data cleaning process isn't necessarily about correcting mistakes (although it can include that); it's about resolving the natural variation in responses to open-ended questions.

- **Standards:**

  - **(CSTA 2017) 2-DA-08:** Collect data using computational tools and transform the data to make it more useful and reliable.
  - **(CSTA 2017) 2-IC-22:** Collaborate with many contributors through strategies such as crowdsourcing or surveys when creating a computational artifact.
  - **(Partial coverage) MS-DAT-DC-21:** Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.
  - **MS-DAT-DC-24:** Analyze options to address a data quality issue.

{anchor}`a2`

## Activity 2: Visualizing Data.

- **Materials:** [Visualizing Data](course:sparks/u1/l3/visualizing-data) student page

  :::{comment}
  OLD: [Visualizing Data Google Doc](https://docs.google.com/document/d/1YPgCgv52TTOllUaAOJoTeHFAPXaHo7RlmHUi80wmX78/edit)
  :::

- **Prepare:**

  - Before moving on to this activity, verify that each student has a cleaned list of responses to their research question.

- **Learning Goals:**

  - Use lists to store data.
  - Process data using various operations.
  - Create a pictograph visualization.
  - Communicate research results.

- **Activity Plan:**

  - Students enter their cleaned data into Snap! as a list.
  - Students use Snap! to process the data into a list counting the number of similar responses.
  - Students create a pictograph of their data and describe the results.
  - Students share their results with the class or in small groups.

- **Tips:**

  - In Snap!, if you shift-click on the arrows at the end of the `list` block, you can add or remove *three* input slots at a time instead of just one.
  - If your students cleaned their data in spreadsheet software, they can export/save the data as a CSV file and drag it into Snap! window to import the data.
  - You may find [Emoji Finder](https://emojifinder.com/) helpful for finding a good emoji. After copying it, you can use your computer's standard keyboard shortcut to paste it into Snap!.
  - Variables are not introduced yet intentionally—as part of the functional-programming research goal—so that students are able to focus on functions and data.

- **Standards:**

  - **(CSTA 2017) 2-DA-08:** Collect data using computational tools and transform the data to make it more useful and reliable.
  - **MS-DAT-DC-23:** Use a computational tool to sort, filter, group, and summarize structured data.
  - **(Partial coverage) MS-DAT-DI-25:** Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.
  - **(Partial coverage) MS-DAT-DI-26:** Create data visualizations to show how different design choices can impact the interpretation of the same data.

## Correlation with CSTA Standards

::::{div}
:class: Standards

- **(CSTA 2017) 2-DA-08: Collect data using computational tools and transform the data to make it more useful and reliable.** As students continue to build on their ability to organize and present data visually to support a claim, they will need to understand when and how to transform data for this purpose. Students should transform data to remove errors, highlight or expose relationships, and/or make it easier for computers to process. The cleaning of data is an important transformation for ensuring consistent format and reducing noise and errors (e.g., removing irrelevant responses in a survey). An example of a transformation that highlights a relationship is representing males and females as percentages of a whole instead of as individual counts.

- **(CSTA 2017) 2-IC-22: Collaborate with many contributors through strategies such as crowdsourcing or surveys when creating a computational artifact.** Crowdsourcing is gathering services, ideas, or content from a large group of people, especially from the online community. It can be done at the local level (e.g., classroom or school) or global level (e.g., age-appropriate online communities, like Scratch and Minecraft). For example, a group of students could combine animations to create a digital community mosaic. They could also solicit feedback from many people though use of online communities and electronic surveys.

  :::{todo}
  I do wonder if we might need to cover 2-IC-22 a little more deeply than we have in U1 later in another unit... --MF, 3/1/22
  :::

- **(Partial coverage) MS-DAT-DC-21: Evaluate how different levels of precision and granularity in data collection affect accuracy, storage, and analysis.** Students should explain the difference between precision and granularity in data collection and evaluate how these choices affect data accuracy, storage requirements, and interpretation. Students should identify and explain situations in which higher precision or granularity might be more important. For example, students might compare tracking daily step counts (lower granularity, less storage) versus tracking steps every minute (higher granularity, more storage) or recording ages in years (lower precision) versus years and months (higher precision). Comparing medical monitoring data (requiring high precision and granularity for patient safety) with casual fitness tracking data (where lower precision and granularity are sufficient) is appropriate.

- **MS-DAT-DC-23: Use a computational tool to sort, filter, group, and summarize structured data.** Students should use a spreadsheet or other age-appropriate computational tool to apply basic operations such as sorting, filtering, grouping, and calculating simple summaries (e.g., counts, averages) on a structured dataset. Students can work with a pre-existing data set of a grade-level-appropriate size. Students should explain why they are using each operation and how it helps answer their data question (e.g., "I am filtering the data to show only results from 2023 so I can analyze recent trends," "I am grouping by product type and calculating total sales to find our best-selling category.")

- **MS-DAT-DC-24: Analyze options to address a data quality issue.** Students should be able to identify common data quality issues, such as missing data and incorrect formatting, as well as investigate their causes. Students should also be able to develop multiple approaches for addressing data quality issues, such as deleting records with a lot of missing attributes, reformatting data that doesn't conform to expected values, or leaving the data as is. Students should evaluate the outcomes of each approach to addressing data quality and consider how removing data can introduce bias into a data set. Students should be focused on the human oversight of errors in data to prepare them to understand how decisions made by humans in the development of automation tools can impact others. Students can be provided with a data set to analyze.

- **(Partial coverage) MS-DAT-DI-25: Use a computational tool to identify relationships among variables in a dataset and make a classification or prediction.** Students should use spreadsheets or programming tools to identify relationships between different variables in a large dataset. Once a relationship is identified, it can be used to make a prediction. Students should critically analyze their predictions to see if they make sense for unknown conditions or input. Students should recognize that many artificial intelligence systems work by identifying relationships and making predictions.

- **(Partial coverage) MS-DAT-DI-26: Create data visualizations to show how different design choices can impact the interpretation of the same data.** Students should generate multiple visualizations for the same data to highlight a key insight they discovered. Students should critically analyze whether the different visualizations are equally clear and accurate, visually appealing, and accessible to all people, including those with visual or auditory disabilities. Students should also critically analyze the visualizations to see if they convey the same message despite different design choices. Students can use representations other than visual to communicate insights from data. Students can work with pre-existing data.
::::
