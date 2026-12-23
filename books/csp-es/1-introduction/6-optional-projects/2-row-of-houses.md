# Línea de casas

:::{learn}
**En este proyecto**, vas a utilizar abstracciones dentro de abstracciones para construir una fila de casas.

```{image} ../../../../img/1-introduction/row-of-houses-size-100.png
:alt: "un dibujo de una fila de casas"
:class: indent noshadow
:height: 119px
```
:::

:::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U1-FilaDeCasas"</span>![Crea un proyecto nuevo y llámalo U1-FilaDeCasas](../../../../img/icons/new-project-called.es.png)
   :::

2. Crea un bloque `dibujar cuadrado` que tenga como entrada de {var}`tamaño`. Asegúrate de probarlo con diferentes entradas.

   :::{sidenote}
   Aprendiste a crear un bloque con una entrada en el [Laboratorio 3 Página 3: Bloques con entrada](../3-drawing/3-blocks-with-inputs.md).
   :::

   ```{image} ../../../../img/1-introduction/draw-square-size.es.png
   :alt: "dibujar cuadrado, tamaño: ()"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/square-size-100.png
   :alt: "un dibujo de un cuadrado"
   :class: indent noshadow
   ```

   ::::{endnote}
   :::{dropdown} Haz clic para ver una forma de `dibujar cuadrado` *sin* una entrada.
   ```{image} ../../../../img/1-introduction/draw-square-def-repeat-4(move-50-turn-right-90).es.png
   :alt: "repetir 4 (mover 50 pasos, girar 90 grados)"
   :class: indent
   ```
   :::
   ::::

3. Utilizando `dibujar` cuadrado como ejemplo de dónde comenzar, crea y prueba un bloque `dibujar triángulo` que tenga como entrada {var}`tamaño` y dibuje un triángulo equilátero.

   :::{sidenote}
   Aprendiste a hacer triángulos en el [Laboratorio 3 Página 2: Ángulos y giros](../3-drawing/2-exploring-snap-drawing-motion.md).
   :::

   ```{image} ../../../../img/1-introduction/draw-triangle-size.es.png
   :alt: "dibujar triángulo, tamaño: ()"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/triangle-size-100.png
   :alt: "un dibujo de un triángulo"
   :class: indent noshadow
   ```

4. Ahora utiliza `dibujar cuadrado` y `dibujar triángulo` juntos para crear bloques de `dibujar casa` que tengan como entrada {var}`tamaño` y dibujen la forma de una casa: un cuadrado que tenga encima un tejado en forma de triángulo.

   :::{sidenote}
   Es posible que tengas que depurar algunos errores para conseguir que las dos formas conecten correctamente.
   :::

   ```{image} ../../../../img/1-introduction/draw-house-size.es.png
   :alt: "dibujar casa, tamaño ()"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/house-size-100.png
   :alt: "un dibujo de una casa, formada por un cuadrado con un triángulo encima"
   :class: indent noshadow
   ```
:::::

:::{take-note}
Utilizar un bloque dentro de otro bloque es una forma de *abstracción*.
:::

:::{for-you-to-do}
5. Por último, utiliza tu bloque `dibujar casa` junto con `repetir hasta que` para crear un bloque `dibujar fila de casas` que dibuje una fila de casas hacia la derecha unidas de forma que cada una esté unida a la anterior. Tu programa deberá dibujar casas hasta que el personaje se acerque demasiado al borde derecho de la pantalla. Para lograrlo, necesitarás `repetir hasta que`.

   ```{image} ../../../../img/1-introduction/draw-row-of-houses-size.es.png
   :alt: "dibujar fila de casas, tamaño ()"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/row-of-houses-size-100.png
   :alt: "un dibujo de una fila de casas"
   :class: indent noshadow
   ```

   ```{image} ../../../../img/1-introduction/repeat-until-(x-position+size-greater-than-240).es.png
   :alt: "repetir hasta que (((x posición) + (tamaño)) > 240)"
   :class: indent
   ```

6. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)La posición *x* en el escenario de Snap! va desde -240 hasta 240. ¿Cómo consigue el código `repetir hasta` evitar que el personaje se acerque demasiado al borde de la pantalla? ![Guarda tu trabajo](../../../../img/icons/save-mini.png)
:::

:::::{take-it-further}
::::{div}
:class: list-upper-alpha

1. Utiliza tu bloque `dibujar cuadrado` para crear un bloque `dibujar flor con pétalos cuadrado` que dibuje una flor con pétalos cuadrado con cualquier número de pétalos y de tamaño que especifiques.

   ```{image} ../../../../img/1-introduction/draw-flower-with-6-petals-of-size-50.es.png
   :alt: "dibujar flor con (6) pétalos cuadrado de tamaño (50)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/flower-with-6-square-petals.png
   :alt: "un dibujo de una flor con 6 pétalos cuadrado"
   :class: indent
   ```

   :::{endnote}
   ![Habla con otra pareja](../../../../img/icons/talk-with-another-pair-mini.png)Después de trabajar en esto por un tiempo, dedica un momento a mirar qué han hecho los demás; piensa cómo podrías utilizar esas ideas en tus programas.
   :::

2. Ahora, dibuja un campo de flores y fija diferentes tamaños, números de pétalos y posición a cada flor.

   :::{sidenote}
   Necesitarás utilizar ![subir lápiz](../../../../img/blocks/pen-up-full-size.es.png).
   :::

   ```{image} ../../../../img/1-introduction/field-of-flowers.png
   :alt: "un dibujo de un campo de flores con un número aleatorio de pétalos cuadrados"
   :class: indent noshadow
   ```
::::
:::::
