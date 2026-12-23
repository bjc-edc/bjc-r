# Explorar el movimiento

::::{learn}
A continuación se presentan trabajos de los artistas Josef Albers, Maya Hayuk, Vassily Kandinsky, Atta Kwami, Kazimir Malevich, Carlos Mérida, Piet Mondrian, Alma Thomas y Theo van Doesburg. Sus estilos son diferentes, pero todos están basados en polígonos o círculos.

<img src="../../../../img/1-introduction/Josef_Albers&#x27;s_painting_&#x27;Homage_to_the_Square&#x27;,_1965.jpg" alt="pintura &#x27;Homenaje al cuadrado&#x27; de Josef Albers" height="130"> <img src="../../../../img/1-introduction/GraphicArt_img/MayaHayuk1.jpg" alt="Maya Hayuk" height="150"> <img src="../../../../img/1-introduction/kandinsky-several-circles.jpg" alt="pintura de Kandinsky" height="180"> <img src="../../../../img/1-introduction/GraphicArt_img/AttaKwami_bobbo.jpg" alt="Atta Kwami" height="150"> <img src="../../../../img/1-introduction/1024px-Suprematist_Composition_-_Kazimir_Malevich.jpg" alt="pintura de Malevich" height="180"> <img src="../../../../img/1-introduction/GraphicArt_img/alma-big.jpg" alt="pintura de Alma Thomas" height="150"> <img src="../../../../img/1-introduction/Theo_van_Doesburg_Composition_VII_(the_three_graces).jpg" alt="pintura de van Doesburg" height="130">

:::{dropdown} Haz clic aquí para ver los créditos de las imágenes.
- Josef Albers, "Homenaje al cuadrado", 1965. Más información: [Albers Foundation](https://www.albersfoundation.org/art/highlights/study-for-homage-to-the-square-lone-light), [smarthistory.org](https://smarthistory.org/albers-homage-to-the-square/)
- Maya Hayuk, "Chemtrails Miami", 2013. Más información: [mayahayuk.com](http://mayahayuk.com/), [Wikipedia](https://en.wikipedia.org/wiki/Maya_Hayuk)
- Vassily Kandinsky, "Algunos círculos", 1926. Más información: [wassilykandinsky.net](https://www.wassilykandinsky.net/)
- Atta Kwami, "Bobbo", 2012. Más información: [attakwami.com](http://attakwami.com/)
- Kazimir Malevich, "Composición suprematista", 1915. Más información: [kazimir-malevich.org](https://www.kazimir-malevich.org/), [Wikipedia](https://en.wikipedia.org/wiki/Kazimir_Malevich)
- Alma Thomas, "Sin título (Music Series)", 1978. Copyright Museo de Arte Americano del Smithsonian. Más información: [wikiart.org](https://www.wikiart.org/en/alma-woodsey-thomas), [Wikipedia](https://www.georgiaencyclopedia.org/articles/arts-culture/alma-thomas-1891-1978)
- Theo van Doesburg, "Composición VII (Las tres gracias)", 1917. Más información: [wikiart.org](https://www.wikiart.org/en/theo-van-doesburg), [Wikipedia](https://en.wikipedia.org/wiki/Theo_van_Doesburg)
:::

**En este laboratorio**, dibujarás polígonos, para que puedas crear tu propia obra de arte: <img src="../../../../img/1-introduction/polygon-row.png" alt="polígonos regulares" class="noshadow" width="20%">

**En esta página**, explorarás los aspectos básicos para dibujar una forma en Snap!. Utilizaremos el bloque `repetir` para iterar sobre el mismo código múltiples veces.
::::

::::::{for-you-to-do}
{ap-standard}`AAP-2.A, AAP-3.A part b`

1. ![Trabaja con tu compañero](../../../../img/icons/work-with-a-partner.es.png) ![Escribe tus ideas](../../../../img/icons/write-out-thoughts.es.png) Describe qué hará el objeto al seguir el algoritmo que se presenta a continuación:

   ```{image} ../../../../img/1-introduction/repeat-4(move-100-turn-right-90).es.png
   :alt: "repetir (4) (mover (100), girar (90))"
   :class: indent
   ```

   :::{sidenote}
   Un **algoritmo** (*algorithm*) es una secuencia de pasos que usualmente ejecuta una computadora.
   :::

2. Inicia sesión en [Snap!](http://snap.berkeley.edu/run) y construye el programa para probar tu hipótesis.

   1. Haz clic para ejecutar y observa qué hace el objeto.
   2. Haz clic en el bloque ![bajar lápiz](../../../../img/1-introduction/pen-down.es.png) y luego haz clic en el código para ejecutarlo de nuevo.

   :::{endnote}
   Se puede hacer clic en el bloque `bajar lápiz` (o en cualquier bloque) en la paleta de bloques que se encuentra al lado izquierdo del área de trabajo, o bien cualquier bloque dentro del área de trabajo para ejecutarlo. Si se hace clic dentro del código, el programa completo es ejecutado.
   :::

3. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) Analiza *por qué* el código hace lo que se muestra en pantalla.

4. ![Habla con otra pareja](../../../../img/icons/talk-with-another-pair-mini.png)Compara tu trabajo con otro compañero. En el caso que tu código se comporte de forma diferente, revisa ambos.

   :::::{take-note}
   **Usar pasos visibles**

   Snap! cuenta con una herramienta llamada **Pasos visibles**, que permite controlar la velocidad de ejecución de los bloques dentro del código.

   - Haz clic en el botón "Pasos visibles" (<img src="../../../../img/2-complexity/visible-stepping.png" alt="Botón Pasos visibles, con dos huellas" class="nopadtb">), y ajusta la barra de deslizamiento para controlar la velocidad de ejecución. Al momento en el que se ejecuta el código, el objeto seguirá la velocidad ingresada y resaltará el bloque actual de ejecución en color <span style="color: black; background-color:cyan">cian</span>.

     ::::{endnote}
     :::{dropdown} Haz clic para abrir un video de cómo ajustar la barra de deslizamiento de los Pasos visibles.
     ```{image} ../../../../img/1-introduction/visible-stepping.es.gif
     :alt: "Animación que muestra cómo usar Pasos visibles en Snap!"
     :height: 450px
     ```
     :::
     ::::

   - Es posible reducir la velocidad de ejecución paso por paso, de esta forma se le dice a Snap! el momento de ejecutar el siguiente paso. Mueve la barra de deslizamiento hasta la izquierda y luego presiona el botón de Ejecutar/Pausa (![botón de pausa con icono de reproducir/pausar](../../../../img/sys/play-pause-button.png)) para ver qué sucede en cada paso del código.

   Usar Pasos visibles es de utilidad si se necesita analizar el código de alguien más ya que es posible ver la ejecución en velocidad humana en lugar de velocidad de máquina. Es una funcionalidad muy útil para la depuración (*debugging*) cuando se busca identificar qué va mal en nuestro código.
   :::::

5. ![Intercambio de parejas](../../../../img/icons/pair-programming-swap-mini.png) Intercambia los puestos si trabajas en pareja. Luego realiza el siguiente experimento:

   :::{sidenote}
   Se puede colocar el objeto en el centro del escenario con el bloque ![ir a x: (0) y: (0)](../../../../img/blocks/go-to-x-y-0-0.es.png) y se puede restablecer la dirección a la que apunta con el bloque ![apuntar en dirección (90)](../../../../img/blocks/point-in-direction-90.es.png).
   :::

   1. Cambia el valor 100 por 50 en el bloque `mover` haciendo clic en 100 y escribiendo 50 en su lugar. Luego haz clic en el código de nuevo para ejecutarlo con el nuevo valor.

   2. Haz clic en el bloque ![quitar](../../../../img/blocks/clear-full-size.es.png) en la paleta de bloques: "Lápiz".

   3. Cambia el número en el bloque `girar` y ejecuta el programa otra vez... y otra... y otra más.

   4. `Limpia` el escenario de nuevo, ahora cambia el número en el bloque repetir. ![repetir (4){}](../../../../img/1-introduction/repeat-4.es.png)

   5. Experimenta con los valores en los bloques `girar` y `repetir`. Intenta dibujar un triángulo con los tres lados iguales.

   6. Usa el bloque <span class="center">![fijar tamaño de lápiz a ()](../../../../img/blocks/set-pen-size-to-blank.es.png)</span> para ajustar el tamaño del lápiz a diferentes valores como 4, 10 o 50. Luego haz clic de nuevo en los bloques `repetir`, `mover`, `girar`.

      :::{endnote}
      Para cambiar el tamaño del lápiz se debe hacer *clic* en el bloque `cambiar tamaño del lápiz`.
      :::

   7. Usa el bloque ![fijar tonalidad del lápiz a 'cuadrado color magenta'](../../../../img/blocks/set-pen-color-full-size.es.png) para experimentar con el color del lápiz.
::::::

:::{if-time}
6. Experimento: ¿Qué deja un trazo?

   1. Mueve el personaje arrastrándolo a una nueva ubicación. ¿Deja un trazo en el escenario mientras se mueve?
   2. Mueve el personaje haciendo clic en el bloque ![mover (50) pasos](../../../../img/1-introduction/move-50.es.png). ¿Deja algún trazo mientras se mueve?
   3. ¿Hacer clic en el bloque ![ir a x:(0) y:(0)](../../../../img/blocks/go-to-x-y-0-0.es.png) deja algún trazo?

7. ```{image} ../../../../img/1-introduction/sphere.png
   :alt: "esfera"
   :class: imageRight
   :height: 100px
   ```

   Asegúrate de guardar tu otro trabajo, luego [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/1-introduction/U1L3-Sphere.es.xml)\
   Experimenta con las secuencias y mira dentro de ellas para averiguar cómo funcionan. ¿Podrías cambiar los tamaños o los colores para hacerlo más interesante?
:::

{anchor}`vocab-1`

::::{vocab}
:size: full
:class: AP-only

**: Algoritmos** y **pseudocódigo**

{ap-standard}`AAP-2.A.1, AAP-2.A.2, AAP-2.A.3`

Un **algoritmo** (*algorithm*) es una secuencia de pasos que usualmente ejecuta una computadora. El algoritmo no requiere estar escrito en un lenguaje de programación en particular, ni siquiera en un lenguaje de programación. Puede ser escrito en nuestro lenguaje natural en la forma de una secuencia de oraciones que realiza una serie de actividades. Se conoce a un algoritmo escrito en lenguaje natural como **pseudocódigo** (*pseudocode*). Una vez que se tiene la idea clara de los pasos a ejecutar, el algoritmo puede escribirse en el lenguaje de programación de tu elección.

:::{endnote}
¿Cuál es el propósito del "pseudocódigo"? "Pseudo" significa, literalmente, "falso o irreal"; ¿Por qué escribir un algoritmo en nuestro lenguaje natural en lugar de uno tan preciso como Snap!? Si fueras a programar utilizando un lenguaje cargado de puntuación, diseñar tu programa en pseudocódigo te ayudaría a enfocarte en las ideas más importantes en lugar de los detalles como los signos de puntuación o un punto y coma. Sin embargo, el pseudocódigo no es tan necesario en un lenguaje como Snap!. Además, el pseudocódigo puede hacer que te hagas ilusiones acerca de lo que es capaz de hacer una computadora (como por ejemplo, "Selecciona los números ganadores para la lotería de mañana; anótalos y compra el billete de lotería" o "Aquí está la melodía; escribe la armonía").
:::
::::

:::::{for-you-to-do}
8. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.A.1"

   ¿Cuáles de los siguientes son ejemplos de algoritmos?

   :::{choice} Código de Snap! que suma dos números.
   Este es un ejemplo de un algoritmo, pero no es el único en esta lista.
   :::

   :::{choice} Direcciones para ir de un punto a otro en un mapa.
   Este es un ejemplo de un algoritmo, pero no es el único en esta lista.
   :::

   :::{choice} Una secuencia de diferentes movimientos que haces en un videojuego.
   Este es un ejemplo de un algoritmo, pero no es el único en esta lista.
   :::

   :::{choice} Una receta para hornear un pastel con medidas e instrucciones precisas.
   Este es un ejemplo de un algoritmo, pero no es el único en esta lista.
   :::

   :::{choice} Todo lo anterior.
   :correct:

   ¡Correcto! Todos estos son algoritmos, o secuencias de pasos.
   :::
   ::::
:::::

:::{div}
:class: takeItTeaser

![Arte en Snap! inspirado por el arte de Malevich](../../../../img/1-introduction/Malevich/malevich01.png) ![Arte en Snap! inspirado por el arte de Malevich](../../../../img/1-introduction/Malevich/malevich02.png) ![Arte en Snap! inspirado por el arte de Malevich](../../../../img/1-introduction/Malevich/malevich03.png) ![Arte en Snap! inspirado por el arte de Malevich](../../../../img/1-introduction/Malevich/malevich04.png)
:::

:::::{take-it-further}
::::{div}
:class: list-upper-alpha

1. **Rectángulos sólidos.** Prepara y ejecuta el siguiente código:

   ```{image} ../../../../img/1-introduction/flat.es.png
   :alt: "apuntar en dirección (45); fijar el parámetro (fpunta de lápiz plana) a (verdadero); fiar tamaño de lápiz a (20); bajar lápiz; mover (150) pasos"
   :class: indent
   ```

   El bloque celeste titulado `fijar el parámetro` se encuentra en la paleta "Sensores", de la siguiente forma ![fijar el parámetro (captura de video) a ( )](../../../../img/1-introduction/vid-cap.es.png). Se debe hacer clic en el espacio en forma de hexágono para definir el valor como "Verdadero" (aparece con un signo de verificación verde). Para estar seguro de la diferencia que hace la acción "punta de lápiz plana", intenta hacer clic en el espacio en forma de hexágono de nuevo para ejecutar el código con la opción con el valor "Falso". Por supuesto, se puede cambiar todos los valores, o bien hacer que el programa los defina de forma aleatoria.

2. **Familias de colores.** Haz clic en el ícono de Archivo en el menú y luego selecciona la opción "Bibliotecas..." Luego busca la biblioteca titulada "Colores and Crayones" y haz clic en "Importar."

   ```{image} ../../../../img/1-introduction/libs.es.png
   :alt: "Menú de Archivo de Snap!"
   :class: indent
   ```

   ![Cuadro de diálogo para improtar la biblioteca de "Colores y pinturas"](../../../../img/1-introduction/color-lib.es.png)

   En la paleta "Lápiz" se puede encontrar ahora el bloque `fijar color de lápiz a`. Las computadoras pueden desplegar millones de colores, pero a menos que sea necesario hacer coincidir exáctamente con un color en específico, no hace falta complicarse por hacerlo coincidir a menos que tengas la combinación correcta. La biblioteca de colores fuciona como una caja de crayones, brinda una selección de los colores más utilizados y se encuentran clasificados en familias. De esta forma si deseas incluir una variedad de tonos marrones, selecciona un número entre 30 y 39.

   ```{image} ../../../../img/1-introduction/brown.png
   :alt: "bloque de fijar el color del lápiz con la opción de \"marrones\" seleccionada y que muestra un submenú donde se selecciona la opcón \"34 chestnut #954535\""
   :class: indent
   ```

3. ```{image} ../../../../img/1-introduction/1024px-Suprematist_Composition_-_Kazimir_Malevich.jpg
   :alt: "pintura de Malevich"
   :class: imageRight
   :height: 180px
   ```

   En el lado derecho se presenta una pintura del artista Kazimir Malevich. Los elementos en la pintura son rectángulos, tanto de forma horizontal como en un ángulo de 45 grados, en ocasiones unos grados más y otras unos grados menos. Se pueden posicionar los rectángulos de forma aleatoria. El resultado de tu trabajo no necesariamente se debe ver así. Eres un artista, ¡inténtalo!

   :::{dialogue}
   <strong>Morgan:</strong> Si se despliegan rectángulos de forma aleatoria, los cuadrados más grandes van a cubrir a los más pequeños. Se deberían desplegar los rectángulos grandes primero y dejar los pequeños para el final.

   <strong>Omar:</strong> Sé que nuestro trabajo no se parece a la versión original, pero me gusta la forma en que aparece el rectángulo grande de color negro. Pienso que da una estructura a la pintura, con una parte superior y una parte inferior. Me gustaría incluir uno igual en mi trabajo.

   <strong>Jasmine:</strong> Me gusta la idea de dibujar líneas muy gruesas *sin* usar el bloque `punta de lápiz plana` y obtener resultados interesantes como aparecen a continuación:

   ```{image} ../../../../img/1-introduction/curl.png
   :alt: "forma de cuerno curvado hecha de círculos superpuestos en diferentes colores"
   :class: indent
   ```
   :::

4. ```{image} ../../../../img/1-introduction/Theo_van_Doesburg_Composition_VII_(the_three_graces).jpg
   :alt: "pintura de van Doesburg"
   :class: imageRight
   :height: 130px
   ```

   Hacia el lado derecho se presenta una pintura de Theo van Doesburg. Se pueden apreciar detalles en común con la pintura de Malevich, principalmente el uso de rectángulos como elementos de diseño. Sin embargo no tiene rectángulos inclinados, en su lugar se necesita que los rectángulos no estén encima unos de otros por lo que deben ser reducidos para evitar colisiones. Se puede usar el bloque ![((brillo) en (mí mismo)) = 0](../../../../img/1-introduction/blackp.es.png) para identificar si el fondo detrás del elemento es negro y no el color de otro objeto.
::::
:::::
