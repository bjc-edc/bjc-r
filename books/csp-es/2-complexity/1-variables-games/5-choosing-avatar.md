# Elegir un disfraz

:::{learn}
En Clic Alonzo, el juego alternaba entre dos versiones diferentes del disfraz de Alonzo para decirle al jugador si había hecho clic con éxito en Alonzo. **En esta página**, permitirás que el usuario de tu programa Clic Alonzo elija el disfraz del personaje.
:::

::::{for-you-to-do}
1. :::{sidenote}
   Aprendiste a agregar disfraces en [Unidad 1 Laboratorio 2 Página 3: Personalizar y depurar errores (*debugging*)](../../1-introduction/2-gossip-and-greet/3-customizing.md).
   :::

   Si aún no está abierto, abre tu proyecto U2L1-ClicAlonzo.

2. Configura lo que necesitas para esta nueva versión:

   1. Agrega varios disfraces.
   2. Elimina el disfraz de Alonzo al revés.
   3. Elimina el código del programa que cambia el disfraz cuando haces clic en el personaje.

3. Experimenta con el bloque <img src="../../../../img/blocks/switch-to-costume.es.png" alt="cambiar al disfraz []" class="nopadtb"> usando diferentes entradas para cambiar el disfraz del personaje manualmente unas cuantas veces.
::::

:::{take-note}
Si *estás* jugando y quieres cambiar el disfraz, puedes elegir el disfraz que quieras por nombre desde el menú desplegable del bloque `cambiar a disfraz`. Pero imagina que un amigo no programador va a jugar. Necesitarás *programar* la selección de un nuevo traje dentro del juego, para que tu amigo no tenga que saber nada sobre bloques.
:::

Cuando usaste `artículo de` antes (por ejemplo, dentro de `quién` y `hace que`), estabas accediendo a elementos de la lista *al azar*. Pero también puedes seleccionar un elemento específico especificando su *posición*.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Índice**

El número de posición se denomina **índice** (*index*) del elemento en la lista.

```{image} ../../../../img/3-lists/item-2-of-list-reporting.es.png
:alt: "elemento (2) de (lista (manzana) (cantalupo) (plátano)) con una burbuja de texto que dice 'cantalupo'"
:class: indent
```

En esta lista, 1 es el índice del elemento "manzana", 2 es el índice del elemento "cantalupo", y así sucesivamente.

{ap-standard}`AAP-1.D.8`

En Snap! y en el examen AP, el índice siempre es un número entero (1, 2, 3, 4, etc.). Es un error utilizar un índice inferior a 1 o superior a la longitud de la lista.
:::

Las listas pueden contener cualquier cosa: letras o palabras, disfraces, otras listas o incluso bloques. Puedes usar `mi` para reportar una lista de los disfraces para tu personaje.

:::{sidenote}
El bloque `mi` parece ![mi(s) (vecinos)](../../../../img/blocks/my-neighbors.es.png) hasta que selecciones "disfraces" en su menú desplegable.
:::

```{image} ../../../../img/2-complexity/my-costumes-reporting.es.png
:alt: "mi(s) (disfraces) reporta una lista de tres disfraces: una chica con pelo afro, un pingüino y un unicornio"
:class: indent
```

Y puedes usar `elemento de` junto con `mi` para seleccionar un disfraz en una posición específica de la lista.

:::{endnote}
Algunos bloques (como `artículo de`) tienen ranuras de entrada que esperan una lista. Se nota porque la ranura de entrada se parece a una lista:

```{image} ../../../../img/blocks/item.es.png
:alt: "elemento (1) de 'ranura de entrada con lista'"
:class: indent
```

```{image} ../../../../img/2-complexity/listpic.es.png
:alt: "imagen de una lista con dos elementos"
:class: indent
```
:::

::::{for-you-to-do}
4. {ap-standard}`AAP-2.N parte a`

   Practica usando el *índice* de los disfraces de tu lista para cambiar el disfraz del personaje varias veces.

   :::{div}
   :class: narrower

   Puedes arrastrar bloques a la ranura de entrada de `cambiar al disfraz` aunque sea un menú desplegable.

   ```{image} ../../../../img/blocks/switch-to-costume.es.png
   :alt: "cambiar al disfraz[]"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/switch-to-costume(item-of).es.png
   :alt: "cambiar al disfraz (elemento (1) de 'ranura de entrada con lista')"
   :class: indent
   ```
   :::

5. {ap-standard}`AAP-2.N parte a`

   :::{sidenote}
   Usaste `preguntar` y `responder` en [Unidad 2 Laboratorio 1 Página 2: Revisar la opción del jugador](2-checking-player-guess.md).
   :::

   Modifica tu código para que el jugador pueda seleccionar el disfraz del objeto:

   :::{div}
   :class: list-lower-alpha

   1. Utiliza una variable de secuencia de comandos {var}`disfraces` para almacenar la lista de disfraces de los objetos.
   2. Usa <img src="../../../../img/blocks/show-variable-full-size.es.png" alt="mostrar variable []" class="nopadtb"> para mostrar el contenido de esa variable.
   3. `Pregunta` al jugador "¿Qué número de disfraz quieres?"
   4. Cambia al disfraz con el número de índice en la `respuesta` del jugador.
   5. Oculta la lista de disfraces.
   :::
::::

{anchor}`exam-1`

::::{ap-exam}
:size: full

{ap-standard}`AAP-2.N.1 viñeta 1`

:::{div}
:class: pseudop

La expresión de lista ![elemento (2) de (disfraces)](../../../../img/2-complexity/item-2-of-costumes.es.png) se escribiría como `disfraces[2]` o ![disfraces\[2\]](../../../../img/2-complexity/accessing-blocktran.es.png). Las tres versiones de este código reportarían/devolverían el disfraz de pingüino (si el lenguaje AP tuviera disfraces como tipo de datos):

```{image} ../../../../img/2-complexity/item-2-of-costumes-reporting-penguin.es.png
:alt: "elemento (2) de (disfraces) reporta una imagen del disfraz de pingüino"
:class: indent
```
:::
::::

:::::{for-you-to-do}
6. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) **Sin usar Snap!**, intenta predecir qué reportará cada una de las siguientes expresiones:

   1. ![longitud de (lista (piña) (fresa) (kiwi) (mango))](../../../../img/2-complexity/list-length-quiz-list.es.png)

   2. ![longitud de (unir (piña) (fresa) (kiwi) (mango))](../../../../img/2-complexity/list-length-quiz-join.es.png)

   3. ![longitud de (lista (lista (piña) (fresa) (kiwi)) (mango))](../../../../img/2-complexity/list-length-quiz-nested.es.png)

   4. {ap-standard}`AAP-2.N parte b`

      ![longitud de (elemento (1) de (lista (lista (piña) (fresa) (kiwi)) (mango)))](../../../../img/2-complexity/list-length-quiz-item-of-nested.es.png)

7. Experimente en Snap! para verificar tus predicciones.

8. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.N parte b"

   ¿Cuál de los siguientes bloques reportará **una lista de longitud 3**?

   Elige **todos** los que correspondan.

   :::{choice} ![lista (piña fresa kiwi)](../../../../img/3-lists/check1length3c1.es.png)
   No, esto hace una lista de un elemento, aunque tenga más de una sola palabra.
   :::

   :::{choice} ![elemento 3 de {piña, fresa, kiwi}](../../../../img/3-lists/check1length3c4.es.png)
   No, el elemento 3 de la lista es la palabra "kiwi", que no es una lista en absoluto.
   :::

   :::{choice} ![elemento 2 de {limón, {piña, fresa, kiwi}}](../../../../img/3-lists/check1length3c5.es.png)
   :correct:

   Esta es una de las dos respuestas correctas.
   :::

   :::{choice} ![lista () (piña) ()](../../../../img/3-lists/check1length3c7.es.png)
   :correct:

   Esta es una de las dos respuestas correctas.
   :::
   ::::
:::::

{anchor}`exam-2`

::::{ap-exam}
:size: full

{ap-standard}`AAP-2.N.1 viñeta 7`

:::{div}
:class: pseudop

La expresión ![longitud de (lista de palabras)](../../../../img/2-complexity/example-length.es.png) se escribiría como `LENGTH(listaPalabras)` o ![LENGTH(listaPalabras)](../../../../img/2-complexity/length-blocktran.es.png).
:::
::::
