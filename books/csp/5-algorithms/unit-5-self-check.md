# Lab 1: Search Algorithms and Efficiency

::::{self-check}
:standard: "AAP-2.P part b, AAP-2.P.2"

:::{div}
:class: additional-info

from [**Lab 1, Page 3**](1-searching-lists/3-spell-checker.md#self-check-1)
:::

In order to use a binary search, the data must be...

:::{choice} binary
All data in a computer are represented using binary (ones and zeros), but that has nothing to do with binary searches, which compare against the middle value to choose which of two halves to eliminate.
:::

:::{choice} sorted
:correct:

Correct! If the data are sorted, then comparing to the middle value will give you good information about which half of the data to keep.
:::

:::{choice} unsorted
If the data are unsorted, you can't be sure that everything before or everything after the middle value can be eliminated.
:::

:::{choice} linear
"Linear" is the name of another search algorithm, not a property of the data.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 3**](1-searching-lists/3-spell-checker.md#self-check-2)
:::

Which of the following questions can be answered with a binary search, assuming the data are sorted? Check all that apply:

:::{choice} What is my friend Rasheed's phone number?
:correct:

Correct! You are searching for **one** phone number in the list.
:::

:::{choice} Give me a list of all the Beyoncé songs.
We have to find **all** the Beyoncé songs, not just one.
:::

:::{choice} Tell me if bread is on my shopping list.
:correct:

Correct! You are searching for **one** item in the list.
:::

:::{choice} Who in my contact list lives on Grand Avenue?
Your contact list is probably **sorted by name**, not by address. Also, there may be **more than one** person who lives on Grand Avenue.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 5**](1-searching-lists/5-categorizing-algorithms.md#self-check-1)
:::

The table below shows the computer time it takes to complete various tasks on the data of different sized towns.

:::{div}
:class: bjc-table bordered center standard

<table>
<tr><th scope="col">Task</th><th scope="col">Small Town<br>(population 1,000)</th><th scope="col">Mid-sized Town<br>(population 10,000)</th><th scope="col">Large Town<br>(population 100,000)</th></tr>
<tr><th scope="row">Entering Data</th><td>2 hours</td><td>20 hours</td><td>200 hours</td></tr>
<tr><th scope="row">Backing up Data</th><td>0.5 hours</td><td>5 hours</td><td>50 hours</td></tr>
<tr><th scope="row">Searching through Data</th><td>5 hours</td><td>15 hours</td><td>25 hours</td></tr>
<tr><th scope="row">Sorting Data</th><td>0.01 hour</td><td>1 hour</td><td>100 hours</td></tr>
</table>
:::

Based on the information in the table, which of the following tasks is likely to take the ***longest*** amount of time when scaled up for a city of population 1,000,000.

:::{choice} Entering data
As the population size is multiplied by 10, the time needed for entering data is also multiplied by 10, so for a population of 1,000,000, it should take about 10×200=2000 hours.
:::

:::{choice} Backing up data
As the population size is multiplied by 10, time needed for backing up data is multiplied by 10, so for a population of 1,000,000, it should take about 10×50=500 hours.
:::

:::{choice} Searching through data
Searching through the data seems to go up by about 10 hours each time the population is multiplied by 10, so for a population of 1,000,000, it should take about 35 hours.
:::

:::{choice} Sorting data
:correct:

Correct! As the population size is multiplied by 10, the time needed for the sorting of data is multiplied by 100. So, for a population of 1,000,000, it should take about 100×100=10,000 hours.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 6**](1-searching-lists/6-heuristics.md#self-check-1)
:::

In which of the following problems is a heuristic solution appropriate?

:::{choice} Find the biggest item in a list.
We can find the solution to this problem in polynomial time.
:::

:::{choice} Find the best combination of ingredients for spaghetti sauce.
There is no perfect (correct) solution to this problem because different people have different tastes.
:::

:::{choice} Playing chess.
:correct:

Correct! This is a good example because there is a solution (a way to determine the outcome of a perfectly played game), the solution can't be found in polynomial time, and an approximate solution would be helpful.
:::

:::{choice} Find the combination to a lock with *n* numbers.
There is no possibility of a heuristic because it's not helpful to have an almost correct combination (an approximate solution).
:::
::::

::::{self-check}
:standard: "CSN-2.A part b, CSN-2.A.5"

:::{div}
:class: additional-info

from [**Lab 1, Page 8**](1-searching-lists/8-sequential.md#self-check-1)
:::

How long will this *sequential* program take to run?

```{image} ../../../img/5-algorithms/quizlet-sequential.png
:alt: "wait (6), wait (4), wait (8)"
:class: indent
```

:::{choice} 18
:correct:

Correct!
:::

:::{choice} 8
A sequential solution takes as long as the sum of the run times of all of its steps.
:::

:::{choice} 4
A sequential solution takes as long as the sum of the run times of all of its steps.
:::

:::{choice} 6
A sequential solution takes as long as the sum of the run times of all of its steps.
:::
::::

::::{self-check}
:standard: "CSN-2.A part b, CSN-2.A.6"

:::{div}
:class: additional-info

from [**Lab 1, Page 8**](1-searching-lists/8-sequential.md#self-check-2)
:::

How long will this *parallel* program take to run?

```{image} ../../../img/5-algorithms/quizlet-parallel-1.png
:alt: "broadcast (go) and wait, wait (6) secs"
:class: indent
```

```{image} ../../../img/5-algorithms/quizlet-parallel-2.png
:alt: "when I receive (go): wait (4) secs"
:class: indent
```

```{image} ../../../img/5-algorithms/quizlet-parallel-3.png
:alt: "when I receive (go): wait (8) secs"
:class: indent
```

:::{choice} 18
The two `when I receive` tasks happen in parallel, not one after the other.
:::

:::{choice} 8
The longest parallel time does matter, but it's not the only thing that contributes to the total time.
:::

:::{choice} 6
`Broadcast and wait` waits until all the tasks that it started have finished.
:::

:::{choice} 14
:correct:

Correct!
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 8**](1-searching-lists/8-sequential.md#self-check-3)
:::

What is the *speedup* for this parallel solution when compared to the sequential solution?

- Sequential solution: ![wait (6), wait (4), wait (8)](../../../img/5-algorithms/quizlet-sequential.png)
- Parallel solution: ![broadcast (go) and wait, wait (6) secs](../../../img/5-algorithms/quizlet-parallel-1.png) ![when I receive (go): wait (4) secs](../../../img/5-algorithms/quizlet-parallel-2.png) ![when I receive (go): wait (8) secs](../../../img/5-algorithms/quizlet-parallel-3.png)

:::{choice} $\frac{18}{14}$
:correct:

Correct!
:::

:::{choice} $\frac{14}{18}$
Speedup is calculated by dividing the sequential time by the parallel time.
:::

:::{choice} $\frac{18}{6}$
`Broadcast and wait` waits until all the tasks that it started have finished.
:::

:::{choice} $\frac{18}{8}$
The longest parallel time does matter, but it's not the only thing that contributes to the total parallel time.
:::
::::

## Lab 3: Turning Data into Information

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 3, Page 2**](3-turning-data-information/2-self-check.md#self-check-1)
:::

Scientists studying birds often attach tracking tags to migrating birds. For each bird, the following data is collected regularly at frequent intervals:

- Date and time
- Latitude and Longitude
- Altitude
- Temperature

Which of the following questions about a particular bird could ***not*** be answered using ***only*** the data gathered from the tracking tags.

:::{choice} Approximately how much time does the bird spend in the air and on the ground?
This could be determined from the “Altitude” data.
:::

:::{choice} Does the bird travel in groups with other tracked birds?
This could be determined from the “Latitude and Longitude” data.
:::

:::{choice} Is the migration path of the bird affected by temperature patterns?
This could be determined from the “Temperature” data.
:::

:::{choice} What are the effects of industrial pollution on the migration path of the bird?
:correct:

Correct, there is no data collected on pollution in the bird’s environment.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 3, Page 2**](3-turning-data-information/2-self-check.md#self-check-2)
:::

Using computers, researchers often search large data sets to find interesting patterns in the data. Which is of the following is ***not*** an example where searching for patterns is needed to gather desired information?

:::{choice} An online shopping company analyzing customers purchase history to recommend new products.
This is an example of searching for patterns to gather desired information.
:::

:::{choice} A high school analyzing student attendance records to determine which students should receive a disciplinary warning.
:correct:

Correct, there is no need here for pattern analysis, just sorting the data to get a list of students with poor attendance records.
:::

:::{choice} A credit scoring company analyzing purchase history of clients to identify cases of identity theft.
This is an example of searching for patterns to gather desired information.
:::

:::{choice} A college analyzing high school students’ GPA and SAT scores to assess their potential college success.
This is an example of searching for patterns to gather desired information.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 3, Page 2**](3-turning-data-information/2-self-check.md#self-check-3)
:::

A car hailing company uses an app to track the travel trends of its customers. The data collected can be filtered and sorted by *geographic location*, *time and date*, *miles traveled*, and *fare charged for the trip*. Which of the following is ***least*** likely to be answerable using ***only*** the trends feature?

:::{choice} What time of the day is the busiest for the company at a given city.
Filtering by geographic location and sorting through time information would yield this information.
:::

:::{choice} From which geographical location do the longest rides originate.
Sorting through miles traveled and noting geographic location would yield this information.
:::

:::{choice} How is competition with the local cab companies affecting business in a given district.
:correct:

Correct, there is no information on the competition available in the data collected.
:::

:::{choice} How much money was earned by the company in a given month.
Filtering by date and summing up fares charged would yield this information.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 3, Page 2**](3-turning-data-information/2-self-check.md#self-check-4)
:::

An online music download company stores information about song purchases made by its customers. Every day, the following information is made publicly available on a company website database.

- The day and date of each song purchased.
- The title of the song.
- The cities where customers purchased each song.
- The number of times each song was purchased in a given city.

An example portion of the database is shown below. The database is sorted by date and song title.

:::{div}
:class: bjc-table bordered

| Day and Date | Song Title | City | Number of Times Purchased |
| --- | --- | --- | --- |
| Mon 07/10/17 | Despacito | Boston, MA | 117 |
| Mon 07/10/17 | Malibu | Chicago, IL | 53 |
| Mon 07/10/17 | Malibu | New York, NY | 197 |
| Mon 07/10/17 | Bad Liar | Anchorage, AK | 11 |
| Tue 07/11/17 | Despacito | San Diego, CA | 241 |
:::

Which of the following ***cannot*** be determined using only the information in the database?

:::{choice} The song that is purchased the most in a given week.
This information can be found by summing all the purchases of every song in a given week.
:::

:::{choice} The city with the fewest purchases on a particular day.
This information can be found by summing all the purchases of every city on a given day.
:::

:::{choice} The total number of cities in which a certain song was purchased in a given month.
This information can be found by listing the cities for all the purchases of a given song in a given month.
:::

:::{choice} The total number of songs purchased by a particular customer during the course of a given year.
:correct:

Correct, there is no data publicly displayed on individual customers.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 3, Page 6**](3-turning-data-information/6-metadata.md#self-check-1)
:::

A new mobile phone company—unbeknownst to its customers—periodically records random snippets of their conversations and considers the recordings as data. In addition, it collects the following metadata on the conversations:

- The start and end time of the conversation
- The phone numbers of the users in the conversation
- The GPS locations of the users in the conversation

For which of the following goals would it be more useful to analyze the ***data*** instead of the ***metadata***?

:::{choice} To determine if any of its users was present at the time and place of a crime.
For this purpose, GPS and time information (in the metadata) would be more useful.
:::

:::{choice} To determine the time of day the app is used most frequently in a certain geographic location.
For this purpose, GPS and time information (in the metadata) would be more useful.
:::

:::{choice} To determine the language most commonly used in user conversations.
:correct:

Correct. For this purpose, the conversation data itself would be analyzed.
:::

:::{choice} To determine the most active users of the app for a given year.
For this purpose, user phone numbers and time information (in the metadata) would be more useful.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 3, Page 6**](3-turning-data-information/6-metadata.md#self-check-2)
:::

Which of the following is ***not*** an example of *metadata*?

:::{choice} Data about a digital image describing the size of the image, image resolution, color depth, and when the image was created.
This is an example of data about data.
:::

:::{choice} Data about a text document containing information about the length of the document, its author, the date the document was written, and a short summary of the content.
This is an example of data about data.
:::

:::{choice} Data about a pack of wolves describing their habitat, hunting habits, diet, and sleep cycles.
:correct:

Correct. Data about wolves is not data about data.
:::

:::{choice} Data about a web page containing a description of page content and a list of key words linked to the content.
This is an example of data about data.
:::
::::
