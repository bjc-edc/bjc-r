# Aplicación de Lista de la compra

:::{learn}
**En este laboratorio**, crearás herramientas para almacenar y acceder datos.

**En esta página**, crearás una aplicación de lista de compras.
:::

:::{sidenote}
:size: big

Algunos lenguajes de programación usan la palabra *matriz* en lugar de *lista*.
:::

Muchas aplicaciones de computadoras (listas de contactos, listas de reproducción, calendarios, recordatorios) involucran la manipulación de *listas* de información usando herramientas que buscan, clasifican o cambian los elementos de la lista. Has trabajado con listas antes cuando personalizabas el proyecto de chismes.

{anchor}`exam-1`

::::{ap-exam}
:size: full

{ap-standard}`AAP-1.C.1 segunda oración, AAP-1.D.7`

:::{div}
:class: pseudop

La expresión de lista ![lista{Señora, Sra. C, mi gato, Hannah, Jake}](../../../../img/1-introduction/list-from-who.es.png) se escribiría como `[Señora, Sra. C, mi gato, Hannah, Jake]`. Los elementos se colocan en la lista en el orden en que aparecen en el texto: "Señora" tiene el índice 1, "Sra. C" tiene el índice 2, y así sucesivamente.
:::
::::

:::::{for-you-to-do}
```{image} ../../../../img/icons/pair-programming-swap-reminder.es.png
:alt: "Recuerda intercambiar de pareja"
:class: imageRight
```

1. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/2-complexity/U2L2-ShoppingList.es.xml) Este proyecto contiene disfraces de botones para los objetos en los que el usuario hará clic para controlar los artículos de su lista de compras.

   ::::{endnote}
   :::{dropdown} Haga clic para ver un video que muestra cómo se vería una lista de la compra.
   ```{image} ../../../../img/3-lists/shopping-list-project-v3.es.gif
   :alt: "animación de la aplicación de lista de la compra"
   :class: indent
   ```
   :::
   ::::

2. :::{sidenote}
   :size: big

   Aprendiste a inicializar (crear y establecer) una variable global en [Unidad 2 Laboratorio 1 Página 4: Mantener la puntuación con variables globales](../1-variables-games/4-keeping-score.md).
   :::

   {ap-standard}`AAP-1.C`

   Inicializa una variable {var}`lista de la compra` para almacenar la información.

   1. Haz una variable global llamada {var}`lista de la compra`.

   2. Establece {var}`lista de la compra` en una lista *vacía* (una lista sin nada en ella). Necesitarás un bloque de ![lista ()](../../../../img/blocks/list-full-size.es.png).

      :::{div}
      :class: narrower

      Usa su flecha izquierda para deshacerse de la ranura de entrada para que se vea así: ![lista](../../../../img/blocks/empty-list-block.es.png). De esa forma, tendrás una lista vacía en lugar de una lista con un elemento vacío.
      :::
:::::

{anchor}`exam-2`

::::{ap-exam}
:size: full

{ap-standard}`AAP-1.D.7 viñeta 2`

:::{div}
:class: pseudop

La instrucción de asignación ![asignar a (lista de la compra) el valor (lista)](../../../../img/2-complexity/example-blank-list-assignment.es.png) se escribiría como `listaDeCompras ← []` o ![listaDeCompras ← \[\]](../../../../img/2-complexity/shoppinglist-empty-list-assignment-blocktran.es.png).
:::

{ap-standard}`AAP-1.D.7 viñeta 1`

:::{div}
:class: pseudop

La instrucción de asignación ![asignar a (lista de la compra) el valor {manzanas, pan, zanahorias, arroz, pasta}](../../../../img/2-complexity/example-list-assignment.es.png) se escribiría como `listaDeCompras ← [manzanas, pan, zanahorias, arroz, pasta]` o ![listaDeCompras ← \[manzanas, pan, zanahorias, arroz, pasta\]](../../../../img/2-complexity/shoppinglist-full-list-assignment-blocktran.es.png). (En esta aplicación, deseará que la `lista de la compra` comience vacía, y luego el usuario `agregue` o `inserte` más artículos comestibles de uno en uno.)
:::
::::

## Añadir artículos a una lista

{anchor}`vocab-1`

::::{vocab}
:size: big

\: **Elemento**

:::{comment}
AAP-1.C.2
:::

Un **elemento** (*element*) es otro nombre para un artículo de una lista. (Si el mismo valor está en la lista dos veces, entonces contará como dos elementos diferentes). Cada elemento tiene un *índice* (posición) único en la lista.
::::

Puedes usar el bloque ![insertar (cosa) en (1) de 'entrada de ranura con lista'](../../../../img/blocks/insert.es.png) o ![añadir (cosa) a 'entrada ranura con lista'](../../../../img/blocks/add.es.png) para agregar elementos a una lista.

- `Insertar` coloca el nuevo elemento *antes* del lugar que especificaste.
- `Añadir` coloca el elemento *después* del último elemento existente.

{ap-standard}`AAP-1.D.6`

Asignar una lista a una variable te permite usar un nombre para representar todos los elementos de una lista como una unidad.

{anchor}`exam-3`

::::{ap-exam}
:size: full

{ap-standard}`AAP-2.N.1 viñeta 4`

:::{div}
:class: pseudop

![añadir (tomate) a (lista de la compra)](../../../../img/2-complexity/insert-tomatoes-at-2-of-shopping-list.es.png) se escribiría como `INSERT(listaDeCompras, 2, "tomate")` o ![INSERT(listaDeCompras, 2, 'tomate')](../../../../img/2-complexity/insert-blocktran.es.png).
:::

:::{div}
:class: pseudop

![añadir (tomate) a (lista de la compra)](../../../../img/2-complexity/add-tomatoes-to-shopping-list.es.png) se escribiría como `APPEND(listaDeCompras, "tomate")` o ![APPEND(listaDeCompras, 'tomate')](../../../../img/2-complexity/add-blocktran.es.png).
:::

{ap-standard}`AAP-2.N.1 viñeta 5`
::::

::::{for-you-to-do}
{ap-standard}`AAP-2.N parte a`

:::{sidenote}
:size: big

Has visto los bloques `preguntar` y `responder` en [Unidad 2 Laboratorio 1 Página 2: Comprobarla respuesta del jugador](../1-variables-games/2-checking-player-guess.md).

Has trabajado con múltiples objetos o personajes en [Unidad 1 Laboratorio 2 Página 2: Hacer que los programas hablen](../../1-introduction/2-gossip-and-greet/2-gossip.md).
:::

3. Escribe una secuencia de comandos para el objeto del botón "Agregar artículo" de modo que cuando se haga clic en él, le `pregunte` al usuario por un nuevo elemento y luego coloque la `respuesta` del usuario en la lista de la compra.
4. Prueba el botón "Agregar artículo" varias veces y soluciona cualquier problema.
::::

## Eliminar artículos de una lista

:::{for-you-to-do}
5. Escribe una secuencia de comandos para el objeto del botón "Borrar lista" que le pregunte al usuario si está seguro y que luego vacíe la {var}`lista de la compra`.
6. Prueba el botón "Borrar lista" y corrígelo si es necesario.
:::

También puedes eliminar artículos de una lista usando ![borrar (1) de 'entrada de ranura con lista'](../../../../img/blocks/delete.es.png). El bloque `borrar` toma un número de artículo y una lista como entrada y elimina de la lista el artículo que está en esa posición.

{anchor}`exam-4`

::::{ap-exam}
:size: full

:::{div}
:class: pseudop

{ap-standard}`AAP-2.N.1 viñeta 6`

![borrar (2) de (lista de la compra)](../../../../img/2-complexity/delete-item-2-of-shopping-list.es.png) se escribiría como `REMOVE(listaDeCompras, 2)` o ![REMOVE(listaDeCompras, 2)](../../../../img/2-complexity/remove-blocktran.es.png).
:::
::::

:::{for-you-to-do}
7. Escribe una secuencia de comandos para el objeto del botón "Eliminar artículo" para que cuando se haga clic en él, le pida al usuario que "ingrese el número del artículo del comestible que desea eliminar" y luego elimine el artículo con ese número de la lista de la compra.
8. Prueba el botón "Eliminar artículo".
:::

{anchor}`exam-5`

:::::{ap-exam}
:size: full

::::{div}
:class: pseudop

Los elementos de una lista son *valores*, por lo que **puedes usar `elemento de` en cualquier lugar donde puedas usar cualquier otra expresión**. Por ejemplo:

{ap-standard}`AAP-2.N.1 viñeta 2 y 3`

- Puedes asignar un elemento de lista a una variable. En el examen...

  :::{dropdown} En el examen...
  - ![asignar a(mi comida favorita) el valor (3) de (lista de la compra)](../../../../img/2-complexity/assigning-element-to-variable.es.png)se escribiría como`miComidaFavorita ← listaDeCompras[3]` o ![miComidaFavorita ← listaDeCompras\[3\]](../../../../img/2-complexity/assigning-element-to-variable-blocktran.es.png)
  :::

- Puedes asignar *cualquier* valor a un elemento de la lista (un número, una cadena, un objeto, un disfraz, un guion, otra lista, etc.). En el examen...

  :::{dropdown} En el examen...
  - ![reemplazar elemento (2) de (lista de la compra) con (tu comida favorita)](../../../../img/2-complexity/assigning-variable-to-element.es.png) se escribiría como `listaDeCompras[2] ← tuFavoritaComida` o ![listaDeCompras\[2\] ← tuFavoritaComida](../../../../img/2-complexity/assigning-variable-to-element-blocktran.es.png).
  - ![reemplazar elemento (1) de (lista de la compra) con (elemento (3) de (lista de la compra))](../../../../img/2-complexity/assigning-element-to-element.es.png) se escribiría como`listaDeCompras[1] ← listaDeCompras[3]` or ![listaDeCompras\[1\] ← listaDeCompras\[3\]](../../../../img/2-complexity/assigning-element-to-element-blocktran.es.png).
  :::
::::
:::::

{anchor}`exam-6`

::::{ap-exam}
:size: full

Cuando ejecutas este programa en Snap!, la segunda línea de código asigna a {var}`lista de la compra 2` el valor de {var}`lista de la compra` (es decir, la misma lista, no una copia). Por eso, la tercera línea de código modifica *ambas* variables:

```{image} ../../../../img/2-complexity/example-list-by-reference.es.png
:alt: "asignar a (lista de la compra) a (lista(manzana)(plátano)) asignar a (lista de la compra 2) el valor (lista de la compra) añadir (zanahoria) a (lista de la compra)"
:class: indent
```

```{image} ../../../../img/2-complexity/example-list-by-reference-stage.es.png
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
