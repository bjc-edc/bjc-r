# Generate a Song

:::{learn}
In this activity, you will apply your algorithm to generating a song.
:::

:::{for-you-to-do}
1. So far in this lab, we've been working with stories that we broke down into words and n-grams of words.

   1. What about a song (a melody, a tune)? Can we break down songs into a smaller unit that we can arrange into n-grams? What might a 2-gram look like?
:::

:::{sidenote}
You used a similar block in the [Song Player project in Unit 2 Lab 1](../../U2/L1/01-playing-notes.md).
:::

For stories, our **tokens** were words. For songs, our token will be a note. There are different ways computers can store notes as data. In Snap!, we use this block <img src="../../../../sparks/img/U4/lab04/play-note-block.png" alt="play note (60) for (0.5) beats" class="inline-block">. Each note is defined with two numbers: the pitch (how high or low it sounds) and the length (how long to play it). For those who know musical notes, a pitch of 60 corresponds to middle C. The default tempo is 1 beat per second, so 0.5 beats is half a second.

The [n-gram project](https://bjc.edc.org/bjc-r/sparks/prog/U4/lab04/n-gram.xml&editMode) we've been using contains a dataset of 20 children's songs. If you click on <img src="../../../../sparks/img/U4/lab04/20-childrens-songs.png" alt="20 childrens songs" class="inline-block"> you will see a list of 943 notes, each with a pitch and a length. The first 21 notes are shown here. For those who are curious, these notes are the first part of Twinkle, Twinkle, Little Star.

```{image} ../../../../sparks/img/U4/lab04/song-note-list.png
:alt: "A list of the first 21 notes. Each row is a note and the first column is the pitch and the second column is the number of beats. The first note has pitch 60 for 1 beat. The second has pitch 60 for 1 beat. The third has pitch 67 for 1 beat."
:class: indent noshadow
```

:::{for-you-to-do}
2. Describe the first four 2-grams.
3. Describe the first three 3-grams.
:::

You can play all the songs by using this block. Tip: If you want it to play faster, look for a block (in the Sound palette) that sets the tempo and change the number of beats per minute (bpm).

```{image} ../../../../sparks/img/U4/lab04/play-notes.png
:alt: "for each(item) in (20 childrens songs){play note(item 1 of (item)) for (item 2 of (item)) beats}"
:class: indent noshadow
```

The data look different, but training the model and generating the next note look *exactly* the same. As a reminder, here's the inside of the "Train model" block for stories:

```{image} ../../../../sparks/img/U4/lab04/train-model-inside.png
:alt: "Inside the Train model block: set(MODEL) to {map (( )-grams of split(training stories)by(word)) over (numbers from (1)to(3))}"
:class: indent noshadow
```

and here's the inside of "Train song model":

```{image} ../../../../sparks/img/U4/lab04/train-song-model-inside.png
:alt: "Inside the Train model block: set(MODEL) to {map (( )-grams of (20 childrens songs) over (numbers from (1)to(3))}"
:class: indent noshadow
```

:::{for-you-to-do}
4. Try the song generator!

   1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)Same question from the previous activity: What do you think? Is this AI?
   2. What are some possible ways to make a better song generator?
:::

:::{if-time}
:open:

5. Do you hear bits and pieces of familiar tunes in the generated song? Here's a slightly different version of this same project (using the same data), except this project added another column of data to keep track of which song the note came from. The project is called [Explainable AI - Songs](https://bjc.edc.org/bjc-r/sparks/prog/U4/lab04/explainable-ai-songs.xml&editMode). Now, as the music plays, you see a table on the stage that shows a dot when a candidate came from the song, and a heart for the note that was actually chosen.

   1. Do you notice that sometimes the algorithm gets "stuck" in one song? Can you explain why this might happen using what you know about n-grams and our algorithm that uses context?
:::

:::{learn}
In this activity, you learned that the same logic of n-grams and generating the next "thing" can work for notes, just like it did for words.
:::
