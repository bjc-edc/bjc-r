# Unidad 2 En el examen AP

## Laboratorio 1: Juegos

::::{ap-exam}
de [**laboratorio 1, página 1**](1-variables-games/1-number-guessing-game.md#exam-1)

{ap-standard}`AAP-1.B.2`

:::{div}
:class: pseudop

![set (secret number) to (7)](../../../img/2-complexity/set-secret-number-to-7.es.png) se escribiría como `númeroSecreto ← 7` o <img src="../../../img/2-complexity/secret-number-assignment-blocktran.es.png" alt="un rectángulo blanco con el texto &#x27;númeroSecreto ← 7&#x27;" class="nopadtb">.
:::
::::

:::::{ap-exam}
de [**laboratorio 1, página 2**](1-variables-games/2-checking-player-guess.md#exam-1)

::::{div}
:class: pseudop

El código ![preguntar (¿Por qué la gallina cruzó la calle?) y esperar; asignar a (respuesta de usuario) el valor (respuesta)](../../../img/2-complexity/chicken-script.es.png) se escribiría como

:::{div}
:class: pre-container

`DISPLAY ("¿Por qué la gallina cruzó la calle?") respuestaUsuario ← INPUT()`
:::

o ![un rectángulo blanco que contiene dos pequeños rectángulos blancos: El primero contiene la palabra 'DISPLAY' en mayúsculas seguido de un rectángulo pequeño blanco que contiene el texto '¿Por qué la gallina cruzó la calle?'. El segundo contiene el texto 'respuestaUsuario ← INPUT()'](../../../img/2-complexity/chicken-script-blocktran.es.png).
::::

{ap-standard}`AAP-3.A.8, AAP-3.A.9`

:::{div}
:class: pseudop

Observa que el procedimiento `INPUT()` (Entrada) acepta el valor del usuario y devuelve ese valor de entrada, que luego se asigna a la variable `respuestaUsuario` con la `←` sintaxis. En Snap!, así es cómo `respuesta` acepta un valor del usuario y lo reporta, y ese reporte es a lo que la computadora `asigna` la variable {var}`respuesta del usuario`.
:::
:::::

::::{ap-exam}
de [**laboratorio 1, página 4**](1-variables-games/4-keeping-score.md#exam-1)

:::{div}
:class: pseudop

<img src="../../../img/2-complexity/change-score-by-1.es.png" alt="incrementar (puntuación) en (1)" class="nopadtb"> (lo que significa ![asignar a(puntuación) el valor (puntuación+1)](../../../img/2-complexity/set-score-to-score-plus-one.es.png)) se escribiría como `puntuación ← puntuación + 1` o ![puntuación ← puntuación + 1](../../../img/2-complexity/score-increment-blocktran.es.png).
:::
::::

::::{ap-exam}
de [**laboratorio 1, página 5**](1-variables-games/5-choosing-avatar.md#exam-1)

{ap-standard}`AAP-2.N.1 viñeta 1`

:::{div}
:class: pseudop

La expresión de lista ![elemento (2) de (disfraces)](../../../img/2-complexity/item-2-of-costumes.es.png) se escribiría como `disfraces[2]` o ![disfraces\[2\]](../../../img/2-complexity/accessing-blocktran.es.png). Las tres versiones de este código reportarían/devolverían el disfraz de pingüino (si el lenguaje AP tuviera disfraces como tipo de datos):

```{image} ../../../img/2-complexity/item-2-of-costumes-reporting-penguin.es.png
:alt: "elemento (2) de (disfraces) reporta una imagen del disfraz de pingüino"
:class: indent
```
:::
::::

::::{ap-exam}
de [**laboratorio 1, página 5**](1-variables-games/5-choosing-avatar.md#exam-2)

{ap-standard}`AAP-2.N.1 viñeta 7`

:::{div}
:class: pseudop

La expresión ![longitud de (lista de palabras)](../../../img/2-complexity/example-length.es.png) se escribiría como `LENGTH(listaPalabras)` o ![LENGTH(listaPalabras)](../../../img/2-complexity/length-blocktran.es.png).
:::
::::

## Laboratorio 2: Elaboración de listas

::::{ap-exam}
de [**laboratorio 2, página 1**](2-data-structures-art/1-shopping-list-app.md#exam-1)

{ap-standard}`AAP-1.C.1 segunda oración, AAP-1.D.7`

:::{div}
:class: pseudop

La expresión de lista ![lista{Señora, Sra. C, mi gato, Hannah, Jake}](../../../img/1-introduction/list-from-who.es.png) se escribiría como `[Señora, Sra. C, mi gato, Hannah, Jake]`. Los elementos se colocan en la lista en el orden en que aparecen en el texto: "Señora" tiene el índice 1, "Sra. C" tiene el índice 2, y así sucesivamente.
:::
::::

::::{ap-exam}
de [**laboratorio 2, página 1**](2-data-structures-art/1-shopping-list-app.md#exam-2)

{ap-standard}`AAP-1.D.7 viñeta 2`

:::{div}
:class: pseudop

La instrucción de asignación ![asignar a (lista de la compra) el valor (lista)](../../../img/2-complexity/example-blank-list-assignment.es.png) se escribiría como `listaDeCompras ← []` o ![listaDeCompras ← \[\]](../../../img/2-complexity/shoppinglist-empty-list-assignment-blocktran.es.png).
:::

{ap-standard}`AAP-1.D.7 viñeta 1`

:::{div}
:class: pseudop

La instrucción de asignación ![asignar a (lista de la compra) el valor {manzanas, pan, zanahorias, arroz, pasta}](../../../img/2-complexity/example-list-assignment.es.png) se escribiría como `listaDeCompras ← [manzanas, pan, zanahorias, arroz, pasta]` o ![listaDeCompras ← \[manzanas, pan, zanahorias, arroz, pasta\]](../../../img/2-complexity/shoppinglist-full-list-assignment-blocktran.es.png). (En esta aplicación, deseará que la `lista de la compra` comience vacía, y luego el usuario `agregue` o `inserte` más artículos comestibles de uno en uno.)
:::
::::

::::{ap-exam}
de [**laboratorio 2, página 1**](2-data-structures-art/1-shopping-list-app.md#exam-3)

{ap-standard}`AAP-2.N.1 viñeta 4`

:::{div}
:class: pseudop

![añadir (tomate) a (lista de la compra)](../../../img/2-complexity/insert-tomatoes-at-2-of-shopping-list.es.png) se escribiría como `INSERT(listaDeCompras, 2, "tomate")` o ![INSERT(listaDeCompras, 2, 'tomate')](../../../img/2-complexity/insert-blocktran.es.png).
:::

:::{div}
:class: pseudop

![añadir (tomate) a (lista de la compra)](../../../img/2-complexity/add-tomatoes-to-shopping-list.es.png) se escribiría como `APPEND(listaDeCompras, "tomate")` o ![APPEND(listaDeCompras, 'tomate')](../../../img/2-complexity/add-blocktran.es.png).
:::

{ap-standard}`AAP-2.N.1 viñeta 5`
::::

::::{ap-exam}
de [**laboratorio 2, página 1**](2-data-structures-art/1-shopping-list-app.md#exam-4)

:::{div}
:class: pseudop

{ap-standard}`AAP-2.N.1 viñeta 6`

![borrar (2) de (lista de la compra)](../../../img/2-complexity/delete-item-2-of-shopping-list.es.png) se escribiría como `REMOVE(listaDeCompras, 2)` o ![REMOVE(listaDeCompras, 2)](../../../img/2-complexity/remove-blocktran.es.png).
:::
::::

:::::{ap-exam}
de [**laboratorio 2, página 1**](2-data-structures-art/1-shopping-list-app.md#exam-5)

::::{div}
:class: pseudop

Los elementos de una lista son *valores*, por lo que **puedes usar `elemento de` en cualquier lugar donde puedas usar cualquier otra expresión**. Por ejemplo:

{ap-standard}`AAP-2.N.1 viñeta 2 y 3`

- Puedes asignar un elemento de lista a una variable. En el examen...

  :::{dropdown} En el examen...
  - ![asignar a(mi comida favorita) el valor (3) de (lista de la compra)](../../../img/2-complexity/assigning-element-to-variable.es.png)se escribiría como`miComidaFavorita ← listaDeCompras[3]` o ![miComidaFavorita ← listaDeCompras\[3\]](../../../img/2-complexity/assigning-element-to-variable-blocktran.es.png)
  :::

- Puedes asignar *cualquier* valor a un elemento de la lista (un número, una cadena, un objeto, un disfraz, un guion, otra lista, etc.). En el examen...

  :::{dropdown} En el examen...
  - ![reemplazar elemento (2) de (lista de la compra) con (tu comida favorita)](../../../img/2-complexity/assigning-variable-to-element.es.png) se escribiría como `listaDeCompras[2] ← tuFavoritaComida` o ![listaDeCompras\[2\] ← tuFavoritaComida](../../../img/2-complexity/assigning-variable-to-element-blocktran.es.png).
  - ![reemplazar elemento (1) de (lista de la compra) con (elemento (3) de (lista de la compra))](../../../img/2-complexity/assigning-element-to-element.es.png) se escribiría como`listaDeCompras[1] ← listaDeCompras[3]` or ![listaDeCompras\[1\] ← listaDeCompras\[3\]](../../../img/2-complexity/assigning-element-to-element-blocktran.es.png).
  :::
::::
:::::

::::{ap-exam}
de [**laboratorio 2, página 1**](2-data-structures-art/1-shopping-list-app.md#exam-6)

Cuando ejecutas este programa en Snap!, la segunda línea de código asigna a {var}`lista de la compra 2` el valor de {var}`lista de la compra` (es decir, la misma lista, no una copia). Por eso, la tercera línea de código modifica *ambas* variables:

```{image} ../../../img/2-complexity/example-list-by-reference.es.png
:alt: "asignar a (lista de la compra) a (lista(manzana)(plátano)) asignar a (lista de la compra 2) el valor (lista de la compra) añadir (zanahoria) a (lista de la compra)"
:class: indent
```

```{image} ../../../img/2-complexity/example-list-by-reference-stage.es.png
:alt: "visualización de la lista de la compra con los contenidos de la variable: manzana, plátano, zanahoria; y visualización de la lista de la compra 2 con los contenidos de la variable: manzana, plátano, zanahoria"
:class: indent
```

{ap-standard}`AAP-1.D.7 viñeta 3, AAP-2.N.2`

:::{div}
:class: pseudop

Sin embargo, en el examen, el enunciado `listaDeCompras2 ← listaDeCompras` hace una *copia* de la lista. Así que al modificar uno de ellos *no* se modifica el otro.
:::

Las reglas sobre cómo usar las listas y cómo se comportan difieren según el lenguaje de programación que estés usando.
::::

:::::{ap-exam}
de [**laboratorio 2, página 3**](2-data-structures-art/3-traversing-list.md#exam-1)

{ap-standard}`AAP-2.O.3`

::::{div}
:class: pseudop

:::{sidenote}
El procedimiento `irA()` no está integrado en el lenguaje del AP, por eso está escrito en minúsculas como otros procedimientos definidos por el programador.
:::

La secuencia de comandos ![para cada (punto) de (mi dibujo) (ir a (punto))](../../../img/2-complexity/example-for-each-point.es.png) se escribiría como

:::{div}
:class: pre-container

`FOR EACH punto IN miDibujo { irA(punto) }`
:::

or ![FOR EACH punto IN miDibujo { irA (punto) }](../../../img/2-complexity/for-each-blocktran.es.png).
::::
:::::

## Laboratorio 3: Tomar decisiones

::::{ap-exam}
de [**laboratorio 3, página 1**](3-predicates/1-what-is-predicate.md#exam-1)

{ap-standard}`AAP-2.E.2`

:::{div}
:class: pseudop

Puedes ver estos cinco operadores relacionales: `=, >, <, ≥, ≤` así como un sexto: `≠`, que significa "distinto a" y reporta `falso` si las dos entradas son iguales y, de lo contrario, reporta `verdadero` (si no son iguales). Cuando escribes el bloque de ![() distinto a ()](../../../img/2-complexity/not-equal.png) , funcionará así:

```{image} ../../../img/2-complexity/not-equal-reporting-true.es.png
:alt: "(3) distinto a (4) reporta verdadero"
:class: indent
```

```{image} ../../../img/2-complexity/not-equal-reporting-false.es.png
:alt: "(3) distinto a(3) reporta falso"
:class: indent
```
:::

Estos seis operadores relacionales reportan un valor booleano (`verdadero` o `falso`).
::::

::::{ap-exam}
de [**laboratorio 3, página 2**](3-predicates/2-combining-predicates.md#exam-1)

{ap-standard}`AAP-2.F.1`

:::{div}
:class: pseudop

Los bloques ![() y ()](../../../img/blocks/and-full-size.es.png), ![() o ()](../../../img/blocks/or.es.png), y ![no ()](../../../img/blocks/not.es.png) aparecerán en inglés como `AND`, `OR` y `NOT` y funcionarán exactamente de la misma manera que lo hacen en Snap!.
:::
::::

## Laboratorio 4: Matemáticas con computadoras

:::::{ap-exam}
de [**laboratorio 4, página 1**](4-making-computers-do-math/1-mod-operator.md#exam-1)

::::{div}
:class: pseudop

:::{sidenote}
Los distintos lenguajes de programación tienen diferentes formas de manejar entradas negativas a la función módulo. Por lo tanto, no verás ningún uso de módulo con un número negativo en el examen.
:::

**El operador `módulo`** ("mod", en inglés): la expresion <img src="../../../img/1-introduction/17-mod-5.es.png" alt="(17) módulo (5)" class="nopadtb"> se escribiría en inglés como `17 MOD 5` en el examen. Si ves una expresión con variables como entrada para `módulo`, tal como `a MOD b`, puedes asumir que {var}`a` es cero o positivo, y {var}`b` es estrictamente positivo (porque no se puede dividir por 0).
::::

{ap-standard}`AAP-2.B.5, AAP-2.C.1, AAP-2.C.2, AAP-2.C.3, AAP-2.C.4`

:::{div}
:class: pseudop

En el examen, puede ver estos cuatro operadores aritméticos: `+`, `-`, `*`, `/` (más, menos, multiplicar, dividir) así como `MOD`. Los operadores aritméticos son parte de la mayoría de los lenguajes de programación. (La mayoría de los lenguajes de texto utilizan `*` en lugar de `×` para la multiplicación porque`×` no está en la mayoría de los teclados, y porque se parece demasiado a la letra x.)
:::

{ap-standard}`AAP-2.L.2`

:::{div}
:class: pseudop

**Orden de operaciones:** En un lenguaje de bloques, la anidación de bloques determina el orden de las operaciones. Por ejemplo, en <img src="../../../img/6-computers/3-times(5+4).png" alt="3 × (5 + 4)" class="nopadtb"> puedes *ver* que el bloque `+` es una entrada al bloque `×`, entonces la expresión significa 3×(5+4). De manera similar, <img src="../../../img/6-computers/(3-times-5)+4.png" alt="(3 × 5) + 4" class="nopadtb"> significa (3×5)+4. En Snap!, es como si hubiera paréntesis alrededor de *todas* las operaciones. Pero en lenguajes de texto, puedes escribir `3 * 4 + 5` sin paréntesis, entonces ahí sí necesitas las reglas que aprendiste en la clase de matemáticas (multiplicación antes de la suma, etc.). El operador `módulo` es como la multiplicación y la división; ocurre *antes* de la suma y la resta. Así por ejemplo, `7 + 5 MOD 2 - 6` significa `7 + 1 - 6`, que es, por supuesto, 2.
:::
:::::

:::::{ap-exam}
de [**laboratorio 4, página 1**](4-making-computers-do-math/1-mod-operator.md#exam-2)

{ap-standard}`AAP-2.H.2`

::::{sidenote}
:::{div}
:class: pseudop

Los procedimientos `mover()` y `girar_sentidoreloj()` no están integrados en el lenguaje del AP y por eso que se escriben en letras minúsculas al igual que otros procedimientos definidos por un programador.
:::
::::

::::{div}
:class: pseudop

La expresión condicional ![si (tamaño> 15) {repetir (4) {mover (tamaño) pasos, girar (90) grados}}](../../../img/2-complexity/if-example-preview-fractal-art.es.png) se escribiría como

:::{div}
:class: pre-container

`IF(tamaño > 15) { REPEAT 4 TIMES { mover(tamaño) girar_sentidoreloj(90) } }`
:::

o ![IF(tamaño > 15) { REPEAT 4 TIMES { mover(tamaño) girar_sentidoreloj(90) } }](../../../img/2-complexity/if-blocktran.es.png)
::::

Como en Snap!, si la condición `(`{var}`tamaño``) > 15` es `verdadero`, se ejecuta el código dentro de la instrucción `si`; pero si la condición es `falso`, el código no se ejecuta.
:::::

::::::{ap-exam}
de [**laboratorio 4, página 3**](4-making-computers-do-math/3-other-math-reporters.md#exam-1)

{ap-standard}`AAP-3.C.2`

:::{sidenote}
Viste la definición de procedimiento para un comando en[Unidad 1 Laboratorio 3, Página 4: Modifica tu molinete](../1-introduction/3-drawing/4-modify-your-pinwheel.md).
:::

:::::{div}
:class: pseudop

La definición de un reportero se parece mucho a la definición de un comando excepto que incluye un `RETURN` (como `reportar`). Por ejemplo, esta definición

:::{sidenote}
En muchos lenguajes (incluido Snap!) las variables deben ser *declaradas* de alguna manera (en Snap!, puedes hacer clic al botón "Crear una variable" o usar el bloque `variable de programa`). Pero el lenguaje de AP no incluye declaraciones de variables, por eso no los verás en el examen.
:::

```{image} ../../../img/2-complexity/square-roots-definition.es.png
:alt: "raíz cuadrada de (número) {variables de programa (raíz positiva), asignar a (raíz positiva) el valor ((raíz cuadrada) de (número)), reporta (lista (raíz positiva) ((-1) × raíz positiva))"
:class: indent
```

se escribiría como

:::{div}
:class: pre-container

`PROCEDURE raízCuadrada(número) { raízPositiva ← sqrt(número) RETURN ([raízPositiva, -1 * raízPositiva]) }`
:::

o ![PROCEDURE raíz cuadrada (número) (raíz positiva ← raíz cuadrada (número)), RETURN (raíz positiva, -1 * raíz positiva)](../../../img/2-complexity/square-roots-definition-blocktran.es.png)

{ap-standard}`AAP-3.A.7`

:::{div}
:class: pseudop

Como con `reportar` en Snap!, cuando se ejecuta un `RETURN`, el flujo de control vuelve al lugar del código donde se llamó el procedimiento, y el procedimiento devuelve el valor de la expresión dentro del comando `RETURN` o el bloque `reportar`.
:::

::::{endnote}
:::{div}
:class: pseudop

También, el procedimiento `sqrt` (abreviatura de *square root*, raíz cuadrada en inglés) no está integrado en el lenguaje del AP, es por eso que está escrito en minúsculas como otros procedimientos definidos por un programador.
:::
::::
:::::
::::::

:::::{ap-exam}
de [**laboratorio 4, página 3**](4-making-computers-do-math/3-other-math-reporters.md#exam-2)

{ap-standard}`AAP-2.H.3`

::::{div}
:class: pseudop

La expresión condicional ![si (a > b) { reportar verdadero } sino { reportar (a = b) }](../../../img/2-complexity/ge-ifelse-no-hat.es.png) se escribiría como

:::{div}
:class: pre-container

`IF(a > b) { RETURN(verdadero) } ELSE { RETURN(a = b) }`
:::

o ![IF(a > b) { RETURN(verdadero) } ELSE { RETURN(a = b) }](../../../img/2-complexity/if-else-blocktran.es.png)
::::

:::{div}
:class: pseudop

Como en Snap!, si la condición `a > b` es verdadera, se ejecuta el código en el primer bloque de declaraciones; si es falsa, se ejecuta el código en el segundo bloque de declaraciones.
:::
:::::
