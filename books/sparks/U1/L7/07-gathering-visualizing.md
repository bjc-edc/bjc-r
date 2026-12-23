# Visualizing and Reflecting on Your Results

:::{todo}
There was some difficulty [understanding the blocks provided](https://piazza.com/class/h8yx482idav52y?cid=3739) and [finding the blocks to sort the data](https://piazza.com/class/h8yx482idav52y?cid=3748). --MF, 4/18/22

Split this page into two. --MF, 1/11/23
:::

:::{learn}
In this activity, you'll see what other questions you can explore about your investigation topic, create a visualization, and reflect on your results.
:::

## Asking Additional Questions

:::{for-you-to-do}
1. Review what you have learned about your investigation and see if you can generate any other interesting questions to explore using the functions you've explored Snap!.
2. Open your "Data Dos" project if it isn't open already. Then answer your additional questions using Snap!.
:::

## Importing Blocks from Another Project

:::{todo}
Create this as a narrower on a separate page. See also [Unit 2 Lab 2 Activity 10: Importing Code](../../U2/L2/10-importing-code.md) --MF, 7/25/23
:::

In Snap!, you can use blocks that you've created in previous projects. For example, these data visualization tools from your first data project might be useful:

- The ![count data 'list input slot'](../../../../sparks/img/U1/lab03/count-data.png) block counts the number of times each word appears in a list. You can use it to count the number of each type (category) of response to a question.

  ```{image} ../../../../sparks/img/U1/lab07/count-data-reporting.png
  :alt: "count data: (responses to question (1) from survey (my survey)) reporting a table with two colums and two rows. Row 1 as the values 'soccer' and '2'. Row 2 as the values 'basketball' and '1'."
  :class: indent
  ```

- The ![sort data: 'list input slot' by: ('largest to smallest')](../../../../sparks/img/U1/lab03/sort-data.png) block orders values from largest to smallest, smallest to largest values, or alphabetically.

  ```{image} ../../../../sparks/img/U1/lab07/sort-data-reporting.png
  :alt: "sort data: (count data: (responses to question (1) from survey (my survey))) by: ('alphabetical A-Z') reporting a table with two colums and two rows. Row 1 as the values 'basketball' and '1'. Row 2 as the values 'soccer' and '2'."
  :class: indent
  ```

- The ![draw pictograph with emoji: () title: () counts: ()](../../../../sparks/img/U1/lab03/draw-pictograph.png) block takes an emoji, title, and list of category counts as input and draws a pictograph of the category count data using the emoji as the picture and putting the title on the vertical axis.

  ```{image} ../../../../sparks/img/U1/lab07/draw-pictograph-example.png
  :alt: "draw pictograph with emoji: ('soccer ball emoji') title: ('favorite sports') counts: (sort data: (count data: (responses to question (1) from survey (my survey))) by: ('alphabetical A-Z'))"
  :class: indent
  ```

  ```{image} ../../../../sparks/img/U1/lab07/soccer-pictograph.png
  :alt: "pictograph with soccer balls; the vertical axis is labeled 'favorite sports' and the categories along on the horizontal axis are 'basketball' showing 1 soccer ball, and 'soccer' showing 2 soccer balls"
  :class: indent noshadow
  ```

To use blocks from another project, you must first export them from the project where you built them and then import them into your current project.

:::::{for-you-to-do}
3. ```{image} ../../../../sparks/img/U1/lab07/export-blocks-dialog-box.png
   :alt: "Export blocks' dialog box showing four blocks: draw pictograph with emojis: () title: () counts: 'list input slot'; count data 'list input slot'; split lines (); and sort data 'list input slot' by (). All blocks have a checkmark beside them except for split lines (). There are 'OK' and 'Cancel' buttons at the bottom."
   :class: imageRight
   ```

   Export the blocks from your previous project.

   1. Save any changes to your "Data Dos" project, and open your "Visualizing Data" project.
   2. Choose "Export blocks..." from the Snap! file menu (![File menu button](../../../../img/1-introduction/file_button.png)).
   3. Deselect any block(s) you don't need such as the `split lines` block.
   4. Click "OK." An XML file will download to your computer.

4. Import these blocks into your current project.

   1. Open your "Data Dos" project again.
   2. Drag the XML file that downloaded into the Snap! window to import it.

   ::::{endnote}
   If you see a message when you try to import that asks "Replace the current project with a new one?" it means that you exported a whole project instead of just its blocks. Click "No," and try exporting from "Data Dos" again.

   :::{todo}
   Is it still possible to get the obsolete block??

   It won't happen here, but if you ever see <img src="../../../../img/blocks/obsolete.png" alt="obsolete" class="nopadtb"> inside an imported block, it means a required block is missing. Delete the imported block, open the original project, and export again selecting all the blocks used inside the block you want.
   :::
   ::::

5. Select a survey question for your pictograph, and use `count data` together with `draw pictograph` to create your visualization.

   :::{endnote}
   If your {var}`my survey` watcher is in the way of your pictograph, you can move it, shrink it by dragging its lower right corner, or hide it by deselecting its checkbox in the palette on the left of the Snap! window.
   :::

6. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner-mini.png) Is there anything new that you notice looking at your data in this format?
:::::

## Reflecting on Your Results

::::{for-you-to-do}
7. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png)

   - What did you learn about your research topic?
   - Who might benefit from this information?
   - What other questions did your research raise about this topic?
   - How would your analysis change if you could survey 10,000 people with these questions?
   - What other Snap! tools could you build that would be helpful to research?
   - What other kinds of graphs would help visualize your data?
   - What other topics would you like to research in the future?

   :::{todo}
   Should we have them produce some kind of report/artifact here? (Per "2-IC-22: Collaborate with many contributors through... surveys when creating a computational artifact.") --MF, 3/1/22
   :::
::::

:::{learn}
In this activity, you expanded your data investigation by asking additional questions, imported visualization tools from your prior data project, and discussed possible extensions to your research.
:::
