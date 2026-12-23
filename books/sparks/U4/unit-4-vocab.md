# Unit 4: How Does AI Work?

## Lab 1: Introduction to AI with Coin Game

{anchor}`vocab-1`

::::{vocab}
[**Lab 1, Page 3**](L1/03-discover-pattern.md#vocab-1)

Assuming both players play perfectly,

- **Win** means it's a winning position; you will always win (by giving the other player a losing position).
- **Lose** means it's a losing position; you will always lose (by giving the other player a winning position).

:::{todo}
TG: Not all games allow for this kind of analysis...
:::
::::

## Lab 2: Supervised ML with Teachable Machine

{anchor}`vocab-2`

:::{vocab}
[**Lab 2, Page 3**](L2/03-planning-project.md#vocab-1)

In machine learning, a **class** is like a category or a bucket that the computer learns to sort things into. For example, you could train a computer to understand the difference between images of cats and images of dogs by showing it lots of images of both animals and telling it which animal each picture is. That project would have two classes: cats and dogs.
:::

{anchor}`vocab-3`

:::{vocab}
[**Lab 2, Page 4**](L2/04-training-ML-model.md#vocab-1)

In machine learning, a **model** is like a recipe that helps a computer find patterns in data. In this project, your model will learn to sort data into classes (like "spam" vs. "not spam," or "cat" vs. "dog").

Models need to be trained. **Training a model** means teaching the computer how to sort the data by showing it many examples already labeled with the right class. Over time, the model learns rules to sort new data correctly.
:::

{anchor}`vocab-4`

:::{vocab}
[**Lab 2, Page 4**](L2/04-training-ML-model.md#vocab-2)

Reminder: **supervised learning** is a type of AI that uses a pre-labeled training set to categorize new data.
:::

{anchor}`vocab-5`

:::{vocab}
[**Lab 2, Page 5**](L2/05-importing-model.md#vocab-1)

A **probability** is a measure of how likely an event is to happen. Probability is described using a number from 0 (impossible) to 1 (certain). For example, you might calculate the chance of flipping a coin and getting heads: the probability is 1/2 or 0.5, which is 50%.
:::

## Lab 3: Generative AI with n-grams

{anchor}`vocab-6`

:::{vocab}
[**Lab 3, Page 1**](L3/01-generating-text.md#vocab-1)

Generative AI, or **GenAI**, produces new text, images, music, based on patterns in a (usually very large) set of data.
:::

{anchor}`vocab-7`

:::{vocab}
[**Lab 3, Page 3**](L3/03-build-a-story-game.md#vocab-1): **Data**, **Context**, **Candidate**

- **Data** are basic, raw information (numbers, text, images, audio, etc.).
- **Context** is relevant background information.
- **Candidates** are all the suitable likely choices.
:::

{anchor}`vocab-8`

:::{vocab}
[**Lab 3, Page 4**](L3/04-setting-up-n-grams.md#vocab-1): **Algorithm**

An **algorithm** is a set of instructions, or a sequence of steps, usually performed by a computer.
:::

{anchor}`vocab-9`

:::{vocab}
[**Lab 3, Page 4**](L3/04-setting-up-n-grams.md#vocab-2): **Token**

In AI, a **token** is the smallest unit of data. You can choose the token size that makes the most sense for your model. We are using words as our token, but you could also choose a smaller token, like letters (so that your data is a collection of individual letters) or a larger token, like sentences.
:::

{anchor}`vocab-10`

:::{vocab}
[**Lab 3, Page 4**](L3/04-setting-up-n-grams.md#vocab-3): ***n*-gram**

An ***n*-gram** is a chunk of *n* connected tokens from the data. In our example, words are our token, so an n-gram is any *n* connected words in our 24-word story. Since our data has 24 words, *n* can be any number from 1 to 24. You can have 2-grams, like "curious student" or "student enters," or 5-grams, like "enters a science lab. The."
:::

{anchor}`vocab-11`

:::{vocab}
[**Lab 3, Page 6**](L3/06-generate-a-story.md#vocab-1)

In [Unit 4 Lab 2 Activity 4: Training Your ML Model](L2/04-training-ML-model.md) you learned that a *model* is a recipe that helps a computer find patterns in data. In this project, it is also helpful to think of a **model** more generally as a stored pattern based on training data that can be used to make decisions in new situations.

**Training a model** is the same thing as creating a model.
:::
