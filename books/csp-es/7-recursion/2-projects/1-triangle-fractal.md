# Triángulo fractal

:::{learn}
**En este laboratorio**, crearás varios procedimientos recursivos de dibujo de fractales.
:::

:::{sidenote}
Esta figura se llama "triángulo de [Sierpinski (sjer p 'ins ki)](https://duckduckgo.com/?q=Sierpinski+gasket&iax=1&ia=images)".
:::

```{image} ../../../../img/7-recursion/triangle-fractal.gif
:alt: "animación de los niveles del 1 al 8 del triángulo fractal"
:class: indent noshadow
```

::::{for-you-to-do}
1. Abre tu proyecto "U3L1-ArteFractal"; y guárdalo como "U7L2-TriánguloFractal".

2. Ejecuta <img src="../../../../img/7-recursion/triangle-size-175.es.png" alt="triángulo anidado, tamaño: (175)" class="noshadow">. Luego, mira dentro del bloque y recuerda con tu compañero cómo funcionaba.

3. **Predice** cómo cambiará la forma si cambias el 9 a <img src="../../../../img/7-recursion/size-gt-9.es.png" alt="(tamaño)&gt;(9)" class="noshadow"> un 2 y ejecutas la instrucción de nuevo. Luego prueba y observa si hace lo que esperas.

   :::{endnote}
   El bloque `unificar` (en la paleta de Control amarilla) hace que los programas que contiene se ejecuten más rápido al no permitir que se ejecuten otros programas ni actualizar la pantalla hasta que finalice.

   ```{image} ../../../../img/7-recursion/warped-175.es.png
   :alt: "unificar{triángulo anidado, tamaño:(100)}"
   :class: indent
   ```
   :::

4. Luego asigna el valor de 2 de nuevo a 9.
::::

La expresión<img src="../../../../img/7-recursion/size-gt-9.es.png" alt="(tamaño)&gt;(9)" class="noshadow"> asigna el *caso base* de la recursividad del bloque `triángulo anidado`. Sin embargo, utilizando la entrada {var}`tamaño` para controlar la profundidad de la recursividad no es muy satisfactorio. Por ejemplo, cuando intentaste <img src="../../../../img/7-recursion/triangle-size-175.es.png" alt="triángulo anidado, tamaño: (175)" class="noshadow"> podías haber pensado: "Qué imagen tan interesante, pero es demasiado grande para caber en el escenario. Voy a intentar cambiar el tamaño a 100 mejor". Si realmente lo intentaste, ¿estuviste satisfecho con el resultado?

:::{for-you-to-do}
5. Si no lo intentaste antes, inténtalo ahora.
:::

Ya conoces una manera mejor de controlar la recursividad: toma otra entrada, {var}`nivel`, para controlar la profundidad de la recursividad de manera separada al tamaño general de la imagen. Eso es lo que hiciste en el fractal del árbol.

:::{for-you-to-do}
6. Crea un bloque <img src="../../../../img/7-recursion/tri-fract-block.es.png" alt="triángulo fractal, nivel: ( ) tamaño: ()" class="noshadow">. Puedes usar el código existente de tu `triángulo anidado` para comenzar.

7. Prueba varios dibujos de `triángulo fractal`, todos con {var}`tamaño` 100, pero con los valores de {var}`nivel` desde 1 hasta 10. Asegúrate que hacen lo que esperabas.

8. Generaliza tu procedimiento añadiendo una entrada:

   ```{image} ../../../../img/7-recursion/poly-fract.es.png
   :alt: "polígono fractal, nivel: ( ) número de lados: ( ) tamaño: ()"
   :class: indent
   ```

   .
:::
