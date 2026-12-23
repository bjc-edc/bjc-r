# Discovering the Win/Lose Pattern

:::{todo}
Note the new page title. I think this format is better for in-browser window management, no? Thoughts? --MF, 6/12/26
:::

:::{learn}
In this activity, you'll start thinking about how a computer can develop a coin game strategy.
:::

:::{div}
:class: pseudop imageLeft

![Read More](../../../../img/icons/read-more-mini.png)
:::

One way to train a computer to play is to have it consider how a player's current position (the number of coins left) impacts whether they can win (if both players play perfectly). If there is 1 coin left, a player will always win, and if there are 2, a perfect player will always win. We call situations like these "winning positions."

Now consider 3 coins left. If you take 1, your opponent can win by taking 2, but if you take 2, they will take 1 and always win. We call states like these "losing positions."

:::{div}
:class: center

![coin](../../../../sparks/img/U4/lab01/coin.png) ![coin](../../../../sparks/img/U4/lab01/coin.png) ![coin](../../../../sparks/img/U4/lab01/coin.png)
:::

:::::{for-you-to-do}
1. ![Take turns speaking](../../../../img/icons/take-turns-speaking-mini.gif) What if there were 4 coins left? Is that a winning position or a losing position?

2. When it's your turn, what are the winning positions? What are the losing positions? Document which positions win and which positions lose.

   {anchor}`vocab-1`

   ::::{vocab}
   :size: big

   Assuming both players play perfectly,

   - **Win** means it's a winning position; you will always win (by giving the other player a losing position).
   - **Lose** means it's a losing position; you will always lose (by giving the other player a winning position).

   :::{todo}
   TG: Not all games allow for this kind of analysis...
   :::
   ::::

   :::{div}
   :class: bjc-table bordered

   | Position | Win or Lose? |
   | --- | --- |
   | 1 | Win |
   | 2 | Win |
   | 3 | Lose |
   | 4 |   |
   | 5 |   |
   | 6 |   |
   | 7 |   |
   | 8 |   |
   | 9 |   |
   | 10 |   |
   :::
:::::

:::{learn}
In this activity, you determined the win/lose pattern for each possible position in the coin game.
:::
