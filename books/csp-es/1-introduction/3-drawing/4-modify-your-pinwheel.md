# Modificar tu molinete

:::{learn}
**En esta página**, modificarás el código existente de `molinete` con el objetivo de usarlo para dibujar una gran variedad de formas.

```{image} ../../../../img/1-introduction/assorted-pinwheels.png
:alt: "variedad de molinetes"
:class: indent
```
:::

## Agregar múltiples entradas

Recuerda la forma en la que *generalizaste* el programa original de molinete: agregaste un campo de entrada llamado {var}`número de ramas`, el cual controlaba el ángulo de rotación del cursor. Si agregamos *más* campos de entrada, es posible generalizar otros aspectos del programa.

:::::{for-you-to-do}
1. Si aún no has abierto el proyecto U1L3-Molinete, ahora es el momento.

2. {ap-standard}`AAP-3.A part b`

   Experimenta con un campo de entrada para el segundo bloque `mover` que se encuentra en el código de `molinete`. A continuación se muestra una toma de pantalla del lugar específico.

   1. ![Habla con tu pareja](../../../../img/icons/talk-with-your-partner.es.png) En primer lugar, hagamos una predicción. ¿Qué crees que pasará al hacer cambios en dicho valor?

      ```{image} ../../../../img/1-introduction/pinwheel-change-second-move-input.es.png
      :alt: "bloque de molinete con un comentario que pide a los estudiantes que experimenten con esta entrada para el segundo bloque mover"
      :class: indent
      ```

   2. Luego prueba con varios valores entre -100 y 0.

   3. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) ¿Qué ha pasado? ¿Cómo se compara el resultado con tu predicción? ¿Cuál es el impacto en el cambio del valor en el comportamiento del cursor? ¿Cuál es el impacto en la imagen que se presenta en el escenario?

      ```{image} ../../../../img/1-introduction/Blockswith-Inputs_img/asteriskpolygonCycleBW.gif
      :alt: "Animación del ciclo de un asterisco a un polígono"
      :class: indent
      :height: 200px
      ```

3. :::{sidenote}
   :size: big

   En el caso de ser necesario, revisa el procedimiento para agregar un campo de entrada en [Unidad 1 Laboratorio 3 Página 3: Bloques con entradas](3-blocks-with-inputs.md).
   :::

   Agrega un *segundo campo de entrada* para controlar la cantidad de "espera" que el cursor realiza antes de cada giro para llegar a la vuelta completa a 360°.

   1. Edita el bloque `molinete`, haz clic en el signo "+" que se encuentra al final y agrega un **parámetro** (**elige la etiqueta "Texto"**). Escribe `respaldo:` como se muestra más abajo y haz clic en "Aceptar".

      ::::{endnote}
      :::{dropdown} Mira un video de los pasos a y b.
      ![un video sobre cómo editar el bloque 'molinete, ramas: ()',haciendo clic sobre el signo de sumar a la derecha del bloque sombrero, escribiendo 'respaldo' en el texto de título, haciendo clic en 'Aceptar', haciendo clic sobre el signo de sumar a la derecha al final del bloque sombrero de nuevo, escribiendo 'respaldo' como nombre de la entrada, haciendo clic en 'Aceptar', mostrando el bloque ahora que aparece como 'molinete, ramas: () respaldo: ()'](../../../../img/1-introduction/create-input-name.es.gif)
      :::
      ::::

   2. Luego haz clic en el signo "+" hacia el final y agrega un parámetro (elige "Parámetro"), y ponle nombre {var}`respaldo`.

   3. Arrastra el nuevo parámetro {var}`respaldo`, luego colócalo en el lugar que le corresponde en el código de `molinete`. Luego presiona en "Aceptar" o "Aplicar."

   4. Revisa que el cambio efectuado con el campo de entrada {var}`respaldo` funcione correctamente al ejecutar el bloque `molinete`. Revisa que se obtenga el resultado esperado. Depura cualquier problema de ser necesario.

4. :::{sidenote}
   Usa un bloque de la categoría: "Operadores".
   :::

   Cambia el código de `molinete` para que el campo de entrada {var}`respaldo` acepte únicamente valores *positivos* (entre 0 y 100).

   ::::{endnote}
   :::{dropdown} Clic para ejemplos de entradas para probar.
   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-20.es.png
   :alt: "molinete, ramas: (6) respaldo: (20)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-20-result.png
   :alt: "Un hexágono grande con el extremo derecho extendido 20 pasos fuera del hexágono. La longitud total de cada lado es 100 pasos."
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-50.es.png
   :alt: "molinete, ramas: (6) respaldo: (50)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-50-result.png
   :alt: "Un hexágono mediano con el extremo derecho extendido 50 pasos fuera del hexágono. La longitud total de cada lado es 100 pasos."
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-80.es.png
   :alt: "molinete, ramas: (6) respaldo: (80)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-branches-6-backup-80-result.png
   :alt: "Un hexágono pequeño con el extremo derecho extendido 80 pasos fuera del hexágono. La longitud total de cada lado es 100 pasos."
   :class: indent
   ```
   :::
   ::::
:::::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

{ap-standard}`AAP-3.C.1, AAP-2.K.2`

::::{div}
:class: pseudop

La definición del comando personalizado `molinete` que se muestra a continuación

```{image} ../../../../img/1-introduction/pinwheel-definition.es.png
:alt: "molinete, ramas: (número de ramas) { repetir(número de ramas) { mover (100) pasos mover (-37) pasos girar (360 / número de ramas) grados } }"
:class: indent
```

se escribe en inglés con la siguiente notación

:::{div}
:class: pre-container indent

```text
PROCEDURE molinete(numeroDeRamas)
{
    REPEAT numeroDeRamas TIMES
    {
        mover(100)
        mover(-37)
        girar_sentidodelreloj(360 / numeroDeRamas)
    }
}
```
:::

or ![PROCEDURE molinete(numeroDeRamas) { REPEAT numeroDeRamas TIMES { mover(100) mover(-37) girar_sentidodelreloj(360 / numeroDeRamas) } }](../../../../img/1-introduction/pinwheel-blocktran-definition.es.png)
::::

::::{endnote}
:::{div}
:class: pseudop

Los procedimientos `mover()` y `girar_sentidodelreloj()` no forman parte del lenguaje AP, por lo que están escrito en minúsculas, de la misma forma que otros procedimientos definidos por el programador.
:::

:::{div}
:class: pseudop

Ten en cuenta que el bloque sombrero, <img src="../../../../img/1-introduction/pinwheel-hat-block.es.png" alt="molinete, ramas: (número de ramas)" class="nopadtb">, se escribiría como `PROCEDURE molinete(numeroDeRamas)`. La palabra `procedure` (procedimiento) te indica que la línea de código es como un bloque sombrero; el nombre de la variable entre paréntesis en esa línea es la entrada que toma el procedimiento.
:::
::::
:::::

:::{for-you-to-do}
5. Agrega otro parámetro con el título {var}`tamaño`, su función será la de controlar el valor del *primer* bloque `mover`.

   ```{image} ../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3-PinwheelwithInputs.png
   :alt: "molinete, ramas: (número de ramas) tamaño: (tamaño respaldo: (respaldo))"
   :class: indent
   :width: 700px
   ```

6. Prueba con una variedad de valores en el programa `molinete`.

   ```{image} ../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3-PinwheelwithInputs1.es.png
   :alt: "setup; molinete, ramas: (6) tamaño: (80) respaldo: (20)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-80-6-20-result.png
   :alt: "imagen resultado de molinete, ramas: (6) tamaño: (80) respaldo: (20)"
   :class: indent noshadow
   ```

   ```{image} ../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3-PinwheelwithInputs2.es.png
   :alt: "molinete, branches: (5) size: (80) respaldo: (60)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/pinwheel-80-5-60-result.png
   :alt: "imagen resultado de molinete, ramas: (5) tamaño (80) respaldo: (60)"
   :class: indent noshadow
   ```

7. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Convenser sobre qué valores dibujarán un polígono o un asterisco. ![Guarda tu trabajo.](../../../../img/icons/save-mini.png)

   ```{image} ../../../../img/1-introduction/polygon-result.png
   :alt: "polígono"
   :class: indent noshadow
   ```

   ```{image} ../../../../img/1-introduction/asterisk-result.png
   :alt: "asterisco"
   :class: indent noshadow
   ```
:::

::::{take-note}
**Consejos para depuración: Organiza tu código**

Una buena práctica para evitar errores en el programa es, prioritariamente, mantener el código organizado al borrar todos los bloques que no se utilizan. Normalmente arrastramos bloques para hacer pruebas, pero se pueden quedar en el espacio de trabajo sin uso. Se puede usar la opción **ordenar** haciendo clic-derecho (o control-clic en Mac) en el área de trabajo para organizar los bloques. Se puede **eliminar o eliminar un bloque o código** arrastrándolo hacia afuera del área de trabajo hacia la paleta de funciones al lado izquierdo, o bien seleccionando la opción "eliminar" en el menú emergente al hacer clic-derecho. Clic para abrir el video del proceso. (Toma nota que es una funcionalidad diferente a la opción "eliminar definición de bloque...", la cual borra permanentemente un bloque personalizado y todas sus instancias en todo el proyecto.)

:::{dropdown} Clic para abrir el video del proceso
```{image} ../../../../img/2-complexity/Debugging/cleanup-deleting.gif
:alt: "Animación sobre cómo eliminar bloques arrastrándolos fuera de la paleta o escogiendo la opción de eliminar haciendo clic-derecho."
:class: indent
:height: 500px
```
:::
::::

:::{for-you-to-do}
8. Organiza el código de tu proyecto, si es necesario.
:::

{anchor}`exam-2`

::::{ap-exam}
:size: full

{ap-standard}`AAP-3.A.5`

:::{div}
:class: pseudop

La siguiente instrucción ![molinete, ramas: (6) tamaño: (80) respaldo: (20)](../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3-PinwheelwithInputs1.es.png) tendría la siguiente notación `molinete(6, 80, 20)` o <img src="../../../../img/1-introduction/pinwheel-blocktran.es.png" alt="un rectángulo blanco que contiene la palabra &#x27;molinete&#x27; en mayúsculas seguida de un rectángulo más pequeño que contiene las entradas&#x27;6, 80, 20&#x27;" class="nopadtb">.
:::

Posiblemente has escuchado que algunas personas utilizan el término "pseudocódigo" para referirse a este pseudo-lenguaje usado en el examen de principios AP CS, pero esto *no* es pseudocódigo. El pseudocódigo no es un lenguaje de programación, se usa cómo un lenguaje humano natural para describir un algoritmo.
::::

:::{if-time}
9. Encuentra los valores de entrada para `molinete` que hagan una figura en forma de círculo.
:::

:::::{for-you-to-do}
10. {anchor}`self-check-1`

    ::::{self-check}
    :standard: "AAP-3.B.4"

    Si estuvieras tratando de hacer la imagen de abajo, ¿qué describe correctamente la elección de usar o no un procedimiento para dibujar los molinetes?

    ```{image} ../../../../img/1-introduction/assorted-pinwheels.png
    :alt: "assortment of pinwheels"
    :class: indent
    ```

    :::{choice} No se deben usar procedimientos en este caso porque los molinetes son demasiado diferentes entre sí.
    Los procedimientos pueden manejar variaciones usando parámetros.
    :::

    :::{choice} Los procedimientos mejoran la eficiencia de dibujar molinetes, resultando en un dibujo más rápido de la imagen en la pantalla.
    Aunque los procedimientos pueden mejorar la eficiencia, no cambiarán el tiempo de dibujo para este proyecto.
    :::

    :::{choice} Los procedimientos permiten la colocación aleatoria de molinetes, agregando variación artística a la imagen.
    Usar un procedimiento no cambia si los nuevos molinetes pueden colocarse aleatoriamente o no.
    :::

    :::{choice} Los procedimientos facilitan la reutilización del código, permitiendo la fácil replicación de diseños de molinetes con diferentes parámetros de entrada.
    :correct:

    Correcto! Usar procedimientos promueve la reutilización del código y la adaptabilidad para diferentes diseños de molinetes.
    :::
    ::::
:::::

:::{div}
:class: takeItTeaser

<img src="../../../../img/1-introduction/Kandinsky/Stage (1).png" alt="Kandinsky-style overlapping circles"> <img src="../../../../img/1-introduction/Kandinsky/Stage (2).png" alt="Kandinsky-style overlapping circles"> <img src="../../../../img/1-introduction/Kandinsky/Stage (3).png" alt="Kandinsky-style overlapping circles"> <img src="../../../../img/1-introduction/Kandinsky/Stage (7).png" alt="Kandinsky-style overlapping circles">
:::

:::::{take-it-further}
```{image} ../../../../img/1-introduction/kandinsky-several-circles.jpg
:alt: "pintura de Kandinsky"
:class: imageRight
:width: 300px
```

::::{div}
:class: list-upper-alpha

1. Al lado derecho se muestra una pintura de Vassily Kandinsky. Las cuatro pinturas que se presentan en la parte superior están inspiradas por el trabajo de Kandinsky, pero el tamaño y la posición de los círculos en la pintura original fueron cuidadosamente seleccionados, mientras las otras fueron incluidas aleatoriamente. También es posible notar que los círculos sólidos de Kandinsky no tienen un color uniforme. Por ejemplo, el círculo verde cerca de la parte superior derecha tiene destellos de verde claro en la orilla, un verde parcialmente oscuro dentro, un verde azulado en el borde del círculo interior y un fondo negro en el centro.

   :::{div}
   :class: narrowpurple

   Cuando dos colores sólidos se solapan, es posible apreciar los dos colores, o mejor dicho, un color nuevo entre dos. Para lograr este efecto en Snap!, antes de dibujar el segundo círculo debes usar el bloque ![fijar (transparencia) del lápiz a ()](../../../../img/1-introduction/set-transparency.es.png). Una transparencia con valor 0 significa que únicamente se puede ver el nuevo color; una transparencia con valor 100 resulta en la totalidad del color de fondo. Los valores intermedios determinan que color tiene más predominancia en la zona común.
   :::

   La mayoría de los círculos en el trabajo de Kandinsky son sólidos, pero unos pocos no lo son. Es más evidente en el círculo grande blanco cerca del centro de la pintura. Este tipo de círculos no tienen un ancho constante; si deseas que tu círculo tenga un aspecto similar cambia el tamaño del lápiz poco a poco mientras dibujas. Por supuesto, no tienes que hacer que tu trabajo se vea igual que los ejemplos proporcionados. Úsalos de inspiración, pero sé creativo, ¡eres el artista!.

2. Dibuja una pintura que se parezca más a un molinete real como se aprecia a continuación:

   ```{image} ../../../../img/1-introduction/pinwheel.png
   :alt: "Fotografía de un molinete con cuatro puntas. El molinete es rojo con un tallo verde y una tachuela plateada en el centro que une el molinete al tallo."
   :class: indent
   :height: 210px
   ```

   <span class="small">Copyright 2010 [Victoria Hudgins](http://asubtlerevelry.com/a-pinwheel-tutorial-the-easiest-ever/). Usado con permiso.</span>

   (Guarda tu proyecto; vas a necesitar el bloque `molinete` más adelante.)

   No debe verse igual al de la foto. Pero cada rama del molinete tiene esencialmente dos triángulos. Puedes encontrar útil para este ejercicio el bloque ![bloque llenar](../../../../img/1-introduction/fill.es.png).
::::
:::::
