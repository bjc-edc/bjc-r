# Copo de nieve de Koch

:::{learn}
**En esta página**, utilizarás la recursividad para dibujar el **copo de nieve de Koch**.

```{image} ../../../../img/7-recursion/kochflake.gif
:alt: "animación de los niveles 1 al 6 del copo de nieve de Koch"
:class: indent noshadow
```
:::

:::{todo}
PG: Koch and Lévi are related and give practice with each other. I love them both, and they do "teach" something new, but I feel (again) like we're doing more of a survey of fractals than learning about recursion. I'd have to work through more carefully, but I feel like we're rushing to "cover" the field.
:::

:::{todo}
Spanish Translation: remove side note on pronunciations?
:::

:::{sidenote}
La *ch* de Koch se pronuncia como una *j*, al igual que la *ch* de Bach o la *j* de reloj.
:::

El copo de nieve de Koch consta de tres copias de la **curva de Koch**, dispuestas a lo largo de los lados de un triángulo:

```{image} ../../../../img/7-recursion/kochflake-triangle.jpg
:alt: "copo de nieve de Koch con triángulo inscrito"
:class: indent noshadow
```

A diferencia de `árbol` y `triángulo fractal`, este no devuelve el objeto al mismo lugar después de cada llamada recursiva. Reemplaza una línea recta con una línea doblada.

```{image} ../../../../img/7-recursion/kochflake-line.jpg
:alt: "un lado de; un lado del copo de nieve de Koch"
:class: indent noshadow
```

El caso base es solo la línea:

```{image} ../../../../img/7-recursion/snowflake-level1.jpg
:alt: "nivel de copo de nieve de Koch 1: solo un segmento de línea recta"
:class: indent noshadow
```

En el siguiente nivel, la línea recta se reemplaza por cuatro líneas, cada una de un tercio de la longitud de la principal, arreglado de esta manera. (El color rojo muestra una versión más pequeña del nivel anterior).

```{image} ../../../../img/7-recursion/snowflake-level2.jpg
:alt: "nivel de copo de nieve de Koch 2: segmento roto con un triángulo equilátero en el tercio del medio."
:class: indent noshadow
```

:::{sidenote}
:size: big

El color rojo se agregó aquí para que el nivel anterior sea más visible. Tu versión puede ser toda en un color por ahora. (Puedes experimentar con colores cuando hayas acabado).
:::

```{image} ../../../../img/7-recursion/snowflake-level3.jpg
:alt: "nivel de copo de nieve de Koch 3: cada segmento roto con un triángulo equilátero en el tercio del medio."
:class: indent noshadow
```

```{image} ../../../../img/7-recursion/snowflake-level4.jpg
:alt: "nivel de copo de nieve de Koch 4: cada segmento roto con un triángulo equilátero en el tercio del medio."
:class: indent noshadow
```

```{image} ../../../../img/7-recursion/snowflake-level5.jpg
:alt: "nivel de copo de nieve de Koch 5: : cada segmento roto con un triángulo equilátero en el tercio del medio."
:class: indent noshadow
```

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U7L2-CopoDeNieveDeKoch"</span>![Comienza un proyecto nuevo llamado U7L2-CopoDeNieveDeKoch](../../../../img/icons/new-project-called.es.png)
   :::

2. Termina este procedimiento recursivo para dibujar un lado del copo de nieve de Koch completando los espacios en blanco y agregando bloques adicionales según sea necesario.

   ```{image} ../../../../img/7-recursion/snowflake-code-with-more-blanks.es.png
   :alt: "curva de Koch, nivel: (nivel#) tamaño: (tamaño#){si( ){mover (tamaño) pasos} sino{curva de Koch, nivel: () tamaño:(); girar(60) grados;}}"
   :class: indent
   ```

3. Cuando consigas que un lado del copo de nieve funcione, combina tres de ellos para hacer el copo de nieve completo.

4. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) ¿Por qué el {var}`tamaño` en cada llamada recursiva tiene que ser un tercio del tamaño del nivel anterior? Si hay cuatro copias, ¿por qué no un cuarto del tamaño?
::::

:::{if-time}
1. Estas imágenes están estrechamente relacionadas con la curva de Koch. Observa si puedes generar imágenes como estas cambiando los ángulos de giro.

   ```{image} ../../../../img/7-recursion/koch-ish.png
   :alt: "dibujo de curva de Koch 1"
   :class: indent
   ```

   ```{image} ../../../../img/7-recursion/koch-ish2.png
   :alt: "dibujo de curva de Koch 2"
   :class: indent
   ```
:::
