# Lab 1: Meet micro:bit

Students set up their micro:bit controller and begin using it with the MicroBlocks interface. MicroBlocks is similar enough to Snap! that students should adapt quickly; however there is no cloud so students must save projects locally. They will create a simple animation using MicroBlocks' `display` block, which controls the micro:bit's LED array and the `light level` block, which reports the amount of light detected by a sensor and continue to use sequential programming elements such as loops, conditionals, and predicates.

```{image} ../../../sparks/img/U3/L1/smile-animation.gif
:alt: "animation of two expressions on micro:bit"
:class: indent
:height: 250px
```

:::{div}
:class: btn btn-primary

[Submit Feedback](http://bjc.link/msfeedback)
:::

## Pacing

This lab is designed for 1–2 class periods (**35–80 minutes**).

- [Daily Activity: Computing in the News](01-meet-microbit.md#da) 5–15 minutes each day
- [Activity 1: Get Ready](01-meet-microbit.md#a1): 20–45 minutes
- [Activity 2: Tiny Animation](01-meet-microbit.md#a2): 10–20 minutes

{anchor}`da`

## Daily Activity: Computing in the News.

Every day of BJC should begin with a 5- to 15-minute student presentation on a recent news article about computing. This helps build a foundation for considering the impacts of computing technologies on employment, issues of bias and accessibility, and tradeoffs between public access to information and security. Read [Computing in the News](course:csp-teacher/u1/general-support/computing-in-the-news) for additional details and suggested news sources.

- **Prepare:** Assign to one student or a pair of students a recent news article about computing for them to read and then summarize for the class during the next class period.
- **Possible discussion prompts:** What do you think about the potential impacts of this technology? Who does this technology involve (you, your community, who else)? What are the potential risks of this technology? Who benefits from this technology? Who might be harmed? How might this technology impact you and your communities?

## Unit 3 Materials

This unit requires a number of materials that you should to begin gathering before teaching the unit. Links are provided for convenience, but you can get these materials from any provider you prefer. Materials are listed together with the time they're needed in the curriculum but could also be used in later labs as well. Feel free to augment or adapt the materials set for your classroom and what materials you have on hand.

::::{dropdown} materials
{sup}`1` Craft Materials: These materials are a suggested starting point and do not necessarily need be purchased. These could be sourced by students bringing recyclables from home, borrowed from other arts spaces, or reimagined using materials you have on hand.

{sup}`2` Chain Reaction: It's important to have a variety of materials for Lab 7. Include some materials can suggest cause-and-effect, such as dominoes, balls and ramps, and pulleys and string.

:::{div}
:class: indent bordered-table four-col

**Material**

**Lab**

<strong>Quantity (per student)</strong>

**Required/Optional**

[micro:bit V2 starter bundle](https://amzn.to/3FDDAyb)

Lab 1

1 board

Required

[AAA batteries](https://www.amazon.com/Better-Battery-Alkaline-AAA-Batteries/dp/B0BZLZ3NPQ)

Lab 1

2 batteries

Required

[USB-C to USB Adapter](https://www.amazon.com/dp/B08SK6Y3VK) ([no cable version](https://www.amazon.com/gp/product/B0BW8ZDSFV))

Lab 1

1 cable

Required for [computers with USB-C](https://tethertools.com/blog/does-my-computer-have-usb-2-0-or-usb-3-0-ports/)

[Googly eyes](https://amzn.to/3PfsN1l)

Lab 2

10 pieces

Optional{sup}`1`

[Colorful cardstock](https://amzn.to/3w5ZAhT)

Lab 2

10 sheets

Required

[Scissors](https://amzn.to/3stjjpI)

Lab 2

1 per pair

Required

[Cardboard](https://amzn.to/3KZWf8k)

Lab 2

2 sheets

Optional{sup}`1`

[Markers](https://amzn.to/3ywsSb5)

Lab 2

5 markers

Required

[Glue sticks](https://amzn.to/3w70HO8)

Lab 2

1 per pair

Required

[Tape](https://amzn.to/3N7dea7)

Lab 2

1 per pair

Required

[Chenille stems](https://amzn.to/3PcwIvZ)

Lab 2

10 pieces

Optional{sup}`1`

[Alligator clips](https://amzn.to/38kkYqs)

Lab 3

4 wires

Required

[Aluminum foil](https://amzn.to/3st7Y8Z)

Lab 3

1 boxes per 10 students

Required

[Crazy Circuits Bit Board](https://www.browndoggadgets.com/collections/new-crazy-circuits-kits/products/crazy-circuits-bit-board) (more servo pins)\
*or* [Basic:bit Board](https://shop.elecfreaks.com/products/elecfreaks-micro-bit-basic-bit-three-ways-i-o-expansion-mini-version) (more affordable)

Lab 4

1 board

Required

[Servo motors](https://amzn.to/3yy0u8u)

Lab 4

1 servo

Required

[Popsicle sticks](https://amzn.to/3NpVEP1)

Lab 4

10 sticks

Optional{sup}`1`

[Ping pong balls](https://amzn.to/3Phq07I)

Lab 4

2 balls

Optional{sup}`1`

[LEDs](https://amzn.to/37CgEmh)

Lab 5

4 lights

Required

[Copper tape](https://amzn.to/3P8i20K)

Lab 5

1 per pair

Required

[Coin cell batteries](https://amzn.to/3wm7B13)

Lab 5

2 batteries

Required

[Needle nose pliers](https://amzn.to/3MevkXW)

Lab 5

1 per pair

Optional

[String](https://amzn.to/3PgY6ZC)

Lab 7

1 roll per 6 students

Optional{sup}`2`

[Plastic car tracks](https://amzn.to/3NaWley)

Lab 7

4 tracks

Optional{sup}`2`

[Cardboard tubes](https://amzn.to/3FK3CzF)

Lab 7

6 tubes

Optional{sup}`1`

[Dominoes](https://amzn.to/38qqPKV)

Lab 7

10 tiles

Optional{sup}`2`

[Pulley](https://amzn.to/3ywJDmp)

Lab 7

1 per 6 students

Optional{sup}`2`

[Rubber bands](https://amzn.to/3M8WHm4)

Lab 7

10 bands

Optional

[Clothespins](https://amzn.to/3l04Ih8)

Lab 7

10 pieces

Optional{sup}`1`

[Feathers](https://amzn.to/3wo83fm)

Lab 7

5 feathers

Optional{sup}`1`

[Balloons](https://amzn.to/3l2Nwb2)

Lab 7

2 balloons

Optional{sup}`2`

[Paper cups](https://amzn.to/3swa1Jn)

Lab 7

2 cups

Optional{sup}`1`

[Push pins](https://amzn.to/3NaXdzQ)

Lab 7

2 pieces

Optional

[Blue tack](https://amzn.to/37F9M7I)

Lab 7

1 pack per 6 students

Optional

[Skewer sticks](https://amzn.to/3wntg8Z)

Lab 7

6 sticks

Optional

[Fan](https://amzn.to/3M9PNwX)

Lab 7

1 per 6 students

Optional{sup}`2`

[Washers](https://amzn.to/38nm5pt)

Lab 7

10 pieces

Optional
:::
::::

{anchor}`a1`

## Activity 1: Get Ready.

- **Materials:** [Get Ready](course:sparks/u3/l1/get-ready) student page

- **Prepare:**

  - Work through the student activity page and connect your own micro:bit before leading this activity with students.
  - MicroBlocks does not offer accounts and cloud storage for projects. Decide where you want students to save their MicroBlocks files. For example, you may have them save to a networked drive or download files and upload them to a folder on Google Drive. (The micro:bit boards hold only one project at a time so are overwritten by each new project and are not a storage option.)
  - Connecting the micro:bit to MicroBlocks can take a few tries. To prepare for this, read through the "Troubleshooting" section below (under "Tips") and be ready to support students through connection issues that may arise. If you have access to the computers that students will be using, you may find it easier to test the connections before class.

  :::{div}
  :class: indent center

  ```{image} ../../../sparks/img/U3/L1/microbit.jpeg
  :alt: "micro:bit hardware board"
  :class: noshadow
  :height: 140px
  ```

  micro:bit board
  :::

  :::{div}
  :class: indent center

  ```{image} ../../../sparks/img/U3/L1/microblocks-corner.png
  :alt: "MicroBlocks interface upper left corner showing logo, menus, block categories, and blocks"
  :class: noshadow
  :height: 140px
  ```

  MicroBlocks programming interface
  :::

- **Learning Goals:**

  - Set up the micro:bit with MicroBlocks.
  - Control the micro:bit controller using the MicroBlocks interface.
  - Save a MicroBlocks project file to the local computer.

- ```{image} ../../../sparks/img/U3/L1/connected-new.jpg
  :alt: "Connect menu showing green circle around plug icon"
  :class: imageRight noshadow
  :width: 250px
  ```

  **Activity Plan:**

  - Collect Materials and Set Up Your micro:bit with MicroBlocks: Students connect their micro:bit to the computer. (5–30 minutes)
  - Adding Blocks: Students add the "Basic Sensors" and "LED Display" libraries. (less than 5 minutes)
  - Using the `Display` Block: Students explore the `display` block and use it to control the micro:bit. (about 5 minutes)
  - Saving Your Project: Students save their MicroBlocks project locally. (less than 5 minutes)

- **Tips:**

  - You may wish to have the micro:bits and USB cables set out for students before they arrive.

  - If your school or district blocks students from using USB, you may need to use WebUSB to set up the micro:bits.

  - Helpful links to review:

    - [Getting started with the micro:bit](https://microbit.org/get-started/first-steps/introduction/)
    - [micro:bit User Guide: Safety Section](https://microbit.org/get-started/user-guide/safety/)
    - [Getting started with MicroBlocks](https://microblocks.fun/get-started)

  - **Troubleshooting**:

    - If students struggle to get their micro:bits connected...

      1. Invite students to follow the setup instructions again.

         - Check that they are using Chrome.
         - Check that their micro:bit controller is properly connected to their computer. (The battery doesn't have to be connected yet.)

      2. Students often need to **update the firmware on the micro:bit**.

         ::::{dropdown} **update the firmware on the micro:bit**.
         :::{sidenote}
         If you use other software with your micro:bit (other than MicroBlocks), you'll have to reinstall the firmware each time you change software.
         :::

         :::{div}
         :class: list-lower-alpha

         1. Disconnect the device, wait about 10 seconds, and then reconnect.

         2. As usual, select the plug icon in the upper left corner of the MicroBlocks window, choose "connect (USB)," select the board from the dialog box, and click "Connect."

            ```{image} ../../../sparks/img/U3/L1/connect-icon.jpg
            :alt: "Connect menu with 'Connect(USB)'' selected"
            :class: indent
            :height: 98px
            ```

            ```{image} ../../../sparks/img/U3/L1/browser-connect-dialog.png
            :alt: "dialog box to connect micro:bit"
            :class: indent
            :width: 300px
            ```

         3. Then open the MicroBlocks settings menu, choose "update firmware on board," choose "micro:bit" (if it asks), and save the HEX file to the micro:bit board, which will show up on your computer like another hard drive.

            ```{image} ../../../sparks/img/U3/L1/update-firmware.jpg
            :alt: "MicroBlocks settings (gear) menu with 'update firmware on board' highlighted"
            :class: indent
            ```

         4. Try connecting again (step b).

         5. If that doesn't work, try all four above steps again (a-d), but instead of saving the HEX file directly to the micro:bit board in step c, save it somewhere on the computer first (such as so the "downloads" folder or to the desktop) and then manually drag the HEX file to the micro:bit.
         :::
         ::::

      3. Sometimes you have to just wiggle the connections and try again.

    - Updating the firmware is usually enough, but if it's still not working:

      4. Check that the computer doesn't have multiple MicroBlocks windows open. Another might window might be connected or trying to connect to the micro:bit board.
      5. Try a different USB cable in case that one doesn't work. Also try a different micro:bit with that computer and try a different computer with that micro:bit. Try to isolate the issue.
      6. If you are using a USB to USB-C adapter (commonly needed to connect with newer Apple computers), try a different kind. Some USB to USB-C adapters only pass power and not data; others do pass data, but don't have the necessary resistors to work with a microcontroller board. (Some adapters will power the device and the lights will come on, but they will not pass data and you won't be able to control the board.)

- **Standards:**

  - **MS-SYS-HW-31:** Describe computing devices used in various industries, their basic functions, and how they are used to accomplish tasks or solve problems.

{anchor}`a2`

## Activity 2: Tiny Animation.

- **Materials:** [Tiny Animation](course:sparks/u3/l1/tiny-animation) student page

- **Learning Goals:**

  - Use a loop to create an animation.
  - Use a conditional together with the micro:bit light sensor to control program behavior.

- **Activity Plan:**

  - Animate a Face: Students use two instances of the `display` block together with the `forever` and `wait` blocks to create a simple animation. (5-10 minutes)
  - Make an Interactive Face: Students use two instances of the `display` block together with the `if` and `light level` blocks to control their with light animation. (5-10 minutes)

- **Standards:**

  - **(CSTA 2017) 2-NI-04:** Model the role of protocols in transmitting data across networks and the Internet.
  - **MS-PRO-RD-17:** Analyze the roles of iteration, selection, variables, and procedures in a segment of code.

- **Solutions:** Intended code structures are included on the student activity page.

## Feedback

Your feedback is critical to the success of this pilot. Please let us know how each lab went. For this lab, you might provide feedback such as:

- Did students have trouble using micro:bit for the first time?
- What troubleshooting did they encounter, if any?
- Were students engaged in the introductory activity? If not, why not?

:::{div}
:class: btn btn-primary

[Submit Feedback](http://bjc.link/msfeedback)
:::

## Correlation with CSTA Standards

:::{div}
:class: Standards

- **(CSTA 2017) 2-NI-04: Model the role of protocols in transmitting data across networks and the Internet.** Protocols are rules that define how messages between computers are sent. They determine how quickly and securely information is transmitted across networks and the Internet, as well as how to handle errors in transmission. Students should model how data is sent using protocols to choose the fastest path, to deal with missing information, and to deliver sensitive data securely. For example, students could devise a plan for resending lost information or for interpreting a picture that has missing pieces. The priority at this grade level is understanding the purpose of protocols and how they enable secure and errorless communication. Knowledge of the details of how specific protocols work is not expected.
- **MS-PRO-RD-17: Analyze the roles of iteration, selection, variables, and procedures in a segment of code.** Students should demonstrate how a segment of code works. Tracing the execution of a code segment and the value of variables through sequences of code (e.g., step-by-step in order), iteration (e.g., repeated sections of code), selection, and procedures (e.g., separate modules of code) are appropriate.
- **MS-SYS-HW-31: Describe computing devices used in various industries, their basic functions, and how they are used to accomplish tasks or solve problems.** Students should learn about computing devices used in various industries and describe their basic functions. Devices might include robots, electronic control units in vehicles, medical imaging devices, automated manufacturing equipment, and agricultural sensors. Students should identify how these devices use input, output, processing, storage, and (when applicable) mechanical interactions to accomplish specific tasks or solve problems within industries such as medicine, agriculture, or manufacturing. Students should have agency in selecting industries and devices to study.
:::
