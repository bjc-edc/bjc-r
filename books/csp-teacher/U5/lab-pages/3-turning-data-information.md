# Lab 3: Turning Data into Information

:::{todo}
Does this page still needs edits to match student pages? --MF, 6/6/20
:::

This lab focuses on the remaining content of AP CSP Big Idea 3: Data. Students use existing online data visualization tools to identifying patterns in data and work collaboratively to draw conclusions and summarize their findings. Several AP-style self-check questions are included to help students extend their understanding to the type of questions likely to appear on the exam.

## Pacing

The 6 lab pages could be split across 3–6 days (**125–250 minutes**). Expected times to complete follow:

- 30–60 minutes (about 1 class period) on [Analyzing Global Health Data](course:csp/algorithms/turning-data-information/health-data)
- 10–20 minutes (\<1 class period) on [Self-Check: Big Data](course:csp/algorithms/turning-data-information/self-check)
- 30–60 minutes (about 1 class period) on [Importing and Accessing Data](course:csp/algorithms/turning-data-information/importing-data)
- 25–50 minutes (about 1 class period) on [Analyzing Data](course:csp/algorithms/turning-data-information/filtering-data)
- 20–40 minutes (\<1 class period) on [Visualizing Data](course:csp/algorithms/turning-data-information/visualizing-data)
- 10–20 minutes (\<1 class period) on [Metadata](course:csp/algorithms/turning-data-information/metadata)

## Prepare

- Students will be using a [Fertility rate vs. life expectancy](https://www.google.com/publicdata/explore?ds=d5bncppjof8f9_&ctype=b&strail=false&bcs=d&nselm=s&met_x=sp_dyn_le00_in&scale_x=lin&ind_x=false&met_y=sp_dyn_tfrt_in&scale_y=lin&ind_y=false&met_s=sp_pop_totl&scale_s=lin&ind_s=false&dimp_c=country:region&ifdim=country&tunit=Y&pit=1437710400000&ind=false&icfg&iconSize=0.5) visualization from Google on page 1. This page should load correctly, but check in advance that the site will be usable by students.

## Lab Pages

:::{todo}
Brian, do we need this commented out text? --MF, 12/30/21
:::

- **Page 1: Analyzing Health Data.**

  - **Learning Goals:**

    - Investigate and analyze a large data set.
    - Draw and summarize conclusions based on investigation and analysis of a large data set.
    - Understand the difference between correlation and causation.
    - Understand how a graphical visualization can make the data much easier to understand.

  - **Tips:**

    - You can find similar interactive data sets from Google at [google.com/publicdata/directory](https://www.google.com/publicdata/directory).

- **Page 2: Self-Check: Big Data.**

  - **Learning Goal:** Prepare for data questions on the AP CSP exam.
  - **Tip:** These questions are worth considering even for students not planning to take the exam.

- **Page 3: Importing and Accessing Data.**

  - **Learning Goals:**

    - Understand how selecting a row or column of a table gives a useful slice from the data.
    - Develop skill at using higher-order functions to extract information from a table.

  - **Tips:**

    - Figuring out how to report just one column of a table can be tricky for students. They'll need to map `item of` over their dataset. For example, ![map (item (1) of ()) over (cars)](../../../../img/5-algorithms/map-item-1-of-over-cars.png) reports just the MPG of every car in the CORGIS Cars CSV Library. The `map` function is simple to understand (e.g, add 3 to every item in the list, or take the fourth item of every record in the table), but it can take time and practice to learn when and how to use it. Encourage students to take that time by talking with their partner, referring back to [Unit 3 Lab 2 Page 5: Transforming Every List Item](course:csp/lists/contact-list/mapping-over-list) where they first learned `map`, and/or talking to other pairs.
    - After students design and answer their own questions, having them present their questions and solutions to the class will help everyone better appreciate the power of using higher-order functions (such as `map` and `keep`) to process data and better understand how to use them with a list of lists.
    - Note that when you import a CSV file into Snap!, you will get a table (a list of lists) because CSV files represent spreadsheets.&nbsp; If you have a one-dimensional list, export it as a TXT file (otherwise it will be interpreted as a list of one-item lists).&nbsp; When you drag it into Snap!, you'll get one big text string including newline characters; use `split () by (line)` to get the list of items.
    - There are two links available to students, one to the [CORGIS Datasets Project](https://corgis-edu.github.io/corgis/) and one to [Tableau Sample Data Sets](https://public.tableau.com/app/learn/sample-data?qt-overview_resources=1#qt-overview_resources). The datasets on the CORGIS site can all be downloaded directly as CSV files (necessary for Snap!). On Tableau, not all of the datasets are available as CSV files. Students may need to download a file (e.g., an XLSX file), open it in a spreadsheet program (e.g., they can import them into Google sheets), and save as or export into a CSV file before they get a file they can drag into Snap!.

- **Page 4: Analyzing Data.**

  - **Learning Goal:** Students should develop skill at reading and writing code with nested function calls.

  - **Tips:**

    - :::{todo}
      Cut from 2.4...
      :::

      **Pipe.** There are, in general, three ways to denote calling a bunch of reporters, each taking the result of the previous one as an input. We generally favor *nesting* function calls: f(g(x)). The trouble with nesting, for students, is that the function they see first in the code is called last -- it's the *innermost* function -- *g* in the f(g(x)) example -- that's called first.

      The `pipe` is just another representation of the same function calls, but with the one that's called first shown first. It'd be `pipe (x) (g) (f)` to compute f(g(x)).

      A third way to present the same idea is to use temporary variables to hold intermediate results:

      :::{comment}
      This image needs alt/title text if we keep it. --MF, 6/6/20
      :::

      ```{image} ../../../../img/2-complexity/divisors-sets.png
      :alt: "divisors of (number #) {script variables (numbers) (divisors); set (numbers) to (numbers from (1) to (number)); set (divisors) to (keep items ((number) divisible by ()?) from (numbers)); report (divisors)}"
      :class: indent
      ```

      Students can do whatever makes them comfortable, but they should give nesting a try, and give pipe a try, before they settle on sequential `set`s of temporary variables. But you can show them a page with the same function done all three ways, and they can use the sequential one to help them understand the other two.

- **Page 5: Visualizing Data.**

  - **Learning Goals:**

    - Understand the meaning and use of a histogram.
    - Become comfortable with the Snap! data analysis library's tools.

  - **Tips:**

    - These are complicated functions with many inputs. Get familiar with them yourself before students do this page.
    - This could be a good time to warn students against graphs whose vertical axis doesn't start at zero.
    - This lab was developed based on a video highlighting Snap! data science features by Jens Mönig, the creator of Snap!: [Snap! 5 Data Science](https://www.youtube.com/watch?v=6H8vK8Q5KeY) .

- **Page 6: Metadata.**

  - **Learning Goals:**

    - Understand the meaning of the term and several uses of metadata.
    - Prepare for metadata questions on the AP CSP exam.

  - **Tips:**

    - It could be interesting to have students get the metadata from some Instagram image.

## BJC Videos from UC Berkeley

:::{sidenote}
:size: big

**No YouTube access at your school?**

- [Data: Data and Information Part 1](http://scratch.mit.edu/discuss/youtube/lFuxCOoKgIw)
- [Data: Data and Information Part 2](http://scratch.mit.edu/discuss/youtube/00OFDh5xOq8)
- [Data: Data and Information Part 3](http://scratch.mit.edu/discuss/youtube/GDQgNm2VEpY)
- [Data: Big Data, Compression, Metadata](http://scratch.mit.edu/discuss/youtube/xG9WRxkLvlU)
- [Data: Metadata](http://scratch.mit.edu/discuss/youtube/smk_cAWeQ40)
:::

- [Data: Data and Information Part 1](https://www.youtube.com/watch?v=lFuxCOoKgIw&list=UUtbeOgl8fLn4275JXGRm9iw&index=35)
- [Data: Data and Information Part 2](https://www.youtube.com/watch?v=00OFDh5xOq8&list=UUtbeOgl8fLn4275JXGRm9iw&index=38)
- [Data: Data and Information Part 3](https://www.youtube.com/watch?v=GDQgNm2VEpY&list=UUtbeOgl8fLn4275JXGRm9iw&index=36)
- [Data: Big Data, Compression, Metadata](https://www.youtube.com/watch?v=xG9WRxkLvlU&list=UUtbeOgl8fLn4275JXGRm9iw&index=39)
- [Data: Metadata](https://www.youtube.com/watch?v=smk_cAWeQ40&list=UUtbeOgl8fLn4275JXGRm9iw&index=37)

## Solutions

The [Unit 5 Assessments and Solutions](https://teachers.bjc.berkeley.edu/pages/csp-unit-5-solutions) are available only to teachers. For access, please [sign up here](http://teachers.bjc.berkeley.edu/).

## Correlation with 2020 AP CS Principles Framework

:::{div}
:class: apStandards

### Computational Thinking Practices: Skills

- **2.B:** Implement an algorithm in a program.
- **5.B:** Explain how knowledge can be generated from data.
- **5.D:** Describe the impact of gathering data.

### Learning Objectives:

- **DAT-2.A:** Describe what information can be extracted from data. (5.B)
- **DAT-2.B:** Describe what information can be extracted from metadata. (5.B)
- **DAT-2.C:** Identify the challenges associated with processing data. (5.D)
- **DAT-2.D:** Extract information from data using a program. (2.B)
- **DAT-2.E:** Explain how programs can be used to gain insight and knowledge from data. (5.B)

### Essential Knowledge:

- **DAT-2.A.1:** *Information* is the collection of facts and patterns extracted from data.

- **DAT-2.A.2:** Data provide opportunities for identifying trends, making connections, and addressing problems.

- **DAT-2.A.3:** Digitally processed data may show correlation between variables. A correlation found in data does not necessarily indicate that a causal relationship exists. Additional research is needed to understand the exact nature of the relationship.

- **DAT-2.A.4:** Often, a single source does not contain the data needed to draw a conclusion. It may be necessary to combine data from a variety of sources to formulate a conclusion.

- **DAT-2.B.1:** *Metadata* are data about data. For example, the piece of *data* may be an image, while the *metadata* may include the date of creation or the file size of the image.

- **DAT-2.B.2:** Changes and deletions made to metadata do not change the primary data.

- **DAT-2.B.3:** Metadata are used for finding, organizing, and managing information.

- **DAT-2.B.4:** Metadata can increase the effective use of data or data sets by providing additional information.

- **DAT-2.B.5:** Metadata allow data to be structured and organized.

- **DAT-2.C.1:** The ability to process data depends on the capabilities of the users and their tools.

- **DAT-2.C.2:** Data sets pose challenges regardless of size, such as:

  - the need to clean data
  - incomplete data
  - invalid data
  - the need to combine data sources

- **DAT-2.C.3:** Depending on how data were collected, they may not be uniform. For example, if users entered data into an open field, the way they choose to abbreviate, spell, or capitalize something may vary from user to user.

- **DAT-2.C.4:** *Cleaning data* is a process that makes the data uniform without changing its meaning (e.g., replacing all equivalent abbreviations, spellings, and capitalizations with the same word).

- **DAT-2.C.5:** Problems of bias are often created by the type or source of data being collected. Bias is not eliminated by simply collecting more data.

- **DAT-2.C.6:** The size of a data set affects the amount of information that can be extracted from it.

- **DAT-2.C.7:** Large data sets are difficult to process using a single computer and may require parallel systems.

- **DAT-2.C.8:** Scalability of systems is an important consideration when working with data sets, as the computational capacity of a system affects how data sets can be processed and stored.

- **DAT-2.D.1:** Programs can be used to process data to acquire information.

- **DAT-2.D.2:** Tables, diagrams, text, and other visual tools can be used to communicate insight and knowledge gained from data.

- **DAT-2.D.4:** Data filtering systems are important tools for finding information and recognizing patterns in data.

- **DAT-2.D.5:** Programs such as spreadsheets help efficiently organize and find trends in information.

- **DAT-2.D.6:** Some processes that can be used to extract or modify information from data include the following:

  - transforming every element of a data set, such as doubling every element in a list, or extracting the parent's email from every student record
  - filtering a data set, such as keeping only the positive numbers from a list, or keeping only students who signed up for band from a record of all the students
  - combining or comparing data in some way, such as adding up a list of numbers, or finding the student who has the highest GPA
  - visualizing a data set through a chart, graph, or other visual representation

- **DAT-2.E.1:** Programs are used in an iterative and interactive way when processing information to allow users to gain insight and knowledge about data.

- **DAT-2.E.2:** Programmers can use programs to filter and clean digital data, thereby gaining insight and knowledge.

- **DAT-2.E.3:** Combining data sources, clustering data, and classifying data are parts of the process of using programs to gain insight and knowledge from data.

- **DAT-2.E.4:** Insight and knowledge can be obtained from translating and transforming digitally represented information.

- **DAT-2.E.5:** Patterns can emerge when data are transformed using programs.
:::
