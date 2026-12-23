# Training Your ML Model

:::{learn}
In this activity, you'll train a machine learning model to recognize the image classes needed for your project.
:::

:::{todo}
We need to attend to copyright here and make sure that we are using Teachable Machine and their images within their use guidelines. I imagine just using it is probably OK, but the images might not be. Maybe we should just remove them, but I did want something visual for students to see on this page, and also I was trying to help them navigate. Thoughts, Jane? --MF, 1/14/26 Maybe if we put a caption with them that makes it clearer they're from their site? - JK, 1/21/26

Also, what do you think of the length of this page? On one hand, I like keeping everything to do with the external site on one page so as to not give the impression that you can end for the day before getting that link copied, but on the other hand, it's a little long. I think I'm leaning toward keeping it all on one page though. Thoughts? --MF, 1/14/26 Could go either way - I think it's ok -JK, 1/21/26
:::

:::{todo}
I'm experimenting with bolding key "don't skip" critical steps per teacher feedback in the PD. If we like this, we should try doing this throughout. Thoughts, Jane? --MF, 7/30/26
:::

{anchor}`vocab-1`

:::{vocab}
:size: full

In machine learning, a **model** is like a recipe that helps a computer find patterns in data. In this project, your model will learn to sort data into classes (like "spam" vs. "not spam," or "cat" vs. "dog").

Models need to be trained. **Training a model** means teaching the computer how to sort the data by showing it many examples already labeled with the right class. Over time, the model learns rules to sort new data correctly.
:::

## Setting Up Your Classes with Training Images

In order for your project to know the difference between the classes you have chosen, you'll need to tell it what your classes are and give it examples to learn from.

::::{for-you-to-do}
1. Open [Google's Teachable Machine](https://teachablemachine.withgoogle.com/).

2. Click “Get started,” then “Image Project,” and then "Standard image model."

   ```{image} ../../../../sparks/img/U4/lab02/TM-get-started.png
   :alt: "Get Started"
   :class: indent noshadow
   ```

   ```{image} ../../../../sparks/img/U4/lab02/TM-image-project.png
   :alt: "Image Project"
   :class: indent noshadow
   ```

   ```{image} ../../../../sparks/img/U4/lab02/TM-standard-model.png
   :alt: "Standard Model"
   :class: indent noshadow
   ```

3. Set up your classes:

   - Rename "Class 1" and "Class 2" to describe your first two classes.
   - Add and rename additional classes if needed.

4. :::{comment}
   We could move this prompt to the previous page to make this page shorter. --MF, 7/29/26
   :::

   Gather the things you plan to show the camera to create each class.

   :::{todo}
   TODO: add more support for webcam. --MF, 1/14/26
   :::

5. For each class:

   1. ```{image} ../../../../sparks/img/U4/lab02/TM-dog-class.png
      :alt: "Teachable Machine with webcam images of someone create a 'dog' class"
      :class: imageRight
      ```

      Click "Webcam," place the item in front of the camera, and continuously press "Hold to Record" to gather some images.

      :::{endnote}
      You might need to give your browser permission to access the webcam.
      :::

   2. Include some variation with different angles or backgrounds. Mix it up.

      :::{endnote}
      For example: Record some images with the object rotated or showing a different side. Maybe have the person point their face in a different direction. Maybe record the same objects with a different background.
      :::

   3. Repeat for each class until you have at least 100 image samples for each class. You can delete images that don't match their classes well.
::::

:::{todo}
Consider a page break. --MF, 8/14/26
:::

## Training (and Re-training) Your Model

{anchor}`vocab-2`

:::{vocab}
:size: big

Reminder: **supervised learning** is a type of AI that uses a pre-labeled training set to categorize new data.
:::

Training the model is the *supervised learning* part of this project. You've made a dataset (of images in classes). Now you'll train the computer on this dataset and the computer will make a model (a recipe) for which types of images belong to which classes. That way when you import the model into Snap!, it will be "trained" to categorize new images it has never seen before into these same classes.

::::{for-you-to-do}
6. **Click "Train model." Do not switch tabs** while the model is being trained. If you see the message "page is unresponsive," click "wait."

   :::{endnote}
   The model takes time to train, and your browser might think the website has crashed. You'll have to be patient for a minute to two.
   :::

7. :::{sidenote}
   :size: big

   If a pop-up tells you to export the model and blocks the "Preview" window, close the pop-up. You can export later.
   :::

   Use the "Preview" window to **test your model**. Add or edit your image samples and re-train the model as necessary so that most of the time, it identifies the correct class as output for the corresponding camera input.

8. ![Talk with Your Partner](../../../../img/icons/talk-with-your-partner.png) Discuss:

   1. Review your plan. What do you want your project to do with image inputs?
   2. Consider your model. Do you have enough classes for your plan?
   3. Do you want other people to use your program? Would it help to train your model with other people, objects, or backgrounds?

9. If needed, add or delete images, and train the model again.

10. ```{image} ../../../../img/icons/save-mini.png
    :alt: "Save the link!"
    :class: imageRight
    ```

    When the model works well, **click "Export model,"** select the "Upload (shareable link)" option, and **click "Update my cloud model."**

    :::{todo}
    Add some images of what they should click (maybe even with a circle around it). --MF, 7/30/26
    :::

11. The shareable link should turn blue, and you can “Copy” the link. If you don't have time to add this to your Snap! project today, **you must save this link somewhere** to keep your work from today! For example, you could paste it into a document you save or an email you send to yourself.

12. :::{comment}
    We could move this prompt to the next page to make this page shorter. --MF, 7/29/26
    :::

    ![Talk with Another Pair](../../../../img/icons/talk-with-another-pair.png) Discuss with other students:

    1. What issues did you run into?
    2. How did you improve your model?
    3. How was your model training process similar? How was it different?
::::

:::{learn}
In this activity, you trained a machine learning model to classify images. Next, you'll import the model into Snap! and use the camera to control your project!
:::
