# Modeling Language

:::{learn}
**In this project**, you will create a program capable of creating more complicated language than the Gossip project.
:::

::::{for-you-to-do}
:::{sidenote}
- **nouns** (things)
- **verbs** (actions)
- **adjectives** (thing describers)
- **adverbs** (action describers)
- **determiners** (identifiers—tells you *which* thing)
- **prepositions** (relationship indicators)
:::

1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/1-introduction/U1-ModelingLanguage.xml)

   It contains six reporters that each report a random word from a list of words in that category.

2. Try out each block to see what it does. Then change these lists however you like to include your own nouns, verbs, etc.

3. Create a reporter called `simple sentence` that reports a simple sentence using the `random determiner`, `random noun`, and `random verb` blocks.

   ```{image} ../../../../img/1-introduction/simple-sentence-reporting.png
   :alt: "simple sentence reporting 'a boy jumps'"
   :class: indent
   ```

4. More complicated sentences can be built up from multiple phrases. Create these phrase reporters:

   1. ![green noun phrase reporter block](../../../../img/3-lists/noun_phrase.png) should join words from two categories to make phrases like "the sandwich" or "a giraffe," or from three categories to create phrases like "the little boy," "a green giraffe," or "our old sandwich."

   2. ![green prepositional phrase reporter block](../../../../img/3-lists/prep_phrase.png) should combine a preposition with a `noun phrase` to create phrases like "near the little boy" or "over a wise pizza."

      :::{take-note}
      Using `noun phrase` to define `prepositional phrase` is a good example of abstraction. If you later change `noun phrase` to include people's names, `prepositional phrase` will still work.
      :::

   3. ![green verb phrase reporter block](../../../../img/3-lists/verb_phrase.png) should report either just a verb like "jumps" or join a verb and an adverb to create combinations like "jumps sadly," "naps quickly," or "thinks sleepily."

   :::{endnote}
   These phrases will be grammatically correct, but they won't necessarily make sense. For example, `noun phrase` might generate "a tired pizza."
   :::

5. Then, make a reporter `complicated sentence` that combines a noun phrase, a verb phrase, and a prepositional phrase.

   ```{image} ../../../../img/1-introduction/complicated-sentence-reporting.png
   :alt: "complicated sentence reporting 'my silly elephant in front of your tired elephant sits down quickly'"
   :class: indent
   ```
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Occasionally, include people's names instead of a `noun phrase`. So, instead of something like "my silly elephant," the program could sometimes use "Jamie" or other names.
2. Noun phrases don't always have to have one adjective. They can have none, or two, or more. Add some variety.
:::
::::
