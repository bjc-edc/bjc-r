# Setting up n-grams

:::{learn}
In this activity, you will set up data by chunking it up into n-grams.
:::

In the build-a-story game, you were using your own data (from your brain). A computer only has as much data as you give it. In this activity, we will give the computer a *very small* amount of data, in a 24-word story. This is *all* the words the computer knows. We'll use this data to practice using an *algorithm* that generates the next word in a new story.

{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Algorithm**

An **algorithm** is a set of instructions, or a sequence of steps, usually performed by a computer.
:::

## The Data

:::{div}
:class: indent

A curious student enters a science lab.\
The science lab smells strange and the science lab feels exciting.\
The curious student starts an experiment.
:::

## Step 1: Chunking the data into n-grams

{anchor}`vocab-2`

:::{vocab}
:size: big

\: **Token**

In AI, a **token** is the smallest unit of data. You can choose the token size that makes the most sense for your model. We are using words as our token, but you could also choose a smaller token, like letters (so that your data is a collection of individual letters) or a larger token, like sentences.
:::

Since we are building the story word-by-word, it makes sense to think of the data as a collection of words. We are using a word as a *token*. We can use scissors to cut up the story and think of our data now as a pile of words.

:::{sidenote}
Use [this large version of the 24-word story](https://docs.google.com/document/d/16KPKodmcqxRIeJBLxgfruIraTTCLpjxqxdV79wFiz9c/edit?usp=sharing) if you want to cut these out for yourself.
:::

```{image} ../../../../sparks/img/U4/lab04/1-gram-cutouts.png
:alt: "Each word from the 24-word story has been cut out to make a pile of words."
:class: indent noshadow
```

These are all the 1-grams that can be made from our 24-word story.

:::{for-you-to-do}
1. How many 1-grams do our data contain?
2. Ignoring capitalization and punctuation, which word(s) appear most often in our data?
:::

:::{todo}
We might consider preening this section down. --MF, 10/23/26
:::

{anchor}`vocab-3`

:::{vocab}
:size: big

\: ***n*-gram**

An ***n*-gram** is a chunk of *n* connected tokens from the data. In our example, words are our token, so an n-gram is any *n* connected words in our 24-word story. Since our data has 24 words, *n* can be any number from 1 to 24. You can have 2-grams, like "curious student" or "student enters," or 5-grams, like "enters a science lab. The."
:::

We could generate a new story by just randomy picking a word from the pile, putting it back and picking the next word, and so on. But we can do better by using *context*. Just like in the build-a-story game, if we know a few words in our story, we can use them to choose a word that fits with what we know. To do this, we organize our data to keep track of all the 2-word combinations (2-grams) and 3-grams, and so on, up to whatever "n" n-gram we want.

Here's an example of all the 1-grams, 2-grams, and 3-grams you can get from "This is a sentence." Notice how the words in the 2-grams overlap with each other (and the words in the 3-grams, too).

```{image} ../../../../sparks/img/U4/lab04/this-is-a-sentence.png
:alt: "This is a sentence. Unigrams: This, is, a, sentence. Bigrams: This is, is a, a sentence. Trigrams: This is a, is a sentence."
:class: indent noshadow
```

:::{for-you-to-do}
3. What are the 2-grams for the sentence: "A curious student enters a science lab."?
4. What are the 3-grams for that sentence?
:::

To get all of the 2-grams, you can cut them out, but you will need more than one copy of the sentence, because of the overlapping words.

```{image} ../../../../sparks/img/U4/lab04/2-gram-cutouts.png
:alt: "Each 2-word chunk from the 24-word story has been cut out to make a pile of phrases."
:class: indent noshadow
```

::::{for-you-to-do}
:::{todo}
We need a new google doc without the conference presentation footer. --MF, 10/22/26
:::

Instead of putting them in a pile, [here are the 1-grams, 2-grams, and 3-grams in a table](https://go.edc.org/NgramAlg).

5. How many 2-grams do our data contain?
6. How many 3-grams do our data contain?
7. If you listed all the 5-grams, how many of those do you think there would be? Why?
8. Look at the 2-grams. Which word(s) follow the word "student"? In other words, if the context is "student," what are the candidates for the next word?
9. If the context is "science lab," what are the candidates for the next word?
::::

:::{learn}
In this activity, you learned about n-grams.
:::
