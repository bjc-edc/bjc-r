# Analyzing Global Health Data

:::{todo}
Tim points out that we are missing an "In this lab" on this first page of the lab. --MF, 5/23/20
:::

:::{learn}
**On this page**, you will learn how data visualization can help people understand data.
:::

Large data sets can be overwhelming to analyze, but software tools can help people extract information, identify trends, make connections, and solve problems with data. Software programs, such as the graph below from Gapminder.org can allow you to process data interactively to gain insight and knowledge.

::::{for-you-to-do}
```{image} ../../../../img/icons/talk-with-your-partner.png
:alt: "Talk with Your Partner"
:class: imageRight
```

1. :::{sidenote}
   :size: big

   For more options or if the interactive graph doesn't work on this page, you can [view it on gapminder.org](https://www.gapminder.org/tools/#$ui$chart$showForecastOverlay:false&pauseBeforeForecast:false;;&model$markers$bubble$encoding$y$data$concept=children_per_woman_total_fertility&source=fasttrack&space@=geo&=time;;&scale$domain:null&zoomed:null&type:null;;&x$data$concept=lex&space@=geo&=time;;&scale$domain:null&zoomed:null&type:null;;&frame$speed:100;;;;;&chart-type=bubbles&url=v2).

   <span class="small">Gapminder is free to use under a CC-BY license on [gapminder.org](https://www.gapminder.org/free-material/).</span>
   :::

   **Explore** the following interactive data set.

   1. What does each point represent?

   2. What does each axis represent?

   3. What do the colors represent? Reveal a hint about the colors.

      :::{dropdown} Reveal a hint about the colors.
      <span class="small">Try the buttons to the right of the graph for more information.</span>
      :::

   4. What does the size of each point indicate?

   5. What does the slider at the bottom do?

   :::{iframe} https://www.gapminder.org/tools/?embedded=true#$ui$chart$showForecastOverlay:false&pauseBeforeForecast:false;;&model$markers$bubble$encoding$y$data$concept=children_per_woman_total_fertility&source=fasttrack&space@=geo&=time;;&scale$domain:null&zoomed:null&type:null;;&x$data$concept=lex&space@=geo&=time;;&scale$domain:null&zoomed:null&type:null;;&frame$speed:100;;;;;&chart-type=bubbles&url=v2
   :width: 100%
   :title: "Fertility v. Life Expectancy Data Visualizer"
   :::

2. ```{image} ../../../../img/icons/talk-with-your-partner-mini.png
   :alt: "Talk with Your Partner"
   :class: imageRight
   ```

   **Analyze** the data. In the interactive graph above, click the play button in the lower-left or move the slider at the bottom. Discuss the following:

   1. What does this interactive data set tell you about global trends in life expectancy over time (on average)?
   2. What about global trends in fertility over time (on average)?

3. {ap-standard}`DAT-2.E, DAT-2.E.3 clustering only`

   Looking at clusters in the data can help you gain insight and knowledge.

   1. Move the slider to around 1960, and describe the meaning of the cluster of yellow data points in the lower right. What does this tell you about trends in about this region of the world at that time?
   2. Move the slider to 2023 (all the way to the right), and describe the meaning of the cluster of blue data points in the upper left. What does this tell you about trends in about this region of the world at that time?
   3. Move the slider back and forth across time, and select one country that follows a path that is interesting to you. Describe what this tells you about the life expectancy and fertility of this country over this time period.
::::

In ordinary speech, the words "data" and "information" are used interchangeably. But in computing, these words have specific technical meanings.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Data** vs. **Information**

{ap-standard}`DAT-2.A.1`

- **Data** are the values that computers receive from various sources, including human activity, sensors, etc.
- **Information** is the humanly-useful patterns extracted from data.

{ap-standard}`DAT-2.A.2`

Data provide opportunities for identifying trends, making connections, and addressing problems. Information is the result of analyzing that data.
:::

The data given in the graph above let us answer some questions but not others. We can, for example, answer questions about how patterns of fertility and life expectancy differ from one continent to another, but not questions about how life expectancy is affected by the jobs people do, because the data displayed doesn't show jobs.

::::::{for-you-to-do}
4. {ap-standard}`DAT-2.E.5`

   In any given year, the graph has a downward slope. That is, countries with a higher fertility rate have a lower life expectancy. This kind of relationship is called a *correlation*. What (if anything) does that tell you about the relationship between fertility rates and life expectancy? This pattern in the data becomes obvious looking at the picture, but it would not have been obvious just looking at the data.

   {anchor}`vocab-2`

   :::::{vocab}
   :size: full

   \: **Correlation**

   A **correlation** is a particular kind of information, namely a dependence between two variables. For example in the first picture here, as one variable goes up the other goes down. It's also a correlation when as one variable goes up or down the other changes in the same manner.

   ::::{div}
   :class: center

   :::{div}
   :class: center

   ![a graph with a bunch of data points, in which they generally follow a straight line from top left to bottom right](../../../../img/5-algorithms/correlation-negative.png)

   ![a graph with a bunch of data points, in which they generally follow a straight line from bottom left to top right](../../../../img/5-algorithms/correlation-positive.png)

   ![a graph with a bunch of data points scattered all over the place, not following a line](../../../../img/5-algorithms/correlation-none.png)

   negative correlation

   positive correlation

   no correlation
   :::
   ::::
   :::::

5. Make up a scenario in which high fertility rates cause low life expectancy. Then make up a scenario in which low life expectancy causes high fertility rates.
::::::

{anchor}`vocab-3`

:::{vocab}
\: **Insight**

{ap-standard}`DAT-2.E.4`

**Insight** is a meaningful conclusion drawn from analyzing information.
:::

{ap-standard}`DAT-2.A.3, DAT-2.A.4`

The data by themselves don't tell you what causes what. There may be a correlation between two things, but this does not mean one thing causes the other. People often say, "Correlation does not imply causation." Additional research is needed to gain *insight* into the exact nature of the relationship, such as causation.

:::{endnote}
[An example of two things that are obviously correlated, but obviously neither caused the other.](https://tylervigen.com/spurious/correlation/2730_the-distance-between-uranus-and-the-moon_correlates-with_electricity-generation-in-japan) You can click "View random" on that site to find other strange correlations.
:::

{ap-standard}`DAT-2.E.3, DAT-2.E.1`

Often, a single source does not contain the data needed to draw a conclusion; it may be necessary to combine data from a variety of sources. As you found using visualization software with the fertility and life expectancy data, sometimes a pattern you discover in one data set can just raise another question for research such as, "Are either of these things correlated with median income in the country?" To answer this question, you could find an economic database, download some data, and use look for additional correlations. There can be several cycles of seeing something in the data and collecting more data to examine before you have what seems like a reliable insight about causation.

:::{for-you-to-do}
6. {ap-standard}`DAT-2.A`

   ![Write Out Your Thoughts](../../../../img/icons/write-out-thoughts-mini.png) **Summarize your findings.** Write a paragraph or two with your partner describing your findings about life expectancy and fertility for the country you chose over this time period.
:::

:::{if-time}
7. Use the Internet to research the country you chose. Determine what likely impacted life expectancy and fertility across this time period. Be specific. Was there a war at a time that life expectancy dropped? Were there advances in maternal care at a time that fertility increased?
:::

::::{endnote}
:::{dropdown} Two jokes about correlation and causation from XKCD...
```{image} https://imgs.xkcd.com/comics/correlation.png
:alt: "Comic with two people talking across three panels. In panel one, one person says 'I used to think correlation implied causation.' In panel two, the same person says, 'Then I took a statistics class. Now I don't.' In panel three, the other person says, 'Sounds like the class helped,' and the first person says, 'Well, maybe.'"
:class: indent
```

[Don't get the correlation joke about statistics class?](https://www.explainxkcd.com/wiki/index.php/552:_Correlation)

```{image} https://imgs.xkcd.com/comics/cell_phones.png
:alt: "Comic with two people talking across four panels. In panel one, the first person says 'Another huge study found no evidence that cell phones cause cancer. What was the W.H.O. thinking?' and the second person says, 'I think they just got it backward.' In panel two, the first person says, 'Huh?' and the second says, 'Well, take a look,' while holding out a laptop. Panel three shows a graph in which the 'Total cancer incidence' in the U.S. rises between 1970 and 1990 and the number of 'cell phone users' rises between 1990 and 2010. In panel four, the first person says, 'Your not... There are *so* many problems with that,' and the second person says, 'Well, just to be safe, until I see more data I'm going to assume cancer causes cell phones.'"
:class: indent
```

[Don't get the correlation joke about cell phones and cancer?](https://www.explainxkcd.com/wiki/index.php/925:_Cell_Phones)
:::
::::
