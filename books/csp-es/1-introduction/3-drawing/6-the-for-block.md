# Iterar con un contador

:::{learn}
**En esta página**, realizarás iteraciones para repetir *y contar las repeticiones* con el objetivo de usar un contador para dibujar formas con patrones repetidos.

```{image} ../../../../img/prog/spiral.png
:alt: "espiral"
:class: indent
```

```{image} ../../../../img/1-introduction/nested-squares.png
:alt: "cuadrados anidados"
:class: indent
```
:::

Ya conoces las siguientes formas de repetir un grupo de comandos:

:::{sidenote}
:size: big

El bloque `por siempre` genera un *ciclo infinito* que funciona por siempre. Un ciclo infinito puede ser a veces el resultado de un error, aunque en algunos programas interactivos se *desea* que el programa se mantenga ejecutándose hasta que es detenido por el usuario.
:::

- ![bloque por siempre](../../../../img/blocks/forever.es.png) repite los bloques que se encuentran en su interior *por siempre*. (Se usó este bloque para hacer que Alonzo se mantuviera moviéndose en el laboratorio [Unidad 1 Laboratorio 1 Página 3: Programar un juego](../1-building-an-app/4-keeping-score.md))
- ![bloque repetir](../../../../img/1-introduction/repeat.es.png) repite los bloques en su interior un *número específico de veces*. (Se usó este bloque para dibujar formas en el laboratorio [Unidad 1 Laboratorio 3 Página 1: Explorar el movimiento](1-exploring-motion.md))

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Iteración**

{ap-standard}`AAP-2.J.1`

Los científicos de la computación definen una estructura de programa repetitivo como un *ciclo*, *repetición*, o **iteración** (*iteration*).

{ap-standard}`AAP-2.K.1`

El código puede repetirse `por siempre`, un número específico de veces (al usar `repetir`) o bien hasta que una condición específica se cumpla (por ejemplo al usar `repetir hasta que`, como se presentará en el Laboratorio 5).

```{image} ../../../../img/1-introduction/repeat-4(move-100-turn-right-90).es.png
:alt: "repetir (4) (mover (100), girar (90))"
:class: indent
```

```{image} ../../../../img/1-introduction/move-tiny-no-hat.es.png
:alt: "repetir hasta que (tocando (líder)?) { apunta hacia (líder) mover (1) pasos }"
:class: indent
```
:::

Algunas veces el código dentro de un ciclo necesita saber en qué iteración se encuentra (primera, segunda, etc.). Se puede usar el bloque

```{image} ../../../../img/prog/for.es.png
:alt: "para(i)=(1) hasta (10){}"
:class: imageCenter
```

para llevar el control, y se puede usar su contador en el código a repetir (está representado por defecto por la letra "i" ![i](../../../../img/blocks/variable-i.es.png)). Por ejemplo, el bloque `para` brinda la oportunidad de simplificar un código largo como el siguiente:

```{image} ../../../../img/looping/for-loop-equivalent.es.png
:alt: "decir (1) por (2) segs, decir (2) por (2) segs, decir (3) por (2) segs... decir (10) por (2) segs"
:class: indent
```

&nbsp; &nbsp; &nbsp; en <img src="../../../../img/1-introduction/for-loop-drag-i.es.gif" alt="para (i)= (1) hasta (10) {decir (i) por (2) segs}" class="noshadow" height="150">

Cada vez que el bloque `para` ejecuta el código en su interior, incrementa el valor del contador en 1, empezando con el primer valor y terminando en el último valor que aparece (en el ejemplo el 10).

:::{take-note}
El bloque `para` define con {var}`i` (letra i significa "índice") el nombre de contador de forma predeterminada. Puedes cambiar el nombre haciendo clic sobre él. Para usar el contador, arrástralo a la ubicación requerida.
:::

::::{for-you-to-do}
1. Construye el siguiente código que hace que el objeto diga los números del 1 al 10.

   ```{image} ../../../../img/1-introduction/for-i-1-10-say-i.es.png
   :alt: "para (i) = (1) hasta (10) {decir (i) por (2) segs}"
   :class: indent
   ```

   1. Luego modifica el código para que el objeto diga 0, 2, 4, 6, 8... hasta 30.
   2. Discute tu solución con tu compañero.

2. Experimenta con espirales.

   1. Construye el siguiente código y pruébalo:

      :::{sidenote}
      Este diseño recibe el nombre "cuadriral" porque es un **cuadr**ado esp**iral**.
      :::

      ```{image} ../../../../img/looping/squirral-script.es.png
      :alt: "bajar lápiz; para(longitud)=(1) hasta (100){mover(2Xlongitud) pasos; girar (90)}"
      :class: indent
      ```

   2. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Asegúrate de poder explicar la razón por la que el "cuadriral" se dibuja hacia afuera.

   3. Intenta cambiar el orden de 100 y de 1 en el bloque `para` en el código anterior. ¿Cuál es el resultado?

   4. Intenta cambiar el ángulo de vuelta en el código a otros valores, por ejemplo a 92, 126, etc.

   5. Cambia los valores dentro de `girar` y `mover` para obtener un resultado más parecido a un espiral normal similar a:

      ```{image} ../../../../img/prog/spiral.png
      :alt: "espiral"
      :class: indent
      ```

3. :::{div}
   :class: saveAs

   <span class="text">"U1L3-Cuadriral"</span>![Guarda tu trabajo con el nombre U1L3-Cuadriral](../../../../img/icons/save-this-as.es.png)
   :::

4. Abre el proyecto U1L3-Molinete. Construye un bloque `cuadrados anidados` que haga uso de los bloques `para` y `polígono` para dibujar cuadrados anidados. Proporciona un valor de entrada que dibuje {var}`número de cuadrados` a especificar, con cada cuadrado más grande que el anterior:

   ```{image} ../../../../img/1-introduction/nested-squares.png
   :alt: "cuadrados anidados"
   :class: indent
   ```
::::

::::{if-time}
5. Construye el bloque `polígonos anidados` que reciba el campo de entrada {var}`número de polígonos` y {var}`número de lados` para los polígonos a dibujar.

6. Construye un programa que dibuje 12 polígonos regulares, cada uno con un lado más que el polígono anterior, como se ve en el ejemplo a continuación.

   ```{image} ../../../../img/1-introduction/polygons.png
   :alt: "polígonos: triángulo que atraviesa un decágono"
   :class: indent
   ```

7. Predice el comportamiento del código que se presenta a continuación antes de ejecutarlo:

   ```{image} ../../../../img/1-introduction/nested-fors.es.png
   :alt: "para (dieces) = (0) hasta (9){ para (unos) = (0) hasta (9){ decir (unir (dieces) (unos)) por (0.3) segs}}"
   :class: indent
   ```

8. Construye un programa que cuente descendientemente números del 100 al 0, de 10 en 10 (esto es: 100, 90, 80, etc.).

9. Abajo se encuentran dos animaciones que hacen uso del código `molinete` con campos de entrada. Encuentra la forma de crear tus propias animaciones artísticas.

   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/pinwheelArray.gif
   :alt: "Animación de un conjunto de molinetes"
   :class: indent
   :height: 200px
   ```

   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/PinwheelWreathAnimation.gif
   :alt: "Animación de una corona de molinetes"
   :height: 200px
   ```

   :::{endnote}
   El código que se presenta a continuación puede darte la idea de cómo crear animaciones. El bloque `unificar` permite dibujar el molinete de inmediato.

   ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/animationCode.es.png
   :alt: "repetir y repetir{para(i)=(0) hasta (50){borrar;unificar{molinete, ramas:(12) tamaño:(50) respaldo:(i)}}}"
   :class: indent
   ```
   :::

10. ```{image} ../../../../img/1-introduction/mini-Albers-picture.png
    :alt: "cuadro al estilo de mini Albers"
    :class: imageRight
    :height: 180px
    ```

    Asegúrate de guardar tu otro trabajo, luego [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/1-introduction/U1L3-mini-Albers.es.xml)\
    Experimenta con la secuencia. ¿Podrías cambiar los tamaños o los colores para hacerlo más interesante?
::::

::::::{for-you-to-do}
11. {anchor}`self-check-1`

    :::::{self-check}
    :standard: "AAP-2.J.1"

    Dado el código del programa a continuación, ¿cuál será la salida?

    ```{image} ../../../../img/1-introduction/1-3-6-mystery-for-loop.es.png
    :alt: "para (i)=(1) hasta (4) {repetir (4) {avanzar ((i)*(20)) pasos; girar (90) grados}}"
    :class: indent
    ```

    ::::{choice}
    ```{image} ../../../../img/1-introduction/1-3-6-three-nested-squares.png
    :alt: "three nested squares"
    :class: noshadow
    ```

    :::{feedback}
    El patrón no se repite el número correcto de veces.
    :::
    ::::

    ::::{choice}
    :correct:

    ```{image} ../../../../img/1-introduction/1-3-6-four-nested-squares.png
    :alt: "four nested squares"
    :class: noshadow
    ```

    :::{feedback}
    Correcto! La forma muestra correctamente pasos crecientes con cuatro iteraciones y giros adecuados.
    :::
    ::::

    ::::{choice}
    ```{image} ../../../../img/1-introduction/1-3-6-spiral-of-nested-squares.png
    :alt: "three nested squares, growing in a spiral"
    :class: noshadow
    ```

    :::{feedback}
    El patrón no se repite el número correcto de veces.
    :::
    ::::

    ::::{choice}
    ```{image} ../../../../img/1-introduction/1-3-6-three-nested-triangles.png
    :alt: "three nested triangles"
    :class: noshadow
    ```

    :::{feedback}
    La forma no muestra el ángulo de giro correcto.
    :::
    ::::
    :::::
::::::

:::{div}
:class: takeItTeaser

<img src="../../../../img/1-introduction/bh/Stage (16).png" alt="Cuadrados anidados al estilo de mini Albers" width="200">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/bh/Stage (22).png" alt="Cuadrados anidados al estilo de mini Albers" width="200">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/bh/Costume(4).png" alt="Cuadrados anidados al estilo de mini Albers" width="200">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/bh/Costume(7).png" alt="Cuadrados anidados al estilo de mini Albers" width="200">
:::

:::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Encuentra la forma de usar el bloque `para` con el objetivo de enlazar cuadrados de la forma que se presenta en las imágenes. Construye un *bloque* con dos campos de entrada que permitan especificar la cantidad de cuadrados que contendrá la pintura y qué tan grande será el cuadrado actual en relación al anterior.

   ```{image} ../../../../img/icons/tough-stuff.es.png
   :alt: "Actividades desafiantes"
   :class: imageRight
   ```

   ```{image} ../../../../img/1-introduction/concentric-squares.png
   :alt: "Cuadrados concéntricos"
   :class: indent
   :width: 219px
   :height: 170px
   ```
:::

```{image} ../../../../img/1-introduction/Josef_Albers's_painting_'Homage_to_the_Square',_1965.jpg
:alt: "Pintura de Josef Albers"
:class: imageRight
:height: 150px
```

A la derecha se muestra una pintura de Josef Albers. A este pintor le interesaba experimentar con una variación de colores dentro de una "familia" de colores similares. Snap! permite hacer experimentos similares.

::::{div}
:class: list-upper-alpha

2. ¿Cuál es el color favorito del autor para esta actividad?

3. En el caso que no hayas comletado la actividad basada en el trabajo de Kazimir Malevich ![pintura de Malevich](../../../../img/1-introduction/Malevich-tiny.jpg) entonces [debes leerla ahora](1-exploring-motion.md) para aprender las funcionalidades de Snap! para *rectángulos sólidos* y *familia de colores*.

4. Si todavía no has completado la actividad Si hay tiempo núm. 10, debes hacerla para conocer cómo una versión simple de la idea de este proyecto.

5. Muy bien, ahora entremos en detalles.

   :::{div}
   :class: narrowpurple

   **Aleatoriedad:** Los cuatro ejemplos que se presentan arriba son diferentes a la pintura de Albers en el sentido que incluyen colores ocasionales que no son de la misma familia. Esto puede hacer las pinturas más interesantes para alguien que no comparta el interés de Albers en diferencias nínimas de color. *Demasiada* aleatoriedad puede, en cambio, hacer la pintura *menos* interesante. Compara los ejemplos que se presentan arriba; a la izquierda uno de ellos está basado claramente en la familia naranja. Otro de ellos tiene colores en violeta, verde, naranja, un poco de caos en el que se presenta en cuarta posición. Revisa de nuevo el proyecto "Conversando" en el caso que no recuerdes la forma de elegir algo en especial una de cada seis veces, o una de cada catorce veces. Otras opciones aleatorias que se pueden tomar son el número de cuadrados, la cantidad que se reducirá el tamaño del mismo en comparación con el siguiente, la posición horizontal y vertical de uno de los cuadrados en relación al siguiente (la figura es más interesante en las que la posición es diferente, con el resultado que el cuardado más pequeño no se encuentra necesariamente en el centro).
   :::

6. ![Ícono de actividades desafiantes](../../../../img/icons/tough-stuff-mini.png) ![Ícono de actividades desafiantes](../../../../img/icons/tough-stuff-mini.png) ![Ícono de actividades desafiantes](../../../../img/icons/tough-stuff-mini.png) Este bloque es un cuadriral, pero en lugar de cambiar el valor de `mover`, cambia el valor de `girar`:

   ```{image} ../../../../img/1-introduction/inspi.es.png
   :alt: "inspirar, repetir:(num) tamaño:(tamaño) ángulo:(angle) : para (i) = (1) hasta (num) {mover (tamaño) pasos; girar ((i) * (ángulo)) grados}"
   :class: indent
   ```

   1. Intenta dibujar el resultado posible con un ángulo de 2.

   2. A continuación construye el programa y prueba los siguientes valores:

      :::{sidenote}
      :size: big

      Es posible detener cada una de las pruebas con el botón "detener". <img src="../../../../img/1-introduction/stop_button.png" alt="botón detener" class="button"> Es útil si estás seguro que no pasará nada nuevo, ¡pero no lo decidas tan rápido!
      :::

      ```{image} ../../../../img/1-introduction/inspi-tests.es.png
      :alt: "inspirar, repetir (1000,10,80), (1000,5,1), (1000,5,7), (1000,5,13), (1000,10,77)"
      :class: indent
      ```

   3. ¿Qué ha pasado? ¿Puedes formular una teoría para predecir la forma que se dibuja para un ángulo en particular? (No hagas clic aquí a menos que necesites una pista muy evidente)

      :::{dropdown} (No hagas clic aquí a menos que necesites una pista muy evidente)
      Pista: Piensa en la divisibilidad.
      :::
::::
:::::
