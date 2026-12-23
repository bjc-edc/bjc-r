# Contar árboles

:::{learn}
**En este laboratorio**, desarrollarás reporteros recursivos.

**En esta página**, explorarás un procedimiento para contar los segmentos del árbol fractal, y reconstruirlo de manera recursiva.
:::

En la Unidad 7, construiste [Árbol recursivo](../../7-recursion/1-trees/1-recursive-tree.md). Cada árbol está hecho de segmentos de línea.

::::{for-you-to-do}
```{image} ../../../../img/7-recursion/tree-level9.jpg
:alt: "imagen de árbol fractal"
:class: imageRight noshadow
```

1. Abre tu proyecto "U7L1-Árbol". ¿Cuántos segmentos de línea hay en un árbol de cada nivel? Completa esta tabla. (Puedes contar a simple vista o usar Snap! para contar).

   :::{div}
   :class: bjc-table center bordered

   | {var}`nivel` | {var}`conteo de segmentos` |
   | --- | --- |
   | 1 | 1 |
   | 2 | 3 |
   | 3 | &nbsp; |
   | 4 | &nbsp; |
   | 5 | &nbsp; |
   | 6 | &nbsp; |
   :::

2. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)¿Cómo se compara la cantidad de segmentos en un nivel con la cantidad de segmentos en el nivel anterior?

3. Construya un bloque que tenga un número de árbol como entrada y la cantidad de segmentos en ese nivel como salida

   ```{image} ../../../../img/8-recursive-reporters/treecounter.es.png
   :alt: "segmentos de árbol (7) reporta 127"
   :class: indent
   ```
::::

::::{dialogue}
:::{div}
:class: stagedir

Morgan y Betty discuten el código que crearon.
:::

<strong>Morgan:</strong> Noté un patrón en la tabla. Cada número de segmentos es uno menos que una potencia de 2.

<strong>Betty:</strong> ¿Cómo se ve tu código?

<strong>Morgan:</strong> usé un bucle `para` para construir la potencia de 2, luego resté 1 al final

:::{div}
:class: stagedir

![segmentos de árbol(n){variables de programa(respuesta); fijar(respuesta) a (1); para (i=1 a n){fijar(respuesta) a (respuesta*2)} reportar(respuesta-1)}](../../../../img/8-recursive-reporters/alphiecode.es.png)
:::

<strong>Morgan:</strong> Al final, el bloque `reportar` envía el valor final. Puse la ultima operación matematica allí.

<strong>Betty:</strong> ¡Mira! ¡El mío se ve muy diferente! Hice que el código se pareciera al código de `árbol`.

<strong>Morgan:</strong> Interesante... pero no lo entiendo.

<strong>Betty:</strong> Vuelve a mirar el código de `árbol`. Usamos *recursividad*. Construimos un segmento, giramos, llamamos `árbol` para construir un árbol más pequeño, giramos nuevamente y luego llamamos `árbol` nuevamente para construir otro árbol más pequeño.

<strong>Morgan:</strong> ¡Increíble! Podemos pensar en cómo funciona ese algoritmo para escribir el `segmentos de árbol` reportero recursivamente. Pero podemos ignorar todas las partes móviles y giratorias, ¿Correcto? Déjame intentarlo.

<strong>Betty:</strong> ¡Correcto! Y no olvides: *¡Los casos base son importantes!*
::::

Creaste y trabajaste con bloques recursivos de *comando*. La recursividad también se puede utilizar en *reporteros*.

::::{for-you-to-do}
4. Si aún no lo has hecho, crea un **reportero recursivo** que reporte el número de segmentos en un árbol de nivel {var}`n`.

   :::{endnote}
   Recuerda que debes hacer clic en "Apply" antes de poder usar su bloque de forma recursiva en el Editor de bloques.
   :::
::::

Aquí está el código de Jasmine para la función `segmentos de arbol`:

```{image} ../../../../img/8-recursive-reporters/bettycode.es.png
:alt: "segmentos de árbol(n){si(n=1){reportar(1)}sino{reportar(1+2*segmentos de árbol(n-1))}}"
:class: indent
```

:::{take-note}
El bloque `reportar` solo se conecta a los bloques *superiores*. Esto se debe a que `reportar` devuelve el resultado de su espacio de entrada, inmediatamente, como la salida del bloque reportero `segmentos de arbol`. No se ejecuta más código en un reportero después de un bloque `reportar`.
:::

::::{for-you-to-do}
5. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) ¿Cuál es la condición del caso base? ¿Qué hace el programa en ese caso? ¿Por qué es necesario el caso base?

6. El comando `árbol` tenía dos llamadas recursivas, pero este código solo tiene una. ¿Por qué?

7. :::{sidenote}
   :size: big

   Vuelve a leer el código del fractal de triángulo y utilízalo como ayuda para construir este reportero recursivo.
   :::

   [En la Unidad 7](../../7-recursion/2-projects/1-triangle-fractal.md), construiste un bloque `triángulo fractal`. Crea un bloque que reporte el *número total de triángulos* formados en un fractal de triángulos de nivel {var}`n`:

   ```{image} ../../../../img/8-recursive-reporters/trianglecounter.es.png
   :alt: "triángulo en nivel (5) fractal reporta 121"
   :class: indent
   ```

8. :::{div}
   :class: saveAs

   <span class="text">"U8L1-Recursive-Reporters"</span>![Guarda tu trabajo como U8L1-Reporteros-recursivos](../../../../img/icons/save-this-as.es.png)
   :::
::::
