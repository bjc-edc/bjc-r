# Pared de ladrillo

:::{learn}
```{image} ../../../../img/2-complexity/humpty-dumpty-tenniel.png
:alt: "Humpty Dumpty en una pared de ladrillo"
:class: imageRight
```

**En este proyecto**, utilizarás la abstracción para dibujar una pared de ladrillo.

```{image} ../../../../img/abstraction/new-brickwall/wall.png
:alt: "Imagen de ejemplo de una pared de ladrillo"
:class: indent
```
:::

## Dibujar un ladrillo

Una imagen de un ladrillo es solo un rectángulo de un color rojo ladrillo. Sin embargo, no hay un bloque `dibujar rectángulo` en Snap!. Una forma de dibujar uno es pensar en un rectángulo como una línea muy gruesa. Aquí está la idea:

:::{sidenote}
:size: big

Cualquier buen lenguaje de programación puede tener muchas herramientas para dibujar y mover, pero no tendría sentido tener herramientas especiales para dibujar ladrillos porque la mayoría de los programas no involucran ladrillos. Ese es el tipo de herramienta que haces tú mismo cuando la necesitas.
:::

```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/simpleBrickCode.es.png
:alt: "dibujar ladrillo, longitud:(longitud) ancho:(ancho){fijar tamaño de lápiz a (ancho); mover(longitud) pasos}"
:class: indent
```

::::::{for-you-to-do}
1. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) El siguiente código tiene más detalles que la imagen de arriba. Revísalo y determina lo que hará.

   ```{image} ../../../../img/3-lists/drawBrickCode.es.png
   :alt: "dibujar ladrillo, longitud:(longitud#) ancho:(ancho#){fijar color del lápiz a (rojo); fijar el parámetro punta de lápiz plana (verdadero); fijar tamaño de lápiz a (ancho); bajar lápiz; mover(longitud) pasos; subir lápiz}"
   :class: indent
   ```

   [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/3-lists/U3L1-brickwall.es.xml) Ejecuta el código. ¿Hace lo que esperabas?

   :::::{endnote}
   Normalmente, Snap! dibuja extremos redondeados en líneas gruesas: <img src="../../../../img/2-complexity/U2ImageVideoAddendum_img/round-ends.png" alt="punta de lápiz redondeada" class="nopadtb">. Esa es a menudo la mejor opción, y puedes ver por qué a continuación. Pero para ladrillos, queremos extremos de *punta de lápiz plana* :<img src="../../../../img/2-complexity/U2ImageVideoAddendum_img/flat-ends.png" alt="punta de lápiz plana" class="nopadtb">, Y así lo usaremos ![establecer el parámetro (punta de lápiz plana) a 'ranura de entrada de predicado'](../../../../img/blocks/set-flat-line-ends.es.png) para activar las puntas de las líneas planas.

   ::::{div}
   :class: center

   :::{div}
   :class: pseudop center

   ![Puntas de línea cuadradas versus puntas de línea redondeadas](../../../../img/2-complexity/flat-line-ends-why.jpg)

   puntas de línea **planas** versus **redondeadas**
   :::

   ![establecer el parámetro \[captura de video\] a 'ranura de entrada de predicado” con el menú abierto: modo turbo, punta de lápiz plana, captura de video, espejo sobre el video](../../../../img/blocks/set-video-with-menu.png)
   ::::
   :::::
::::::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Abstracción**

{ap-standard}`AAP-3.B.1, AAP-3.B.5`

Como aprendiste en la [Unidad 1, Laboratorio 2, Página 2: Hacer que los programas hablen](../../1-introduction/2-gossip-and-greet/2-gossip.md), **abstracción procesal** (*procedural abstraction*) es el proceso de desarrollar un programa dividiendo un gran problema en subproblemas más pequeños.

Crear un bloque `dibujar ladrillo` te permite pensar en términos de un procedimiento con un nombre relacionado con el problema que estás resolviendo. Esto hace que tu código sea más fácil de leer; una vez que hayas codificado y depurado el bloque, no necesitas pensar en cómo funciona cada vez que lo usas. Esa es la belleza de la abstracción procedimental.
:::

## Uso de la modularidad

Necesitarías que el bloque de "nivel superior" fuera algo como esto:

```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-brick-wall-7.es.png
:alt: "dibujar pared de ladrillo, filas: (7)"
:class: indent
```

Conseguirlo requiere *modularidad*.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Modularidad**

{ap-standard}`AAP-3.B.2, AAP-3.B.3`

**Modularidad** (*modularity*) es el proceso de romper un problema en pedazos más pequeños. La modularidad es una forma de abstracción procedimental.
:::

Hay dos tipos de filas, por lo que crearás bloques que se especialicen en cada uno:

- **Fila A**: <img src="../../../../img/abstraction/new-brickwall/row-a.png" alt="Fila A" class="noshadow">
- **Fila B**: <img src="../../../../img/abstraction/new-brickwall/row-b.png" alt="Fila B" class="noshadow">

:::::{for-you-to-do}
2. {ap-standard}`AAP-3.C.`

   Usar el bloque `dibujar ladrillo` para hacer los bloques ![dibujar fila A](../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-row-A.es.png) y ![dibujar fila B](../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-row-B.es.png).

   ::::{endnote}
   ![Leer más](../../../../img/icons/read-more-mini.png) ¿Demasiada abstracción?

   :::{dropdown} ¿Demasiada abstracción?
   Es posible exagerar la abstracción y construir tantos bloques que tu programa esté tan desordenado como lo estaría sin los bloques personalizados. Pero *puede* ser útil crear un bloque personalizado incluso cuando su definición es solo un bloque integrado. Por ejemplo, para dibujar el mortero entre bloques (los espacios en blanco), puedes usar `mover (4) pasos`, pero podría tener sentido definir un bloque `dibujar mortero` que use `mover` dentro de él.

   ¿Por qué? Es posible que luego decidas que cuatro pasos son el grosor incorrecto para el mortero y que preferirías tener cinco. O quizás prefieras que el mortero sea del color del mortero, ligeramente gris. Con muchas instrucciones de `mover (4) pasos` esparcidas por su programa, tendrías que encontrar y cambiar cada una. Para empeorar las cosas, tu proyecto completo podría tener bloques `mover` que *no* se refieran al mortero. Pero con un bloque `dibujar mortero`, puedes cambiar solo su definición, y se cambiará todo el mortero en tu imagen.
   :::
   ::::

3. Los dos tipos de filas deben tener exactamente la misma longitud. Tu primer intento de dibujar la Fila B probablemente sea demasiado largo. **Si es así, depúralo.**

   ::::{endnote}
   Depura pensando en lo que estás intentando lograr, no en tu código. Depura pensando en lo que estás intentando lograr, no en tu código. Por ejemplo...

   :::{dropdown} Depura pensando en lo que estás intentando lograr, no en tu código. Por ejemplo...
   - ¿La fila B debería tener ladrillos de diferentes tamaños, espacios de diferentes tamaños o solo ladrillos de diferentes tamaños al final?
   - Si no estás seguro, prueba todas las posibilidades y observa cuál se ve bien en la pared terminada.
   - O piensa "¿Qué sería *tendría más sentido* en una pared de ladrillo *real* ?"
   :::
   ::::

4. Escribe y prueba el bloque<img src="../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-brick-wall-7.es.png" alt="dibujar pared de ladrillo, filas: (7)" class="nopadtb">.

   :::{endnote}
   Es posible que desees utilizar el `¿extraño?` predicado de tu proyectoU2L4-BibliotecaMatemática. Aprendiste sobre exportar e importar bloques en [Unidad 2 Laboratorio 3, Página 1: ¿Qué es un predicado?](../../2-complexity/3-predicates/1-what-is-predicate.md)
   :::

   ```{image} ../../../../img/icons/save-now.es.png
   :alt: "Guarda tu trabajo"
   :class: imageRight
   ```

5. {ap-standard}`AAP-3.B`

   ![Habla con otra pareja](../../../../img/icons/talk-with-another-pair.es.png) ¿Cómo crees que la abstracción procesal maneja la complejidad de un programa?
:::::

::::{if-time}
6. Añade más entradas a `dibujar pared de ladrillo` (y según sea necesario para `dibujar la fila A` y `dibujar la fila B`) para:

   :::{div}
   :class: list-lower-roman

   1. Número de{var}`ladrillos por fila`
   2. {var}`largo` y {var}`ancho` de un ladrillo
   3. Grosor{var}`de la brecha`
   :::

   ```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/draw-brick-wall-TIF.es.png
   :alt: "dibujar pared de ladrillo, filas: (21) ladrillos por fila: (11) longitud de ladrillo: (30) ancho: (10) grosor de la brecha: (5)"
   :class: indent
   ```

   :::{endnote}
   Agrega estas entradas adicionales de una en una, ¡no todas a la vez! Cuando modificas la longitud de un ladrillo, eso también debería cambiar la longitud de un ladrillo final para la fila B. Cuando modificas el grosor del espacio, eso también debería cambiar la distancia entre las filas.
   :::
::::

:::::{for-you-to-do}
7. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-3.B.1"

   Imagina que estás desarrollando un programa que calcula el coste total de un carrito de la compra tras aplicar un descuento e impuestos. Tu equipo ha creado la función que se muestra a continuación, la cual realiza un paso de esta tarea. ¿Cuál de las siguientes opciones demuestra la abstracción procedimental en este escenario?\
   `PROCEDURE calcular_impuestos(carro, tasa_impositiva)`

   :::{choice} Utilizar la función `calcular_impuestos` sin conocer las operaciones matemáticas específicas dentro de ella.
   :correct:

   ¡Correcto! La abstracción procedimental permite usar una función sin necesidad de comprender su implementación. Solo necesitas saber qué hace, no cómo lo hace.
   :::

   :::{choice} Leer el código de función para determinar cómo funciona para que puedas escribir tu propia versión.
   Usar la versión ya escrita por tu equipo demostraría la abstracción procedimental. Esto significa que puedes usar la función sin saber exactamente cómo funciona internamente.
   :::

   :::{choice} Declarar las variables `carro` y `tasa_impositiva` fuera de la función y utilizar esas variables al invocar la función.
   Una variable es una forma de abstracción que contiene valores, pero la abstracción procedimental se refiere al beneficio del procedimiento en sí.
   :::

   :::{choice} Este no es un buen ejemplo de abstracción procedimental. Su equipo no debería escribir un procedimiento para realizar solo un paso de la tarea.
   Dividir programas más grandes en partes más pequeñas es parte de la abstracción procedimental.
   :::
   ::::

8. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-1.A.2"

   Estás revisando los siguientes dos fragmentos de código escritos por un compañero de clase:

   :::{div}
   :class: indent

   Código 1:

   ```text
   x ← 5
   y ← 3
   z ← x * y
   DISPLAY(z)
   ```

   Código 2:

   ```text
   largo ← 5
   ancho ← 3
   área ← largo * ancho
   DISPLAY(área)
   ```
   :::

   ¿Cuál afirmación explica mejor por qué es preferible el Código 2?

   :::{choice} El código se ejecuta más rápido que el Código 1.
   Los nombres de las variables no afectan la velocidad de ejecución.
   :::

   :::{choice} Utiliza nombres de variables significativos, lo que hace que sea más fácil de entender.
   :correct:

   ¡Correcto! Los nombres descriptivos mejoran la legibilidad y la comprensión.
   :::

   :::{choice} Utiliza más variables, lo que hace que el programa sea más generalizable.
   Ambos códigos utilizan el mismo número de variables.
   :::

   :::{choice} No hay nada que haga que el Código 2 sea preferible al Código 1.
   El código 2 es preferible debido a su mejor legibilidad.
   :::
   ::::
:::::
