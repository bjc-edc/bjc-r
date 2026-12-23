# Autoevaluación: Variaciones de `árbol`

:::{learn}
**En esta página**, determinarás qué cambios a `árbol` podrían producir cambios a la imagen resultante.
:::

Todas las imágenes de las preguntas de Autoevaluación más adelante están bastas en variaciones del procedimiento de `árbol` recursivo.

```{image} ../../../../img/7-recursion/quiztree.es.png
:alt: "nivel de árbol:(nivel#) tamaño:(tamaño#){si(nivel=1){mover(tamaño) pasos; mover(-1*tamaño) pasos}sino{mover(tamaño) pasos; girar (15) grados; nivel de árbol:(nivel-1) tamaño:(tamaño*0.75); girar(15) grados; girar(15) grados; nivel de árbol:(nivel-1) tamaño:(tamaño*0.75); girar (15); mover(-1*tamaño) pasos}}"
:class: indent
```

```{image} ../../../../img/7-recursion/tree-level5.jpg
:alt: "nivel de árbol: (5) tamaño: (100)-Árbol orientado hacia arriba con tronco y cuatro niveles de ramas"
:class: indent noshadow
```

:::::{for-you-to-do}
1. {anchor}`self-check-1`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-slanted.jpg
   :alt: "Árbol con tronco y cuatro niveles de ramas inclinadas hacia la izquierda"
   :class: imageRight noshadow
   ```

   ¿Qué ha cambiado en el código?

   :::{choice} **La cantidad de giro entre ramas.**
   :correct:

   ¡Magnífico!
   :::

   :::{choice} **El factor de escala (cuánto disminuye la longitud cada vez).**
   Observa cómo las ramas ahora están inclinadas de manera diferente a las de la imagen original.
   :::

   :::{choice} **Se añadieron llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
   Todavía hay el mismo número de ramas en cada etapa.
   :::
   ::::

2. {anchor}`self-check-2`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-extra-branches.jpg
   :alt: "Árbol con cuatro ramas en lugar de dos que se dividan en cada nivel"
   :class: imageRight noshadow
   ```

   ¿Qué ha cambiado en el código?

   :::{choice} **La cantidad de giro entre ramas.**
   Cambiamos los ángulos aquí, pero esos no son los únicos cambios que hicimos. ¿De dónde vienen esas ramas adicionales?
   :::

   :::{choice} **El factor de escala (cuánto disminuye la longitud cada vez).**
   Las longitudes de las ramas se ven bastante similares a las originales.
   :::

   :::{choice} **Agregamos llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
   :correct:

   ¡Correcto! Ahora hay cinco llamadas recursivas (ramas).
   :::
   ::::

3. {anchor}`self-check-3`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-longer-and-longer-branches.jpg
   :alt: "Árbol con ramas cada vez más alargadas"
   :class: imageRight noshadow
   ```

   ¿Qué ha cambiado en el código?

   :::{choice} **La cantidad de giro entre ramas.**
   Las longitudes de las ramas se ven bastante similares a las originales.
   :::

   :::{choice} **Cambiamos el factor de escala (cuánto disminuye la longitud cada vez).**
   :correct:

   ¡Correcto! En cada etapa, las ramas se alargan.
   :::

   :::{choice} **Se añadieron llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
   Hay el mismo número de ramas y los ángulos no han cambiado.
   :::
   ::::

4. {anchor}`self-check-4`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-same-size-branches.jpg
   :alt: "Árbol con ramas del mismo tamaño"
   :class: imageRight noshadow
   ```

   ¿Qué ha cambiado en el código?

   :::{choice} **La cantidad de giro entre sucursales.**
   Los ángulos se ven bastante similares a los originales.
   :::

   :::{choice} **El factor de escala (cuánto disminuye la longitud cada vez).**
   :correct:

   ¡Correcto! En cada etapa, las ramas se mantienen del mismo largo, en lugar de encogerse.
   :::

   :::{choice} **Se añadieron llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
   Hay el mismo número de ramas y los ángulos no han cambiado.
   :::
   ::::

5. {anchor}`self-check-5`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-variation-right-angle-branches.jpg
   :alt: "Árbol con ramas con el ángulo correcto"
   :class: imageRight noshadow
   ```

   ¿Qué ha cambiado en el código?

   :::{choice} **La cantidad de giro entre cada sucursal.**
   :correct:

   ¡Correcto! Los ángulos de giro son de 90 grados en este caso.
   :::

   :::{choice} **El factor de escala (cuánto disminuye la longitud cada vez).**
   Es un poco difícil saberlo, pero el factor de escala es el mismo que el original.
   :::

   :::{choice} **Se añadieron llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
   Hay el mismo número de ramas en este árbol.
   :::
   ::::
:::::
