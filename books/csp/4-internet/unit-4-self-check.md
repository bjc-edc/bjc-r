# Lab 1: Computer Networks

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 1**](1-reliable-communication/1-what-is-internet.md#self-check-1)
:::

Which of the following is ***not*** an advantage of storing data using *cloud computing*?

:::{choice} Prevents loss of data due malfunction of user’s personal computer.
This is a main advantage of cloud computing.
:::

:::{choice} Easy to scale up from individual use to implementation by large companies.
This is a main advantage of cloud computing.
:::

:::{choice} Has potential to be environmentally friendly due to many users efficiently sharing large systems and resources.
This is a main potential advantage of cloud computing.
:::

:::{choice} Improved security and privacy over storing data on a personal computer.
:correct:

Correct. With cloud computing, you are trusting someone else with your data.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 2**](1-reliable-communication/2-network-redundancy.md#self-check-1)
:::

```{image} ../../../img/4-internet/redundant-2.jpg
:alt: "graph of a network with a sender and a receiver at each end and multiple connections among multiple notes between them"
:class: imageRight
:height: 250px
```

In this model of a network, what is the *minimum* number of nodes (connection points) that can stop working before the sender and the receiver can't communicate? (Other than the sender or the receiver themselves, of course.)

:::{choice} 1
There are no nodes that are vital to the system. Pick any node to stop working, and you can still find another path.
:::

:::{choice} 2
:correct:

Correct! If the node with six connections goes down and also either of the two to its left, the sender and receiver can't communicate.
:::

:::{choice} 3
Try to find a smaller number of nodes that can stop working and still break communication.
:::

:::{choice} 4
Try to find a smaller number of nodes that can stop working and still break communication.
:::

:::{choice} 5
Try to find a smaller number of nodes that can stop working and still break communication.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 1, Page 2**](1-reliable-communication/2-network-redundancy.md#self-check-2)
:::

```{image} ../../../img/4-internet/redundant-2.jpg
:alt: "graph of a network with a sender and a receiver at each end and multiple connections among multiple notes between them"
:class: imageRight
:height: 250px
```

In the same model network, what is the *maximum* number of nodes that can fail and still let Sender and Receiver communicate?

:::{choice} 10
Draw a path from sender to receiver that still works.
:::

:::{choice} 9
Draw a path from sender to receiver that still works.
:::

:::{choice} 8
:correct:

Correct! If the four nodes on the right and *also* the four nodes on the left all fail, the remaining two nodes in the middle will still allow the sender and receiver to communicate.
:::

:::{choice} 7
Try to find a higher number of nodes that can stop working and still permit communication.
:::

:::{choice} 6
Try to find a higher number of nodes that can stop working and still permit communication.
:::
::::

## Lab 2: Cybersecurity

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 2, Page 5**](2-cybersecurity/5-security-risks.md#self-check-1)
:::

Which of the following are existing vulnerabilities of the Internet, according to experts?

:::{choice} A physical attack that involves cutting fiber-optic cables.
:correct:

Yes, but there may be more!
:::

:::{choice} Attacking electrical systems that control the energy grid.
:correct:

Yes, but there may be more!
:::

:::{choice} Eroding the trust and confidence that the general public has in their online privacy and secure online transactions.
:correct:

Yes, but there may be more!
:::
::::

## Lab 4: Data Representation and Compression

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 4, Page 1**](4-representation-compression/1-bits.md#self-check-1)
:::

Which of the following CANNOT be expressed using one bit?

:::{choice} The state of an ON/OFF switch
This has two possible states so a single bit is enough.
:::

:::{choice} The value of a Boolean variable
This has two possible values TRUE/FALSE, so a single bit is enough.
:::

:::{choice} The remainder when dividing a positive integer by 2
There are two possible remainders 0 or 1, so a single bit is enough.
:::

:::{choice} The position of the hour hand of a clock
:correct:

Correct. The hour hand spans a range of values between 1 to 12 so one bit is not sufficient. It will actually require 4 bits.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 4, Page 2**](4-representation-compression/2-sequences.md#self-check-1)
:::

A particular online retail company uses 9-bit binary sequences to identify each unique product for sale. Expecting to increase the number of products it sells, the company is planning to switch to 10-bit binary sequences. Which of the statements below best describes the consequence of using 10-bit sequences instead of 9-bit sequences?

:::{choice} Two more products can be identified uniquely.
Compute how many products can be identified before and after the change.
:::

:::{choice} Ten more products can be identified uniquely.
Compute how many products can be identified before and after the change.
:::

:::{choice} Twice as many products can be identified uniquely.
:correct:

Correct. Before 2{sup}`9`=512 products could identified and now 2{sup}`10`=1024 products can be identified.
:::

:::{choice} Ten times as many products can be identified uniquely.
Compute how many products can be identified before and after the change.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 4, Page 5**](4-representation-compression/5-binary.md#self-check-1)
:::

A particular program uses 4 bits to represent whole numbers. When that program adds the numbers 9 and 7, the result is given as 0. Identify the best explanation of the result.

:::{choice} Data was corrupted during the operation due to a technical glitch.
While data corruption is possible, it is not a likely explanation for the recurrence of the result as one can demonstrate with repeated attempts to add 9 and 7.
:::

:::{choice} The result was due to a round-off error.
There is no rounding done here.
:::

:::{choice} The result was due to an overflow error.
:correct:

Correct. 9+7=16, which is beyond the capacity of 4 bits to express. 0=(0000){sub}`2` is the first and 15=(1111){sub}`2` is the last integer expressible in a 4-bit system. 16=(10000){sub}`2` leads to an overflow.
:::

:::{choice} A floating-point representation was used to approximate the result.
0 is not an approximation of 16.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 4, Page 6**](4-representation-compression/6-compression.md#self-check-1)
:::

A film student records a movie on his smartphone and then saves a copy on his computer. He notices that the saved copy is of much lower image quality than the original. Which of the following could **NOT** be a possible explanation for the lower image quality?

:::{choice} The movie was saved using fewer bits per second (a lower bit rate) than the original movie.
This is likely what happened. Which one could NOT be a possible explanation?
:::

:::{choice} The copy of the movie file was somehow corrupted in the process of saving.
This is possible; however if the file is corrupted, it is unlikely to have a consistent negative impact on image quality.
:::

:::{choice} The movie was saved using a lossy compression technique.
This is very likely. Which one could NOT be a possible explanation?
:::

:::{choice} Whenever a file is saved from one computer to another, some information is always lost.
:correct:

Correct. It is possible to make exact duplicates of digital information without any loss.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 4, Page 6**](4-representation-compression/6-compression.md#self-check-2)
:::

A visual artist is processing a digital image. Which of the following describe a **lossless** transformation from which the original image can be recovered? *Choose two answers.*

:::{choice} Creating the negative of an image, where colors are reversed (dark areas appear light).
:correct:

Correct. This transformation is reversible and is an example of a lossless transformation.
:::

:::{choice} Blurring the edges of an image.
The blurring blends colors at the edges of the image and once colors have blended it is impossible to retrieve the original RGB values of the pixels involved.
:::

:::{choice} Creating a grayscale copy of an image.
The grayscale of an image replaces each RGB value with their average and once the amounts of red, green, and blue have been averaged together, it is impossible to retrieve the original RGB values of the pixels.
:::

:::{choice} Creating a vertically flipped copy of the image.
:correct:

Correct. This transformation is reversible and is an example of a lossless transformation.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

from [**Lab 4, Page 6**](4-representation-compression/6-compression.md#self-check-3)
:::

For which of the following kinds of data would *lossy* compression be okay? Check as many as apply.

:::{choice} The HTML code for this web page.
Would you be happy if some of the words on the page disappeared?
:::

:::{choice} Your computer's desktop picture.
:correct:

Correct. The picture could have a few wrong pixels and would still look okay.
:::

:::{choice} A live-action movie on Netflix.
:correct:

Correct. The movie could have a few corrupted frames and would still look okay.
:::

:::{choice} A cartoon on Netflix.
Actually, corrupted frames are more noticeable in a cartoon, which has solid areas separated by sharp edges. (Fortunately, using techniques such as run length encoding, it's relatively easy to get a lossless, highly compressed version of a cartoon.)
:::

:::{choice} A digital book, to be read on a computer.
Digital books aren't stored as pictures, but as text. Any error will be noticeable, as gibberish characters on the page.
:::
::::
