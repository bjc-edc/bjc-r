# Guía de respuestas de Snap!

Esta guía te mostrará cómo emparejar los procedimientos en el lenguaje del examen de AP con los bloques en Snap!. Si necesitas una introducción rápida a la programación en Snap!, echa un vistazo al [Curso intensivo de Snap!](course:csp/snap-crash-course).

## Asignación, visualización y entrada

Existen **diferencias significativas** entre el lenguaje utilizado en el examen de AP y Snap! en esta sección.

:::{div}
:class: bordered-table three-col

**En el examen de AP**

<strong>En Snap!</strong>

**Notas**

`a ← expresión`

![fijar (a) a (expresión)](../../img/ref-guide/set-a-to-expression.es.png)

En Snap!, debes crear una variable primero, antes de asignarla un valor. Puedes usar el botón ![Declarar variable](../../img/sys/make-a-variable.es.png) en la paleta de Variables para crear una variable globar o ![variables de programa (a)](<../../img/blocks/script-variables(a).es.png>) para crear una variable local (programa).

`DISPLAY (expresión)`

![decir (expresión)](../../img/ref-guide/say-expression.es.png)

Variaciones de `decir`:

![decir (¡Hola!) durante (2) s](../../img/ref-guide/say-hello-for-2-secs.es.png)

![pensar (Hmm...)](../../img/ref-guide/think-hmm.es.png)

![pensar (Me pregunto si...) durante (5) s](../../img/ref-guide/think-i-wonder-for-5-secs.es.png)

Otra forma de visualizarlo:

![escribir (¡Bienvenido jugador!) tamaño (12)](../../img/ref-guide/write-welcome-player-size-12.es.png)

Hay varias formas de mostrar datos al usuario en Snap!. Una manera es en forma de globos de texto que son "pronunciados" por los objetos del escenario. Aquí está el comportamiento que resulta al ejecutar la instrucción `decir (expresión)`:

```{image} ../../img/ref-guide/sprite-saying-expression.es.png
:alt: "objeto de punta de flecha diciendo la palabra 'expresión' en un globo de diálogo"
:class: indent noshadow
:height: 100px
```

En Snap!, también existen variaciones de este bloque como:

- `decir durante ( ) s`, que mostrará el mensaje solo durante el número de segundos que se especifique, y

- `pensar ( )` y `pensar ( ) durante ( ) s`, que mostrarán el mensaje como un globo de pensamiento en lugar de un globo de diálogo, como este:

  ```{image} ../../img/ref-guide/sprite-thinking-expression.es.png
  :alt: "objeto de punta de flecha pensando la palabra 'expresión' en un globo de pensamiento"
  :class: indent noshadow
  :height: 90px
  ```

El bloque `escribir` es muy diferente, pero todavía es una forma de salida para el usuario. Escribe los contenidos de la primera ranura de entrada en el escenario en el tamaño de letra escrito en la segunda ranura de entrada.

`INPUT ()`

![preguntar () y esperar](../../img/blocks/ask-empty-full-size.es.png)

![respuesta](../../img/blocks/answer-full-size.es.png)

En Snap!, la entrada del usuario siempre se solicita ejecutando un comando `preguntar`. Al usuario se le hace la pregunta que se ha escrito en la ranura de entrada de `preguntar`, y su respuesta se puede acceder utilizando el bloque `respuesta`, que se puede colocar en una ranura de entrada al igual que una variable.
:::

## Operadores aritméticos y procedimientos numéricos

En esta sección, **no hay diferencias importantes** entre el lenguaje utilizado en el examen de AP y Snap!.

:::{div}
:class: bordered-table three-col

**En el Examen de AP**

<strong>En Snap!</strong>

**Notas**

`a + b`\
`a – b`\
`a * b`\
`a / b`

![(a) + (b)](../../img/ref-guide/a+b.png)

![(a) – (b)](../../img/ref-guide/a-b.png)

![(a) * (b)](../../img/ref-guide/axb.png)

![(a) / (b)](../../img/ref-guide/adivb.png)

Estos bloques son directos. Puedes colocar cualquier expresión numérica en las ranuras de entrada, incluyendo números o variables. Por ejemplo: ![(b) / (2)](../../img/ref-guide/b-over-2.png) o ![((5) × (c)) + (3)](../../img/ref-guide/5c+3.png)

`a MOD b`

![(a) módulo (b)](../../img/ref-guide/a-mod-b.es.png)

Igual que antes: Puedes utilizar cualquier expresión numérica como entrada. Por ejemplo: ![(((5) × (c)) + (3)) módulo (7)](../../img/ref-guide/5c+3-mod-7.es.png)

`RANDOM (a, b)`

![número al azar entre (a) y (b)](../../img/ref-guide/pick-random-a-to-b.es.png)

Igual que antes: puedes utilizar cualquier expresión numérica como entrada.
:::

## Operadores relacionales y booleanos

Hay **una diferencia** entre el lenguaje utilizado en el examen de AP y Snap! en esta sección: **tendrás que crear algunos procedimientos tú mismo**.

:::{div}
:class: bordered-table three-col

**En el Examen de AP**

<strong>En Snap!</strong>

**Notas**

`a = b`\
`a ≠ b`\
`a > b`\
`a < b`\
`a ≥ b`\
`a ≤ b`

![(a) = (b)](../../img/ref-guide/a=b.png)

No hay bloque `≠`.

![(a) > (b)](../../img/ref-guide/a-gt-b.png)

![(a) < (b)](../../img/ref-guide/a-lt-b.png)

No hay bloque `≥`.\
No hay bloque `≤`.

La forma del bloque hexagonal indica que se trata de un bloque *predicado*; solo reporta (devuelve) `verdadero` o `falso`.

No existen los bloques `≠` (no es igual), `≥` (mayor o igual) ni `≤` (menor o igual) ya construidos en Snap!, pero son fáciles de construir: ![no ((a) = (b))](../../img/ref-guide/not-equal.es.png), ![no ((a) > (b))](../../img/ref-guide/not-less.es.png), and ![no ((a) < (b))](../../img/ref-guide/not-more.es.png).

`NOT condición`

![no ()](../../img/blocks/not.es.png)

Las ranuras de entrada hexagonales indican que se espera una expresión de tipo predicado (`verdadero`/`falso`) como entrada (una condición).

`condición1 AND condición2`

![() y ()](../../img/blocks/and-full-size.es.png)

Igual que antes: las ranuras de entrada hexagonales requieren entradas de tipo predicado.

`condición1 OR condición2`

![() or ()](../../img/blocks/or.es.png)

Igual que antes: las ranuras de entrada hexagonales requieren entradas de tipo predicado.
:::

## Selección

**No hay diferencias importantes** entre el lenguaje utilizado en el examen de AP y Snap! en esta sección.

::::{div}
:class: bordered-table three-col

**En el Examen de AP**

<strong>En Snap!</strong>

**Notas**

:::{div}
:class: pre-container

`IF (condición) { <bloque de enunciados> }`
:::

![si](../../img/blocks/if-full-size.es.png)

Este es un ejemplo de cómo el enunciado `si` se vería en Snap! cuando tiene una condición y una secuencia de enunciados:

```{image} ../../img/ref-guide/if-example.es.png
:alt: "si (puntuación del jugador > 100) { ir a x: (0) y: (0) decir (¡Ganaste!) }"
:class: indent
```

:::{div}
:class: pre-container

`IF (condición) { <primer bloque de enunciados> } ELSE { <segundo bloque de enunciados> }`
:::

![si / si no](../../img/blocks/if-else-full-size.es.png)

Este es un ejemplo de cómo el enunciado `si / si no` se vería en Snap! cuando tiene una condición y dos secuencias de enunciados:

```{image} ../../img/ref-guide/if-else-example.es.png
:alt: "si (puntuación del jugador 1 > puntuación del jugador 2) { ir a x: (100) y: (0) decir (¡Ganó el jugador 1!) } si no { ir a x: (-100) y: (0) decir (¡Ganó el jugador 2!) }"
:class: indent
```
::::

## Iteración

**No hay diferencias significativas** entre el lenguaje utilizado en el examen de AP y Snap! en esta sección.

::::{div}
:class: bordered-table three-col

**En el Examen de AP**

<strong>En Snap!</strong>

**Notas**

:::{div}
:class: pre-container

`REPEAT n TIMES { <bloque de enunciados> }`
:::

![repetir](../../img/blocks/repeat.es.png)

Este es un ejemplo de cómo el enunciado `repetir` se vería en Snap! cuando tiene un número como entrada y una secuencia de enunciados:

```{image} ../../img/ref-guide/repeat-example.es.png
:alt: "repetir (4) veces { mover (100) pasos girar ↻ (90) grados }"
:class: indent
```

```{image} ../../img/ref-guide/repeat-example-stage.jpg
:alt: "objeto de punta de flecha acaba de dibujar un cuadrado"
:class: indent noshadow
```

:::{div}
:class: pre-container

`REPEAT UNTIL (condición) { <bloque de enunciados> }`
:::

![repetir hasta que](../../img/blocks/repeat-until.es.png)

Este es un ejemplo de cómo el enunciado `repetir hasta que` se vería en Snap! cuando tiene un número como entrada y una secuencia de enunciados:

```{image} ../../img/ref-guide/repeat-until-example.es.png
:alt: "fijar (longitud de cuadriral) a (100) reptir hasta que (longitud de cuadriral) < 30 { mover (longitud de cuadriral) pasos girar ↻ (90) grados incrementar (longitud de cuadriral) en (-5) }"
:class: indent
```

```{image} ../../img/ref-guide/repeat-until-example-stage.jpg
:alt: "objeto punta de flecha acaba de dibujar una espiral cuadrada pero se detuvo antes de llegar al centro"
:class: indent noshadow
```
::::

## Operaciones de lista

Existen **solamente pequeñas diferencias** en la redacción y estructura entre el lenguaje utilizado en el examen de AP y Snap! en esta sección.

::::{div}
:class: bordered-table three-col

**En el Examen de AP**

<strong>En Snap!</strong>

**Notas**

`lista[i]`

![elemento (i) de (lista)](../../img/ref-guide/item-i-of-list.es.png)

Por ejemplo,

```{image} ../../img/ref-guide/hello-goodbye.es.png
:alt: "lista (hola) (adiós) reporta la listat [hola, adiós]"
:class: indent
```

```{image} ../../img/ref-guide/goodbye.es.png
:alt: "elemento (2) de (lista (hola) (adiós)) reporta 'adiós'"
:class: indent
```

Puedes identificar qué tipo de entrada se espera en cada ranura de entrada de un bloque en Snap! por su forma. Por ejemplo, ![elemento () de 'ranura de entrada de lista'](../../img/blocks/item.es.png) toma un número como su primera entrada (indicado por la ranura de entrada redonda) y una lista como su segunda entrada (indicado por la pequeña imagen de una lista):

```{image} ../../img/2-complexity/listpic.es.png
:alt: "imagen de lista de 2 elementos"
:class: indent
```

Además, hay un menú desplegable para la primera ranura de entrada que te permite seleccionar el primer elemento, el último o un elemento aleatorio de la lista en lugar de escribir un número o arrastrar y soltar una variable.

`lista[i] ← lista[j]`

![reemplazar elemento (i) de (lista) con (elemento (j) de (lista))](../../img/ref-guide/replace-item-i-of-list-with-item-j-of-list.es.png)

A primera vista, esto parece un poco diferente en el examen que en Snap!, pero si lees en voz alta el código de Snap!, queda claro lo que hace: reemplaza el elemento en la posición número {var}`i` en la lista con el elemento en la posición número {var}`j` en la lista.

Aquí tienes un ejempo:

```{image} ../../img/ref-guide/replace-example.es.png
:alt: "reemplazar elemento (2) de (lista de la compra) con (pan de centeno)"
:class: indent
```

`lista ← [valor1, valor2, valor3]`

![fijar (lista) a (lista (valor1) (valor2) (valor3))](../../img/ref-guide/set-list-to-list-value1-value2-value3.es.png)

En Snap!, se recomienda no nombrar ninguna variable {var}`lista` porque hay un bloque llamado `lista` que crea nuevas listas. Aquí tienes algunos ejemplos de nombres de lista mejores (realmente, cualquier nombre excepto "lista" está bien; ese nombre de variable solo se muestra a la izquierda para que coincida con la hoja de referencia del examen de AP): ![fijar (lista de la compra) a (lista (manzanas) (bananas) (naranjas) (zanahorias) (pan) (arroz))](../../img/ref-guide/set-list-example-1.es.png) ![fijar (nombres de artistas) a (lista (lista (Ariana) (Grande)) (lista (Bruno) (Mars)) (lista (Selena) (Gomez)) )](../../img/ref-guide/set-list-example-2.es.png)

:::{div}
:class: pre-container

`FOR EACH elemento IN lista { <bloque de enunciados> }`
:::

![para cada (elemento) en (lista)](../../img/ref-guide/for-each-item-in-list.es.png)

Puedes cambiar el nombre de la primera variable haciendo clic en ella.

Aquí tienes un ejemplo de cómo podría verse el enunciado `para cada` en Snap! cuando tiene un nombre de lista real y una instrucción dentro:

![para cada (artículo de supermercado) en (lista de la compra) { decir (artículo de supermercado) durante (2) s }](../../img/ref-guide/for-each-example.es.png)

`INSERT (lista, i, valor)`

![insertar (valor) en (i) de (lista)](../../img/ref-guide/insert-value-at-i-of-list.es.png)

:::{div}
:class: pseudop

El comando `insertar` de Snap! funciona igual que el procedimiento `INSERT` del lenguaje del examen de AP; solo cambia el orden de las entradas.
:::

`APPEND (lista, valor)`

![añadir (valor) a (lista)](../../img/ref-guide/add-value-to-list.es.png)

:::{div}
:class: pseudop

El comando `añadir` de Snap! funciona como el procedimiento `APPEND`; solo cambia el orden de las entradas.
:::

`REMOVE (lista, i)`

![delete (i) of (list)](../../img/ref-guide/delete-i-of-list.es.png)

:::{div}
:class: pseudop

El comando `borrar` de Snap! funciona como el procedimiento `REMOVE`; solo cambia el orden de las entradas.
:::

`LENGTH (lista)`

![longitud de (lista)](../../img/ref-guide/length-of-list.es.png)

Recuerda que Snap! tiene dos bloques de `longitud`:

- un bloque `longitud` de "Lista" para medir listas: ![longitud de 'lista en la ranura de entrada'](../../img/blocks/length-list.es.png) y
- un bloque de `longitud` de "Operadores" para medir cadenas: ![longitud de 'ranura de entrada de texto'](../../img/blocks/length-of-blank-operator.es.png)

Puedes distinguirlos por la paleta en la que se encuentran (Variables u Operadores), su color y la forma de su ranura de entrada (una pequeña imagen de una lista o una ranura de escritura blanca para palabras).
::::

## Procedimientos

::::{div}
:class: bordered-table three-col

**En el Examen de AP**

<strong>En Snap!</strong>

**Notas**

:::{div}
:class: pre-container

`PROCEDURE nombre (parámetro1, parámetro2, ...) { <instrucciones> }`
:::

Definición del bloque *comando* en blanco ![nombre (parámetro1) (parámetro2) {}](../../img/ref-guide/command-def.es.png)

En Snap!, los procedimientos que *hacen* algo se llaman *comandos*. Los bloques de comandos tienen una forma rectangular de pieza de rompecabezas porque son instrucciones para la computadora diseñadas para encajar una tras otra.

Cuando creas un bloque, eliges el nombre del bloque, los parámetros de entrada y la paleta en la que debería aparecer (el color). Luego, diseñas las instrucciones que se ejecutarán cuando se haga clic en el bloque. Aquí tienes un ejemplo de cómo podría ser la definición de un bloque de comando real en Snap!:

```{image} ../../img/ref-guide/draw-square-def.es.png
:alt: "dibujar cuadrado, tamaño: (tamaño) { bajar lápiz repetir (4) { mover (tamaño) pasos girar ↻ (90) grados } }"
:class: indent
```

Puedes aprender más acerca de cómo hacer bloques y añadir entradas en la Guía de respuestas de Snap!.

:::{div}
:class: pre-container

`PROCEDURE nombre (parámetro1, parámetro2, ...) { <instrucciones> RETURN expresión }`
:::

Definición del bloque *reportero* en blanco ![nombre (parámetro1) (parámetro2) {reportar ()}](../../img/ref-guide/reporter-def.es.png)

En Snap!, los procedimientos que *reportan* (devuelven) un valor se llaman *reporteros*. Los bloques de reporteros tienen una forma redondeada y se puede hacer clic sobre ellos para reportar un valor al programador, o puedes arrastrarlos a una ranura de entrada vacía de otro bloque para utilizarlos como entrada.

Cuando creas un bloque reportero, la definición del bloque incluye automáticamente un bloque `reportar`. El valor de la expresión en la ranura de entrada de este bloque `reportar` es el valor que se devuelve cuando se ejecuta el reportero.

Aquí tienes un ejemplo de cómo se vería una definición de un bloque reportero real en Snap!:

```{image} ../../img/1-introduction/double-block-definition.es.png
:alt: "doble (número) { reportar (2 * x (número)) }"
:class: indent
```
::::

## Robot

Estos bloques **no existen** en Snap!, pero Snap! tiene algo similar: el movimiento de los objetos. La gran diferencia es que los bloques de robot en el lenguaje de AP funcionan en una cuadrícula, por lo que el robot solo puede moverse vertical u horizontalmente. En Snap!, los objetos se mueven con mucha más flexibilidad, aunque puedes utilizar bloques de Snap! para simular el movimiento del robot.

::::{div}
:class: bordered-table two-col

**En el Examen de AP**

<strong>Notas sobre cómo recrearlo en Snap!</strong>

`MOVE_FORWARD ()`

En Snap!, puedes usar el bloque ![mover ( ) pasos](../../img/blocks/move-empty-full-size.es.png) para mover el objeto hacia adelante cualquier número de pasos.

:::{div}
:class: pseudop

En el examen, no puedes asignar una entrada a `MOVE_FORWARD ()`, por lo que si deseas que se mueva más de un cuadrado de la cuadrícula, tienes que llamar al procedimiento repetitivamente.
:::

:::{div}
:class: pseudop

Puede usar el bloque `mover` de Snap! para simular el procedimiento `MOVE_FORWARD ()` de AP: basta con usar una entrada que sea exactamente del mismo tamaño que la longitud del lado de los cuadrados de la cuadrícula.
:::

`ROTATE_LEFT ()`\
`ROTATE_RIGHT ()`

En Snap!, puedes usar los bloques ![girar ↺ (90) grados](../../img/blocks/turn-left-90-full-size.es.png) y ![girar ↻ (90) grados](../../img/blocks/turn-right-90-full-size.png) para girar el objeto cualquier número de grados.

:::{div}
:class: pseudop

En el examen, no puedes asignar una entrada a `ROTATE_LEFT ()` o a `ROTATE_RIGHT ()`; estos procedimientos de AP siempre girar exactamente 90 grados ya que se usan solamente para mover a un robot en una cuadrícula.
:::

:::{div}
:class: pseudop

Puedes usar los bloques `girar ↺` o `girar ↻` de Snap! para simular los procedimientos `ROTATE_LEFT ()` o `ROTATE_RIGHT ()` de AP: solo usa 90 grados como valor de entrada.
:::

`CAN_MOVE (dirección)`

:::{div}
:class: pseudop

En Snap!, hay varias maneras de detectar lo que rodea a un objeto, pero ya que no es un robot, no hay algo como `CAN_MOVE (dirección)`, que devuelva verdadero o falso dependiendo de si el robot puede moverse o no en esa dirección sin chocarse con una pared o caminar fuera del laberinto.
:::

En Snap!, puedes utilizar estos bloques para ayudar a que tus objetos determinen cómo moverse: ![¿tocando el color 'ranura de entrada de color'?](../../img/blocks/touching-color.es.png), ![¿color 'ranura de entrada de color' tocando 'ranura de entrada de color'?](../../img/blocks/color-is-touching-color.es.png), y

```{image} ../../img/blocks/touching-menu-open.es.png
:alt: "bloque ¿tocando el color () ? con el menú abierto que muestra tres opciones: puntero del ratón, borde del escenario y rastro del lápiz"
:height: 150px
```
::::
