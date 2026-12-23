# Debugging and Extending Your Number Guessing Game

:::{learn}
**On this page,** you will practice debugging, and you will make the computer give players hints.
:::

::::{for-you-to-do}
1. [![Click here to load a starter project. Then save it.](../../../../img/icons/load-save.png)](snap:prog/2-complexity/U2L1-Buggy-Secret-Number.xml) In the file is a definition of a `number guessing game` block. It has a **bug**—an error in the code that makes the program behave differently than expected. This code, if you keep playing over and over, will mostly work, but *sometimes* (not often) it will congratulate you *before you even guess*.

   ![Talk with Another Pair](../../../../img/icons/talk-with-another-pair-mini.png) Analyze the code, explain how this can happen, fix the bug, and save the project.

   :::{endnote}
   Have it pick its random number just from 1 to 3 to make the bug occur more often.

   If you want to add more script variables, use the right-pointing triangle. (The left triangle will remove them.)

   ```{image} ../../../../img/2-complexity/script-variables-adding.gif
   :alt: "clicking triangles to add and remove script variables"
   :class: indent
   :height: 70px
   ```
   :::

2. Now reopen your U2L1-NumberGuessing project. Make sure your version doesn't have the same bug.
::::

:::{at-work}
:size: full

```{image} ../../../../img/atwork/Jerry_Lawson.png
:alt: "photo of Jerry Lawson"
:class: noshadow imageRight
:height: 200px
```

Jerry Lawson (1940-2011) was an American electronic engineer and gaming pioneer who is dubbed the "father of the video game cartridge." Born in New York City, Jerry took classes at both Queens College and City College of New York. While working as a Chief Hardware Engineer at Fairchild Semiconductor, he led the development of the Channel F console and pioneered the technology of the video game cartridge, which was popularized with the Atari 2600.

[Article: One of the most important Silicon Valley pioneers you've never heard of](https://www.cnbc.com/2021/10/30/jerry-lawson-black-silicon-valley-pioneer-changed-video-games-forever.html)
:::

## Extending the Program with More Specific Responses

:::{for-you-to-do}
3. Use more conditional blocks and predicates to make the computer tell the player whether a guess is too big or too small: "That's too big. Try again."\
   ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Where in the code should these conditionals go?

4. **Test and debug.** Play your game enough to see if it works the way you want. It should:

   - ask the player to guess its secret number;
   - say whether a wrong guess is too big or too small, and then ask again;
   - congratulate the player for a correct answer.
:::

The script variable {var}`secret number` exists only until the script finishes running. When the game is played again, the program will create a new {var}`secret number` variable and give it a new random number.

```{image} ../../../../img/icons/save-now.png
:alt: "Save your work"
:class: imageRight
```

In a later unit, you will teach the computer how to guess a secret number that *you* have chosen.

:::{if-time}
5. Right now, the script always picks a number between 1 and 10. At the start of the game, ask the player what the maximum number should be, and make your program choose a number between 1 and {var}`maximum`.
6. Use another script variable to keep track of how many guesses the player makes before getting the right number. When the player guesses the secret number, say how many guesses it took.
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Find a way to vary the language a bit so that your program does not always repeat exactly the same words in the same situation. For example, if a player guesses too high twice in a row, the program could say "That's still too big. Try another number."
:::
::::
