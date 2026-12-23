# Seguir a otro objeto

:::{learn}
**En esta página**, modificarás el programa para que el personaje no se mueva siempre, solo hasta que se toquen.
:::

:::::{for-you-to-do}
1. Cambia el código de **Seguidor** para que apunte hacia **Líder** solo hasta que toque **Líder**. (Las siguientes instrucciones muestran cómo hacerlo).

   1. Selecciona a **Seguidor** haciendo clic en su botón debajo del escenario.

   2. Reemplaza el bloque `por siempre` con un bloque `repetir hasta que`.

   3. Arrastra ![¿tocando ()?](../../../../img/1-introduction/touching.es.png) al espacio hexagonal del bloque `repetir hasta que`. Configúralo para que se repita hasta que esté `tocando` a **Líder**.

      ::::{endnote}
      :::{dropdown} Haz clic para ver un video de la elaboración de este código.
      ```{image} ../../../../img/1-introduction/replacing-code.es.gif
      :alt: "Reemplazar código"
      :width: 700px
      :height: 600px
      ```
      :::
      ::::

2. Haz lo mismo con el **Líder**. Cambia tu código para seguir el puntero de tu ratón solo hasta que esté `tocando` a **Seguidor**.

3. Prueba tu programa para ver si hace lo que quieres:

   - Al hacer clic en <img src="../../../../img/1-introduction/green-flag_button.png" alt="botón de bandera verde" height="1.6em">, el **Líder** (el gris) debe seguir el puntero de tu ratón y el **Seguidor** debe seguir girando para mirar al **Líder**.
   - Si acercas a **Líder** lo suficiente como para tocar a **Seguidor**, ambos personajes deberían dejar de moverse.

4. Hasta ahora, el **Seguidor** *apunta* hacia el **Líder**, pero no *se mueve* hacia él.

   1. Agrega una línea de código a la secuencia de comandos de **Seguidor** para que persiga a **Líder**. Aquí está la idea:

      :::{sidenote}
      Rellena el espacio de entrada en el bloque `mover` con un número pequeño para que el **Seguidor** no atrape al **Líder** demasiado rápido.
      :::

      ```{image} ../../../../img/1-introduction/move-tiny.es.png
      :alt: "cuando se pulse bandera verde: repetir hasta (tocando (Líder)?) { apuntar hacia (Líder) mover () pasos ← Comentario: Escribe un número bajo en este espacio vacío. }"
      :class: indent
      ```

   2. ¿Qué sucede si los personajes ya se están tocando? Es decir, ¿qué sucede si arrastras un personaje encima del otro y luego haces clic en la bandera verde? ¿Por qué?

      {ap-standard}`AAP-2.K.5`

   3. ¿Qué sucede si la entrada para `mover` es 0?

      {ap-standard}`AAP-2.K.4`

   {anchor}`vocab-1`

   :::{vocab}
   :size: full

   \: **Bucle infinito**

   Cuando un programa sigue haciendo lo mismo y nunca se detiene, se llama **bucle infinito** (*infinite loop*).
   :::
:::::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

{ap-standard}`AAP-2.K.3`

::::{sidenote}
:size: big

:::{div}
:class: pseudop

El lenguaje utilizado en el examen AP no permite espacios en los nombres de las entradas (como {var}`número de peces`) o en los procedimientos definidos por el programador (como `ratón y`, que no está integrado en su idioma). Así que este ejemplo los traduce a `numPeces` y `ratónY()`.
:::

:::{div}
:class: pseudop

El motivo de incluir `()` o un cuadro después de `ratónY` se debe a que `ratónY()` es una llamada de procedimiento a pesar de que no toma ninguna entrada.
:::
::::

El guion

```{image} ../../../../img/1-introduction/example-repeat-until.es.png
:alt: "repetir hasta que (ratón y < 0) {decir (número de peces)}"
:class: indent
```

se escribiría como

:::{div}
:class: pre-container indent

```text
REPEAT UNTIL (ratónY() < 0)
{
    DISPLAY(numPeces)
}
```
:::

o ![un rectángulo gris con bordes redondeados que contiene todo lo siguiente: en la primera línea, primero las palabras 'REPEAT UNTIL' en mayúsculas y después un rectángulo más pequeño que contiene 'MouseY () < 0' y en la segunda lína un rectángulo blanco con bordes redondeados que contiene en la primera línea la palabra 'DISPLAY' en mayúsculas y luego un rectángulo blanco más pequeño que contiene 'numFish'](../../../../img/1-introduction/repeat-until-blocktran.es.png)

Recuerda, no necesitas aprender a escribir el idioma inventado que se usa en el examen AP. Solo tienes que ser capaz de leer y responder preguntas al respecto.
:::::

::::{for-you-to-do}
5. Prueba tu programa varias veces. ![Intercambio de parejas de programación](../../../../img/icons/pair-programming-swap.es.png)

6. En este momento, cuando los personajes se encuentran, simplemente se detienen. Haz que tengan una conversación cuando se detengan. Puedes hacerlo agregando un código como este a la secuencia de comandos del **Líder**. Inventa tu propia conversación. Puedes utilizar cualquier idioma en el que sepas escribir.

   :::{sidenote}
   :size: big

   El **Líder** hace las cosas por sí mismo. También le dice al **Seguidor** qué hacer y cuándo hacerlo. Este código pone al **Líder** a cargo de **Seguidor**.
   :::

   {anchor}`vocab-2`

   :::{vocab}
   \: **Segmento de código**

   {ap-standard}`CRD-2.B.2, AAP-2.B.2, AAP-2.B.6`

   Un **segmento de código** (*code segment*) es una secuencia de instrucciones conectadas que llevan a cabo una acción determinada, como la que se muestra a la izquierda, que anima una conversación. Las instrucciones en el segmento de código se llevan a cabo en orden, de arriba a abajo.
   :::

   ![Diálogo simple sobre ir a comer](../../../../img/1-introduction/simpledialogue-going-to-lunch.es.png)

:::{endnote}
Para evitar que los dos personajes se queden pegados uno al otro sin poder moverse, los personajes necesitarán un poco de espacio entre ellos y algo de tiempo antes de que comience la persecución. Añadir bloques como estos puede ayudar.

```{image} ../../../../img/1-introduction/U1L5p2-PuppySeparation_1.es.png
:alt: "ir a x:(-200) y:(-50); esperar (1) segs"
:class: indent
```

```{image} ../../../../img/1-introduction/U1L5p2-PuppySeparation_2.es.png
:alt: "ir a x:(200) y:(-50); esperar (1) segs"
:class: indent
```
:::

```{image} ../../../../img/icons/save-now.es.png
:alt: "Guarda tu trabajo"
:class: imageRight
```
::::

::::{if-time}
7. Pon disfraces a los personajes.

   :::{endnote}
   Puedes utilizar una imagen de Internet arrastrándola a la ventana Snap!.
   :::

8. Cambia el fondo del escenario.

   :::{endnote}
   Hay instrucciones en la sección 'Si hay tiempo...'' en [Unidad 1 Laboratorio 2 Página 3: Personalizar y depurar errores (*debugging*)](../2-gossip-and-greet/3-customizing.md).
   :::
::::

:::::{for-you-to-do}
9. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.K.4"

   Cuando se ejecuta el código de abajo, ¿cuál describe correctamente cuántas veces el sprite se mueve 10 pasos y por qué?

   ```{image} ../../../../img/1-introduction/1-5-2-less-than.es.png
   :alt: "apuntar en dirección (90); ir A x:(0) y:(0); repetir hasta ((posición x)<(0)) {avanzar (10) pasos}"
   :class: indent
   ```

   :::{choice} 0 veces
   El sprite se mueve porque la posición inicial en x no es menos que cero.
   :::

   :::{choice} 1 vez
   El sprite se mueve más de una vez porque la posición x siempre será mas que cero.
   :::

   :::{choice} 10 veces
   El sprite se mueve más de 10 veces porque la posición x siempre será mas que cero.
   :::

   :::{choice} Para siempre
   :correct:

   ¡Correcto! La posición x nunca será menos que cero, por lo que el sprite continuará moviéndose en incrementos de 10 pasos.
   :::
   ::::

10. {anchor}`self-check-2`

    ::::{self-check}
    :standard: "AAP-2.K.5"

    Cuando se ejecuta el código a continuación, ¿cuántas veces se mueve el sprite 10 pasos?

    ```{image} ../../../../img/1-introduction/1-5-2-greater-than.es.png
    :alt: "apuntar en dirección (90); ir A x:(100) y:(0); repetir hasta ((posición x)>(0)) {avanzar (10) pasos}"
    :class: indent
    ```

    :::{choice} 0 veces
    :correct:

    ¡Correcto! El sprite comienza en una posición x mayor que cero, por lo que el sprite no se moverá en absoluto.
    :::

    :::{choice} 1 vez
    El sprite no se mueve porque comienza en una posición x mas que cero.
    :::

    :::{choice} 10 veces
    El sprite no se mueve porque comienza en una posición x mas que cero.
    :::

    :::{choice} Para siempre
    El sprite no se mueve porque comienza en una posición x mas que cero.
    :::
    ::::
:::::
