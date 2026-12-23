# ¿Qué es un predicado?

:::{learn}
**En este laboratorio**, desarrollarás herramientas para ayudar a resolver acertijos de palabras al buscar palabras que coincidan con características específicas.

**En esta página**, revisarás los predicados y crearás algunos que puede usar en otros proyectos.
:::

{ap-standard}`AAP-2.H.1`

Como sabes, los predicados son bloques reporteros (funciones) que siempre reportan un *valor booleano* (solo reportan los valores <img src="../../../../img/blocks/true.es.png" alt="verdadero" class="nopadtb"> o <img src="../../../../img/blocks/false.es.png" alt="falso" class="nopadtb">). En Snap!, los predicados se representan mediante bloques hexagonales. Calculan la *condición* utilizada por los *condicionales* (como `si`, `si / sino`, o `repetir hasta que`) para decidir cuándo hacer algo.

::::{take-note}
Entonces, el *tipo de entrada* de un condicional es booleano y el *tipo de salida* de un predicado también es booleano.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Tipo de entrada**, **tipo de salida**, **dominio** y **rango**

- El **tipo de entrada** (*input type*) (normalmente llamado **dominio** \[*domain*\] entre los programadores) de una función es el tipo de datos que acepta como entrada.
- El **tipo de salida** (*output type*) (normalmente llamado **rango** \[*range*\]) de una función es el tipo de datos que genera al final.
:::

Junto con "abstracción" estas dos ideas se encuentran entre las más importantes de la informática. Si desarrollas el hábito de usarlos en tu forma de pensar, tus programas tendrán muchos menos errores, porque verificarás automáticamente que el tipo de salida de un reportero coincide con el tipo de entrada del bloque que intentas usar.
::::

Los predicados hacen una pregunta verdadera o falsa como "¿Es 3 el número aleatorio?"" o "¿Es verdad que este objeto toca a un objeto llamado 'Líder'?"

Cada bloque `si / sino` tiene dos guiones dentro, exactamente uno de los cuales se ejecutará según el valor que informe el predicado. Luego, la computadora continúa con lo que viene después del bloque `si / sino`.\
[<img src="../../../../img/2-complexity/more-complicated-who-conditional.es.png" alt="si (número al azar entre (1) y (4)) = (3) { reportar (uni (quien) (&#x27;, quien&#x27;) (hace lo que) ( ) (quien) (,)) } sino { reportar (quien) }" class="indent">](../../1-introduction/2-gossip-and-greet/5-if-else.md) [<img src="../../../../img/1-introduction/move-tiny-no-comment.es.png" alt="cuando se pulse bandera verde: repetir hasta (tocando (Líder)?) { apuntar hacia (Líder) mover (1) pasos }" class="indent">](../../1-introduction/5-follow-the-leader/2-sprite-interaction.md)

:::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U2L3-Predicados"</span>![Crear un proyecto nuevo llamado U2L3-Predicados](../../../../img/icons/new-project-called.es.png)
   :::

2. En [Unidad 1 Laboratorio 5](../../1-introduction/5-follow-the-leader/1-following-sprites.md), hiciste un guion para que el objeto siguiera al puntero del ratón.

   ```{image} ../../../../img/2-complexity/U2-follow-that-mouse.es.png
   :alt: "ir a (puntero del ratón)"
   :class: indent
   ```

   {ap-standard}`AAP-2.E parte a`

   Ahora puedes usar uno o más de los siguientes *operadores relacionales* para crear un guion que te permita usar el ratón para escribir en el escenario con dos colores dependiendo de la posición del ratón en el escenario.

   ```{image} ../../../../img/2-complexity/relations.jpg
   :alt: "bloques de menos que, igual a, y mayor que el predicado"
   :class: indent
   ```

   ::::{endnote}
   :::{dropdown} Haz clic para abrir un ejemplo de cómo escribir en el escenario con dos colores.
   ```{image} ../../../../img/2-complexity/writing-mouse-on-stage.gif
   :alt: "utilizar el ratón para escribir 'mouse' en el escenario"
   :class: indent
   ```
   :::
   ::::
:::::

{anchor}`exam-1`

::::{ap-exam}
:size: full

{ap-standard}`AAP-2.E.2`

:::{div}
:class: pseudop

Puedes ver estos cinco operadores relacionales: `=, >, <, ≥, ≤` así como un sexto: `≠`, que significa "distinto a" y reporta `falso` si las dos entradas son iguales y, de lo contrario, reporta `verdadero` (si no son iguales). Cuando escribes el bloque de ![() distinto a ()](../../../../img/2-complexity/not-equal.png) , funcionará así:

```{image} ../../../../img/2-complexity/not-equal-reporting-true.es.png
:alt: "(3) distinto a (4) reporta verdadero"
:class: indent
```

```{image} ../../../../img/2-complexity/not-equal-reporting-false.es.png
:alt: "(3) distinto a(3) reporta falso"
:class: indent
```
:::

Estos seis operadores relacionales reportan un valor booleano (`verdadero` o `falso`).
::::

::::{for-you-to-do}
3. ```{image} ../../../../img/2-complexity/draggable-check-box.es.png
   :alt: "draggable box checked"
   :class: imageRight
   ```

   Haz que el objeto dibuje solo si el botón del ratón está presionado, para que puedas dibujar formas desconectadas. Vas a tener que desmarcar la casilla "arrastrable" sobre el área de secuencias de comandos (que se muestra a la derecha) antes de intentar esto (para que Snap! no piense que estás tratando de arrastrar el objeto cuando haces clic).

   :::{sidenote}
   Probablemente necesitarás usar el bloque de ![bloque de predicado ¿ratón pulsado?](../../../../img/blocks/mouse-down.es.png), que puedes encontrar en la paleta de Sensores.
   :::

   ```{image} ../../../../img/2-complexity/bicolor-hello.es.png
   :alt: "la palabra 'hello' escrita en dos colores"
   :class: indent
   :height: 200px
   ```
::::

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Secuenciación**, **selección** e **iteración**

{ap-standard}`Selección: AAP-2.G.1; secuenciación, selección, iteración: AAP-2.A.4`

**Selección** decide (selecciona) qué parte de un algoritmo ejecutar basado en si una condición es verdadera o falsa.

Cada algoritmo se puede construir usando **secuenciación** (siguiendo los pasos en orden), **selección** (decidir) e **iteración** (repetir).
:::

:::::{for-you-to-do}
4. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.E.4B"

   Considere el siguiente segmento de código.

   ```{image} ../../../../img/2-complexity/2-3-1-password-es.png
   :alt: "fijar (contraseña) a (secreta); preguntar (¿Cual es la contraseña?) y esperar; si (respuesta) ≠ (contraseña) {decir (¡Acceso denegado!)} sino {decir (¡Acceso concedido!)}"
   :class: indent
   ```

   Si un usuario ingresa "contraseña123", ¿cuál será el resultado?

   :::{choice} ¡Acceso concedido!
   "contraseña123" no coincide con "secreta."
   :::

   :::{choice} ¡Acceso denegado!
   :correct:

   ¡Correcto! Como "contraseña123" no es igual a "secreta", la condición "si" es verdadera y se muestra "¡Acceso denegado!".
   :::

   :::{choice} No hay resultado; habrá un mensaje de error.
   Este código se ejecutará sin errores y siempre producirá resultados.
   :::

   :::{choice} Sin resultado; el código no proporciona un resultado para esta situación.
   El código maneja todas las entradas y siempre dice "¡Acceso concedido!" o "¡Acceso denegado!"
   :::
   ::::

5. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-2.L.1D"

   ¿Los siguientes segmentos de código producen el mismo resultado?

   ```{image} ../../../../img/2-complexity/2-3-1-less-than-100-es.png
   :alt: "si (posición x) < (100) {fijar color del lápiz a (azul)} sino {fijar color del lápiz a (amarillo)}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/2-3-1-greater-than-100-es.png
   :alt: "si (posición x) > (100) {fijar color del lápiz a (amarillo)} sino {fijar color del lápiz a (azul)}"
   :class: indent
   ```

   :::{choice} No, dondequiera que un segmento de código establece el color del lápiz en azul, el otro establece el color del lápiz en amarillo (y viceversa).
   En la mayoría de los casos, los dos segmentos de código establecerán el mismo color del lápiz. Observe que ambos segmentos de código tienen signos de desigualdad diferentes (uno es menor que, el otro es mayor que).
   :::

   :::{choice} No, tienen resultados diferentes cuando la posición x del sprite es 100.
   :correct:

   ¡Correcto! Para "si la posición x es menor que 100", la condición "sino" se ejecutará cuando x = 100 (y el color del lápiz será amarillo). De forma similar, para "si la posición x es mayor que 100", la condición "sino" se ejecutará cuando x = 100 (y el color del lápiz será azul).
   :::

   :::{choice} Sí, el resultado para ambos segmentos no cambia: el color del lápiz nunca cambiará.
   En ambos segmentos de código, el color del lápiz cambiará según la posición x del sprite.
   :::

   :::{choice} Sí, siempre que un segmento de código establece el color del lápiz en azul, el otro también lo hace (y lo mismo para el amarillo).
   Esto es cierto excepto cuando la posición x del sprite es exactamente 100.
   :::
   ::::
:::::
