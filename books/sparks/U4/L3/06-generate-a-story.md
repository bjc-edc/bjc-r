# Generate a Story

:::{learn}
In this activity, you will see how the logic of generating a next word works in a Snap! program that uses a larger dataset.
:::

Now it's time to see this in Snap!

## The Data

In the Snap! project, we will use a much larger dataset than when we did this by hand. We will use a set of approximately 40 children’s stories, each with around 300 words, written by ChatGPT. (They are not very good stories.) This is how the first story starts:

:::{sidenote}
If you're curious, [click here to see a PDF with all the stories](<../../../../sparks/img/U4/lab04/40 stories.pdf>).
:::

```{image} ../../../../sparks/img/U4/lab04/the-sharing-stars.png
:alt: "Picture of the start of the first story, called 'The Sharing Stars.' It goes: 'High above High above the sleeping world, in the velvety stretch of night sky, lived a little star named Luna. She wasn’t the biggest star or the brightest, but she sparkled with quiet pride in her own corner of the heavens. Luna loved to shine, and every night she polished her glow until it twinkled just right. But as time passed, Luna began to notice something: the rest of the sky looked dim. Shadows crept between constellations, and some stars seemed dull and tired. Luna felt her sparkle dim slightly too. It made her wonder—was something missing?'"
:class: indent noshadow
```

:::{for-you-to-do}
1. The entire document of stories has 10,099 words.

   1. How many 1-grams would come from this dataset?
   2. How many 2-grams?
   3. How many 3-grams?

2. [![Click here to load this file. Then save it to your Snap! account.](../../../../img/icons/load-save.png)](snap:sparks/prog/U4/lab03/n-gram.xml&editMode)

3. Check your answers above by exploring the first few blocks in the project.

   1. The stories already loaded into this project, as the variable <img src="../../../../sparks/img/U4/lab04/training-stories.png" alt="training stories" class="inline-block">.
   2. The program uses the "split" block to split the text from stories in paragraphs into a list of individual words. Click <img src="../../../../sparks/img/U4/lab04/split-training-stories-by-word.png" alt="split (training stories) by (word)" class="inline-block"> to see the list and check that it has 10,099 items.
   3. Enter "n" (1, 2, or 3) into <img src="../../../../sparks/img/U4/lab04/n-gram-block.png" alt="( )-grams of (split(training stories)by(word))" class="inline-block"> to check the number of 1-, 2-, and 3-grams. You can also see if 4- and 5-grams look like what you expected.
:::

The n-gram block gives us a way to make any size n-gram we want. Now we set up our dataset to have all the 1-, 2- and 3-grams together. The dataset with the different-sized n-grams together is our **model**.

{anchor}`vocab-1`

:::{vocab}
:size: full

In [Unit 4 Lab 2 Activity 4: Training Your ML Model](../L2/04-training-ML-model.md) you learned that a *model* is a recipe that helps a computer find patterns in data. In this project, it is also helpful to think of a **model** more generally as a stored pattern based on training data that can be used to make decisions in new situations.

**Training a model** is the same thing as creating a model.
:::

Here's what's inside the block <img src="../../../../sparks/img/U4/lab04/train-model.png" alt="Train model" class="inline-block">:

```{image} ../../../../sparks/img/U4/lab04/train-model-inside.png
:alt: "Inside the Train model block: set(MODEL) to {map (( )-grams of split(training stories)by(word)) over (numbers from (1)to(3))}"
:class: indent noshadow
```

:::{for-you-to-do}
4. Using up to 3-grams in the project is a *choice*. You could instead choose to use all the n-grams from 1 to 4, or 1 to 5, or larger.

   1. If you use 1-, 2-, 3-, 4-, and 5-grams, what will be the maximum context length that your algorithm will try to match?
   2. What is the advantage of matching a longer context? (For example, in the game where you folded over the word, what would be the advantage of seeing more of the story that wasn't folded over?)
   3. One potential disadvantage of needing to match a longer context is that you end up with fewer candidates for the next word. Why would you end up with fewer candidates? Why might this be a disadvantage? (To help you think about this, imagine that you had to match a 100-word-long context to get the 101st word in an n-gram. Why does a long context limit your choices for the next word?)
:::

There is no "right" or "best" choice of model. You can try different maximum n-gram sizes to see what happens to your generated story. The model you choose also depends on the quality and size of your training data.

Now that we have our model, we need to code in the algorithm that chooses the next word. The block is already coded for you: <img src="../../../../sparks/img/U4/lab04/next-item-in-()-based-on-().png" alt="next item in () based on (model)" class="inline-block">.

There is also a simplified example in the Snap! project to show how the algorithm works. In the example, we pretend the a user has started the story with "There once lived a." We've chosen our model to go up to 3-grams, so we look to see if there are any matches for the 2-word context "lived a". The block below only keeps the 3-grams that match, and that results in 3 candidates.

```{image} ../../../../sparks/img/U4/lab04/keep-items.png
:alt: "keep items {(item (numbers from 1 to 2)of()=list((lived)(a))}from(item(3)of(MODEL))"
:class: indent noshadow
```

In our data, the context "lived a" shows up 3 times. Twice, it appears in the phrase "lived a little" and once it appears in the phrase "lived a penguin." Now, we choose randomly from these three candidates. We are interested in just the last word. When we click the block below, "little" should show up roughly 2/3 of the time and "penguin" should show up roughly 1/3 of the time.

```{image} ../../../../sparks/img/U4/lab04/return-last-word.png
:alt: "item (last) of (item (random) of {keep items {(item (numbers from 1 to 2)of()=list((lived)(a))}from(item(3)of(MODEL))})"
:class: indent noshadow
```

The last part of the story generator is code that asks for the user to type in the beginning of a story. This is in the block <img src="../../../../sparks/img/U4/lab04/generate-story.png" alt="Generate story" class="inline-block">. The entire story generator is actually just the following two blocks.

```{image} ../../../../sparks/img/U4/lab04/whole-story-generator.png
:alt: "Train model; Generate story"
:class: indent noshadow
```

:::{for-you-to-do}
5. Try the story generator!

   1. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Same question from the previous activity: What do you think? Is this AI?
   2. What are some possible ways to make a better story generator?
:::

:::{if-time}
:open:

6. The algorithm shown in the project is not the only possible algorithm for a story generator like this. For example, it always tries to match the maximum context possible. But maybe you want more randomness in your story, and you want more candidates to choose from each time. What are some ways to adjust the code to accomplish this?
:::

:::{learn}
In this activity, you examined code for a story generator.
:::
