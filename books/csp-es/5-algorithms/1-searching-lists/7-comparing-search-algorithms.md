# Eliminación de duplicados

:::{learn}
**En esta página**, aprenderás una técnica recursiva para eliminar duplicados de una lista.

```{image} ../../../../img/5-algorithms/distinct-reporter-reporting.es.png
:alt: "elementos distintos de (lista (manzanas) (zanahorias) (plátanos) (naranjas) (plátanos) (pan) (zanahorias)) reporta {manzanas, naranjas, plátanos, pan, zanahorias}"
:class: indent
```
:::

Imagina que tienes una lista de elementos y quieres saber si los elementos de la lista son *distintos*. Por ejemplo, puede que quieras asegurarte de que no tienes nada en tu lista de la compra dos veces.

Como primer paso, responderemos a la pregunta de sí/no: ¿hay duplicados en tu lista?

```{image} ../../../../img/5-algorithms/distinct-predicate-reporting.es.png
:alt: "¿Los elementos de (lista (manzanas) (zanahorias) (plátanos) (naranjas) (plátanos) (pan) (zanahorias)) son distintos? reporta falso"
:class: indent
```

:::::{for-you-to-do}
1. Experimenta con el <img src="../../../../img/blocks/all-but-first.es.png" alt="&#x27;lista ranura de entrada&#x27; sin el primer elemento" class="nopadtb"> bloque utilizando unas cuantas listas de entradas diferentes. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) ¿Qué reporta este bloque?

2. Termina de construir el predicado `¿son los artículos distintos?`, que se inicia a continuación. Ya que estás escribiendo un predicado, tu procedimiento siempre debe reportar `verdadero` o `falso`.

   ::::{sidenote}
   :::{dropdown} Intenta hacerlo sin esta pista.
   Si el programa llega al tercer bloque `reporte` en el fondo, ¿qué te dice eso sobre los elementos de la lista?
   :::
   ::::

   ```{image} ../../../../img/5-algorithms/distinct-predicate-starter.es.png
   :alt: "¿Los elementos de (datos) son distintos? { si ((datos) vacía?) { reportar () } si ((¿(datos) sin el primer elemento) contiene ()) { reportar () } reportar (¿Los elementos de () son distintos?) }"
   :class: indent
   ```

   :::{endnote}
   Observa que este procedimiento se llama a sí mismo al final. (Es *recursivo.*) Esto no funcionará si la entrada de esa llamada es la misma que la entrada original. Así que no lo puedes decir ![reportar (¿Los elementos de (datos) son distintos?)](../../../../img/5-algorithms/report-are-items-of-data-distinct.es.png). En su lugar, tienes que utilizar un valor de entrada más pequeño.
   :::

3. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Si duplicas la longitud de la lista, ¿este algoritmo tomaría la misma cantidad de tiempo? ¿El doble de tiempo? ¿Más del doble de tiempo?
:::::

Para tu lista de compras, no solo te gustaría saber si hay o no duplicados. Sería bueno tener una nueva lista con los duplicados eliminados.

:::::{for-you-to-do}
4. Experimenta con el <img src="../../../../img/blocks/in-front-of-full-size.es.png" alt="() in front of &#x27;list input slot&#x27;" class="nopadtb"> bloque utilizando unas pocas entradas diferentes. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) ¿Qué reporta el bloque?

5. Construye un reportero `elementos distintos de` utilizando una estructura similar a la del predicado `¿son distintos los elementos?`.

   ::::{endnote}
   ```{image} ../../../../img/5-algorithms/distinct-reporter-starter.es.png
   :alt: "elementos distintos de (datos) { si ((datos) vacía?) { reportar () } si ((¿(datos) sin el primer elemento) contiene ()) { reportar () } reportar () }"
   :class: imageRight
   ```

   El algoritmo para este bloque tomará las mismas decisiones que en `¿son los elementos distintos?`. Pero eso era un predicado. Este tiene que reportar una lista. Así que mira los tres bloques `reportar` en tu código para el predicado `¿son los elementos distintos?`, y decide que deben reportar estos para el reportero `elementos distintos de`.

   :::{dropdown} ¿Necesitas otra pista?
   - Si la lista está vacía, ¿qué reportará `elementos distintos de`?

   - Si el primer elemento de la lista aparece en el resto de la lista, no importa qué copia dejes fuera. ¿Existe una forma fácil de obtener una versión de la lista sin una de esas copias?

     - ¿Y si hay otros duplicados en esa lista?

   - Si la computadora llega al tercer bloque `reportero`, ¿qué te dice eso sobre el primer elemento de la lista? ¿Quieres que el primer elemento sea parte de la lista que reportas?
   :::
   ::::

6. Pruébalo. Asegúrate de escoger buenos casos de prueba: más de un par de duplicados, más de dos elementos del mismo valor, duplicados uno al lado del otro en la lista, etc.

7. :::{div}
   :class: saveAs

   <span class="text">"U5L1-EliminarDuplicados"</span>![Guarda tu trabajo como U5L1-EliminarDuplicados](../../../../img/icons/save-this-as.es.png)
   :::
:::::
