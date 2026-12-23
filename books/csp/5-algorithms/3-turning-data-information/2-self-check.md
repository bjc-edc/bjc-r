# Self-Check: Big Data

:::{learn}
**On this page**, you will prepare for data questions on the AP exam.
:::

{ap-standard}`DAT-2.C.6, DAT-2.C.7, DAT-2.C.8`

The size of a data set affects the amount of information that can be extracted from it. The datasets you work with in this course are small compared to the "big data" used to look at trends in Internet searches, environmental research, or financial technology. Large data sets (billions or trillions of entries) are difficult to process using a single computer and may require parallel computing across multiple systems; scalability becomes an issue because the computational capacity of a system can impact how data sets can be processed and stored.

:::::{for-you-to-do}
1. {ap-standard}`DAT-2.A`

   These questions are similar to those you will see on the AP CSP exam.

   {anchor}`self-check-1`

   ::::{self-check}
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

   {anchor}`self-check-2`

   ::::{self-check}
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

   {anchor}`self-check-3`

   ::::{self-check}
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

   {anchor}`self-check-4`

   ::::{self-check}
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
:::::
