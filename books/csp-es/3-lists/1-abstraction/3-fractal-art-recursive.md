# Usar la abstracción para anidar triángulos

:::{learn}
**En esta página**, usarás la abstracción para anidar tu guion de triángulo dentro de sí mismo a medida que aprendes sobre la *recursión*.
:::

¿Te resulta incómodo todo ese copiar y pegar guiones de triángulos? Conoces una mejor manera: *abstracción*. En la Unidad 1, usaste el bloque `molinete` para implementar los programas similares de `asterisco` y `polígono` en lugar de copiar el código. Aquí, también puedes usar un bloque para administrar la abstracción. Pero en este caso, necesitamos el código similar (un triángulo más pequeño) *anidado dentro*, por lo que en realidad usaremos el mismo bloque dentro de sí mismo, un proceso llamado *recursión*.

::::::{for-you-to-do}
1. Si aún no está abierto, abre tu proyecto U3L1-ArteFractal.

2. Crea un bloque llamado `triángulo anidado` que tome una entrada, {var}`tamaño`, y, por ahora, solo dibuje un triángulo, pero solo si {var}`tamaño` > 9. (Omite el código sobre el cambio de colores.)

   ```{image} ../../../../img/2-complexity/nested-tri-no-color-proto.es.png
   :alt: "triángulo anidado, tamaño: (tamaño)"
   :class: indent
   ```

   :::::{endnote}
   :::{dropdown} ¿No debería ser azul?
   Cuando estés construyendo un bloque, puedes usar cualquier color que desees. Este bloque es de color violeta para que se destaque cuando lo uses en un guion más adelante.
   :::

   ::::{dropdown} Haz clic para obtener sugerencias sobre cómo construir un bloque `triángulo anidado`.
   :::{div}
   :class: list-lower-alpha

   1. Usa tu primer guion de triángulo de la página anterior como modelo. Pero agrega una condición: dibuja el triángulo solo si es lo suficientemente grande:

      ```{image} ../../../../img/2-complexity/triangle.png
      :alt: "si(tamaño>9){repetir(3){mover 100 pasos; girar 120 grados}}"
      :class: indent
      ```

   2. Haz clic en el botón "Aplicar" en el Editor de bloques para que el bloque aparezca en la paleta de la izquierda.
   :::
   ::::
   :::::

3. Prueba tu bloque con al menos las entradas 9, 18, 20 y 100 para asegurarte que funciona como esperas.
::::::

Hasta ahora, este es solo un procedimiento de triángulo, pero a continuación lo harás recursivo.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Recursión**

Llamar a un procedimiento desde dentro de sí mismo se llama **recursión** (*recursion*) .
:::

En la página anterior, arrastraste una copia de la secuencia de comandos triangular entre los bloques `mover` y `girar`. Puedes hacer algo similar con tu bloque `triángulo anidado`.

::::{for-you-to-do}
4. Desde la paleta, arrastra `triángulo anidado` en la definición de `triángulo anidado` entre los bloques `mover` y `girar`. Asigna a su entrada de {var}`tamaño` la mitad del valor actual de {var}`tamaño`.

   ```{image} ../../../../img/2-complexity/nested-tri-recur-no-color.es.png
   :alt: "triángulo anidado, tamaño: (tamaño/2)"
   :class: indent
   ```

5. Vuelve a probar tu bloque con al menos las entradas 9, 18, 20 y 100 para asegurarte que funciona como esperas.

   :::{endnote}
   Estás usando `triángulo anidado` en su propia definición; esto lo convierte en un procedimiento recursivo. La recursividad es una de las técnicas más poderosas en informática y aprenderás más sobre ella en proyectos posteriores.
   :::

   ![Guarda tu trabajo](../../../../img/icons/save-now.es.png)
::::

:::{if-time}
6. Utiliza `triángulo anidado` como modelo para definir un bloque recursivo `cuadrado anidado`.

7. Para dibujar el triángulo padre (principal), el objeto debe girar 120° entre los lados. Para el fractal que acabas de crear, ese giro ocurre *después* de dibujar al hijo (secundario), pero podrías girar *antes* de la llamada recursiva, o dividir el giro, con una parte antes y una parte después de la llamada recursiva. Prueba algunas modificaciones como estas:

   ```{image} ../../../../img/2-complexity/triangle-fractal-variation01.es.png
   :alt: "repetir(3){mover(tamaño) pasos; girar (120) grados; triángulo anidado nivel:(nivel-1) tamaño:(tamaño*0.5)}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/triangle-fractal-variation02.es.png
   :alt: "repetir(3){mover(tamaño) pasos; girar (60) grados; triángulo anidado nivel:(nivel-1) tamaño:(tamaño*0.5); girar (60) grados}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/triangle-fractal-variation03.es.png
   :alt: "repetir(3){mover(tamaño) pasos; girar (30) grados; triángulo anidado nivel, tamaño:(tamaño/2; girar (150) grados}"
   :class: indent
   ```
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Experimenta con el factor de escala para el {var}`tamaño` de las llamadas recursivas. Un par de valores interesantes son $\frac{1}{3}$ y $\frac{1}{\sqrt{3}}$.

2. Usa `para` para hacer una animación que pase por diferentes colocaciones de ángulo de giro (es decir, 0° y 120°, luego 1° y 119°, luego 2° y 118°, etc. .).\
   <img src="../../../../img/2-complexity/U2ImageVideoAddendum_img/RecursiveTriangleAnimation.gif" alt="Animación de triángulo recursivo" height="300"> <img src="../../../../img/2-complexity/U2ImageVideoAddendum_img/RecursiveSquareAnimation.gif" alt="Animación de triángulo recursivo" height="300">
:::
::::

:::::{for-you-to-do}
8. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-3.B.5"

   Imagina que usas el procedimiento `calcular_área(largo, ancho)` para calcular el área de rectángulos. ¿Qué acción demuestra la ventaja de usar parámetros en este procedimiento?

   :::{choice} Puede utilizar el mismo procedimiento con diferentes valores de largo y ancho para calcular el área de varios rectángulos.
   :correct:

   ¡Correcto! Los parámetros permiten reutilizar la función con diferentes entradas.
   :::

   :::{choice} Los parámetros {var}`largo` y {var}`ancho` ahora se pueden usar como nombres de variables en todas partes de su programa.
   Los parámetros son locales al procedimiento. Solo se definen dentro del procedimiento.
   :::

   :::{choice} Puede permitir que el usuario cambie el nombre de las variables {var}`largo` y {var}`ancho`.
   Los nombres de las variables no cambian el funcionamiento del programa.
   :::

   :::{choice} Puede utilizar los mismos valores de largo y ancho para cada rectángulo en el programa.
   Esto contradice el propósito de usar parámetros: no es necesario convertir estos valores en parámetros si los argumentos son siempre los mismos.
   :::
   ::::
:::::
