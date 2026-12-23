# Unidad 2: Abstracción

## Laboratorio 1: Juegos

{anchor}`vocab-1`

::::{vocab}
[**Laboratorio 1, página 1**](1-variables-games/1-number-guessing-game.md#vocab-1): **Variable**

{ap-standard}`AAP-1.A.1`

Una **variable** es como un cuadro que puede contener un valor a cada vez, como una palabra, un disfraz o una lista (que puede contener muchas cosas). Puedes mirar lo que hay dentro las veces que quieras.

:::{endnote}
En [Unidad 1 Laboratorio 2 Página 2: Hacer que los programas hablen](../1-introduction/2-gossip-and-greet/2-gossip.md), aprendiste sobre *abstracción de procedimientos:* dar nombres a los programas colocándolos en nuevos bloques. Aquí, estamos comenzando a observar la *abstracción de datos*, dando nombres a números, texto, listas, etc. Cuando le das un nombre a algo, puedes referirte a él sin saber exactamente cuál es el valor.
:::
::::

{anchor}`vocab-2`

:::{vocab}
[**Laboratorio 1, página 1**](1-variables-games/1-number-guessing-game.md#vocab-2): **Variable local**

Una **variable local** se puede configurar o usar solo en el entorno en el que se define. Este término incluye entradas a procedimientos y variables creadas por el bloque `para` o `variables de programa`.
:::

{anchor}`vocab-3`

:::::{vocab}
[**Laboratorio 1, página 2**](1-variables-games/2-checking-player-guess.md#vocab-1): **Predicado** y **valor booleano**

::::{sidenote}
:size: big

:::{dropdown} ![Leer más](../../../img/icons/read-more-mini.png) ¿Cuál es el origen de la palabra *booleano*?
La palabra booleano se origina en el nombre de una persona, George Boole, que inventó la rama de las matemáticas que se ocupa de las operaciones booleanas (como `y`, `o`, y `no`).
:::
::::

Un **predicado** (*predicate*) es un reportero en forma de hexágono que hace una pregunta de verdadero/falso como estos ejemplos:

```{image} ../../../img/2-complexity/8-gt-7-reporting-true.es.png
:alt: "8 > 7 reporta verdadero"
:class: indent
```

```{image} ../../../img/2-complexity/6-gt-7-reporting-false.es.png
:alt: "6 > 7 reporta falso"
:class: indent
```

{ap-standard}`AAP-2.E.1`

Los predicados reportan un **valor booleano** (*Boolean value*) (ya sea ![verdadero](../../../img/blocks/true.es.png) o ![falso](../../../img/blocks/false.es.png)).
:::::

{anchor}`vocab-4`

:::::{vocab}
[**Laboratorio 1, página 2**](1-variables-games/2-checking-player-guess.md#vocab-2): **Condiciones** y **condicionales**

Los bloques `si`(*if*) y `si / sino` (*if-else*) se denominan **condicionales** porque controlan el código en función de una **condición** verdadera o falsa.

::::{endnote}
:::{dropdown} Haz clic para ver ejemplos de predicados que se usan dentro de condicionales.
[<img src="../../../img/1-introduction/more-complicated-who-script.es.png" alt="más complicado quién { si (número al azar entre (1) y (4)) = (3) { reportar (unir (quién) (&#x27;, quién&#x27;) (hace) ( ) (quién) (,)) } sino { reportar (quién) } }" class="indent">](../1-introduction/2-gossip-and-greet/5-if-else.md) [<img src="../../../img/1-introduction/move-tiny-no-comment.es.png" alt="cuando se pulse bandera verde: repetir hasta que (tocando (líder)?) { apuntar en dirección (líder) mover (1) pasos }" class="indent">](../1-introduction/5-follow-the-leader/2-sprite-interaction.md)
:::
::::
:::::

{anchor}`vocab-5`

:::{vocab}
[**Laboratorio 1, página 4**](1-variables-games/4-keeping-score.md#vocab-1): **Variable global**

Una **variable global** (*global variable*) es una variable que todos los scripts del programa pueden utilizar.
:::

{anchor}`vocab-6`

:::{vocab}
[**Laboratorio 1, página 4**](1-variables-games/4-keeping-score.md#vocab-2): **Inicialización**

Establecer el valor inicial de una variable se conoce como **inicializar**la variable.
:::

{anchor}`vocab-7`

:::{vocab}
[**Laboratorio 1, página 5**](1-variables-games/5-choosing-avatar.md#vocab-1): **Índice**

El número de posición se denomina **índice** (*index*) del elemento en la lista.

```{image} ../../../img/3-lists/item-2-of-list-reporting.es.png
:alt: "elemento (2) de (lista (manzana) (cantalupo) (plátano)) con una burbuja de texto que dice 'cantalupo'"
:class: indent
```

En esta lista, 1 es el índice del elemento "manzana", 2 es el índice del elemento "cantalupo", y así sucesivamente.

{ap-standard}`AAP-1.D.8`

En Snap! y en el examen AP, el índice siempre es un número entero (1, 2, 3, 4, etc.). Es un error utilizar un índice inferior a 1 o superior a la longitud de la lista.
:::

## Laboratorio 2: Elaboración de listas

{anchor}`vocab-8`

::::{vocab}
[**Laboratorio 2, página 1**](2-data-structures-art/1-shopping-list-app.md#vocab-1): **Elemento**

:::{comment}
AAP-1.C.2
:::

Un **elemento** (*element*) es otro nombre para un artículo de una lista. (Si el mismo valor está en la lista dos veces, entonces contará como dos elementos diferentes). Cada elemento tiene un *índice* (posición) único en la lista.
::::

{anchor}`vocab-9`

:::{vocab}
[**Laboratorio 2, página 2**](2-data-structures-art/2-quizzes.md#vocab-1): **Sublista**

Una **sublista** (*sublist*) es una lista que se utiliza como elemento de otra lista.

(La palabra sublista también se usa para referirse a algún subconjunto de una lista).
:::

{anchor}`vocab-10`

::::{vocab}
[**Laboratorio 2, página 2**](2-data-structures-art/2-quizzes.md#vocab-2): **Tipos de datos**

- Un **tipo de datos** (*data type*) es la variedad de dato a la que algo pertenece (número, cadena de texto, lista, etc.). Por ejemplo, *número* es el tipo de datos para la primera entrada a ![elemento (1) de ()](../../../img/blocks/item.es.png) y *lista* es el tipo de dato para su segunda entrada.

- {ap-standard}`AAP-1.A.3 segunda oración`

  Cada lenguaje de programación proporciona algunos **tipos de datos primitivos** (*primitive data types*) (tipos de datos integrados). Por ejemplo, Snap! proporciona números, texto (palabras y oraciones), booleanos (verdadero o falso), listas y algunos que aún no has utilizado como datos (como objetos y disfraces). Este menú muestra todos los tipos primitivos de Snap!.

  :::{dropdown} Este menú muestra todos los tipos primitivos de Snap!.
  ```{image} ../../../img/2-complexity/isa-menu.png
  :alt: "tipos primitivos: número, texto, booleano, lista, objeto, comando, reportero, predicado"
  :class: indent
  ```
  :::
::::

{anchor}`vocab-11`

::::{vocab}
[**Laboratorio 2, página 2**](2-data-structures-art/2-quizzes.md#vocab-3): **Tipos de datos abstractos (ADT)** y **abstracción de datos**

- {ap-standard}`AAP.1.D.1`

  :::{sidenote}
  :size: big

  La palabra "abstracto" se usa, con frecuencia y de manera casual, para referirse a algo *más difícil* de entender o más complejo, pero en informática, su significado es casi el opuesto. Los ADT son cosas que tú, como programador, creas para que tu programa sea *más fácil* para que tanto tú como otros puedan leer, depurar y mejorar.
  :::

  Un **tipo de datos abstractos (ADT)** (*abstract data type*) es un tipo de datos personalizado que es significativo para tu programa. No está integrado en el lenguaje; lo desarrollas mientras codificas. Esta es una abstracción porque oculta los detalles dentro del constructor y los selectores para que el programador que usa un `elemento de prueba` tenga que pensar solo en preguntas y respuestas, no en índices de lista.

- El bloque de ![elemento de prueba, pregunta: () respuesta: ()](../../../img/2-complexity/quiz-item-constructor.es.png) es el **constructor**; *construye* un ejemplo de la estructura de datos. Al nombrar las piezas de la estructura, el constructor se asegura de que cada vez que lo use, construya la estructura en el orden correcto.

- Los bloques ![pregunta de prueba: ()](../../../img/2-complexity/question-selector.es.png) y ![pregunta de prueba: ()](../../../img/2-complexity/answer-selector.es.png) son los **selectores**; cada uno *selecciona* una parte de la estructura de datos.

El constructor y el selector juntos implementan el `elemento de prueba` *tipo de datos abstracto*.

- {ap-standard}`DAT-1.A.5`

  **Abstracción de datos** (*data abstraction*) es la creación y el uso de tipos de datos abstractos en un programa.
::::

{anchor}`vocab-12`

:::{vocab}
[**Laboratorio 2, página 2**](2-data-structures-art/2-quizzes.md#vocab-4): **Tabla**

Una **tabla** (*table*) es una estructura de datos bidimensional con filas y columnas. Si conoces un programa de *hojas de cálculo*, lo que este muestra es una tabla.

En Snap!, una tabla se implementa como una lista de listas, en la que cada sublista es una fila de la tabla.
:::

{anchor}`vocab-13`

:::{vocab}
[**Laboratorio 2, página 3**](2-data-structures-art/3-traversing-list.md#vocab-1): **Composición de funciones**

Utilizar el resultado de `elemento` como entrada para `dirección de contacto` se denomina **composición** (*composition*) de funciones.
:::

{anchor}`vocab-14`

:::{vocab}
[**Laboratorio 2, página 3**](2-data-structures-art/3-traversing-list.md#vocab-2): **Recorrer una lista**

{ap-standard}`AAP-2.O.2`

**Recorrer** (*traversing*) una lista significa mirar cada elemento de la lista. `Para cada` es iterativo. Es decir, es repetitivo, como `para`, que también puede atravesar una lista. Pero a diferencia de `para`, `para cada` recorre la lista *sin usar números de índice*.
:::

## Laboratorio 3: Tomar decisiones

{anchor}`vocab-15`

:::{vocab}
[**Laboratorio 3, página 1**](3-predicates/1-what-is-predicate.md#vocab-1): **Tipo de entrada**, **tipo de salida**, **dominio** y **rango**

- El **tipo de entrada** (*input type*) (normalmente llamado **dominio** \[*domain*\] entre los programadores) de una función es el tipo de datos que acepta como entrada.
- El **tipo de salida** (*output type*) (normalmente llamado **rango** \[*range*\]) de una función es el tipo de datos que genera al final.
:::

{anchor}`vocab-16`

:::{vocab}
[**Laboratorio 3, página 1**](3-predicates/1-what-is-predicate.md#vocab-2): **Secuenciación**, **selección** e **iteración**

{ap-standard}`Selección: AAP-2.G.1; secuenciación, selección, iteración: AAP-2.A.4`

**Selección** decide (selecciona) qué parte de un algoritmo ejecutar basado en si una condición es verdadera o falsa.

Cada algoritmo se puede construir usando **secuenciación** (siguiendo los pasos en orden), **selección** (decidir) e **iteración** (repetir).
:::

{anchor}`vocab-17`

:::{vocab}
[**Laboratorio 3, página 3**](3-predicates/3-combining-conditionals.md#vocab-1): **Condicional anidada**

{ap-standard}`AAP-2.I.1`

Una **sentencia condicional anidada** (*nested conditional statement*) es una sentencia `si` o `si / sino` dentro de otra sentencia `si / sino`.
:::

{anchor}`vocab-18`

:::{vocab}
[**Laboratorio 3, página 5**](3-predicates/5-keeping-list-items.md#vocab-1): **Cadena** e **índice**

- {ap-standard}`AAP-1.C.4`

  Una **cadena** (*string*) es una secuencia ordenada de caracteres.

- {ap-standard}`AAP-1.C.3 (strings)`

  [Ya aprendiste](2-data-structures-art/2-quizzes.md) la palabra **índice** (*index*) para la posición de un elemento en una lista. La misma palabra se utiliza para la posición de un carácter en una cadena (por ejemplo, una letra en una palabra). Entonces, la primera entrada de `letra` es el índice.
:::

## Laboratorio 4: Matemáticas con computadoras

{anchor}`vocab-19`

::::{vocab}
[**Laboratorio 4, página 2**](4-making-computers-do-math/2-math-predicates.md#vocab-1): **Biblioteca de software**

:::{comment}
AAP-3.D.1
:::

Una **biblioteca de software** (*software library*) es una colección de procedimientos que se pueden usar en programas.
::::

{anchor}`vocab-20`

::::::{vocab}
[**Laboratorio 4, página 2**](4-making-computers-do-math/2-math-predicates.md#vocab-2): **Interfaz de programa de aplicación (API)**

{ap-standard}`AAP-3.D.4, AAP-3.D.5`

Una **interfaz de programa de aplicación** (*application program interface* o API, por sus siglas en inglés) documenta lo que un programador necesita saber sobre el uso de la biblioteca: es una descripción del propósito, las entradas y las salidas de cada procedimiento (pero no sus algoritmos).

:::::{endnote}
::::{dropdown} ¿Qué es una API web?
Un tipo común de API es una *API web* en la que la biblioteca existe en la computadora de otra persona. Por ejemplo, la [API de los Mapas de Google](https://developers.google.com/maps/documentation/embed/start) describe cómo incrustar un mapa de Google en tu propio sitio web.

:::{todo}
I'm actually inclined to cut all the rest of this yellow box. --MF, 1/15/20
:::

Una API web es solo una llamada a un procedimiento en otra máquina. Por ejemplo, estas son tres notaciones diferentes para la misma llamada de procedimiento, que busca el número de búsquedas de "BJC" en EE. UU.:

- [https://trends.google.com/trends/explore?q=BJC&geo=US](https://trends.google.com/trends/explore?q=BJC&geo=US)
- `EXPLORE (q = BJC, geo = US)`
- ![explorar, llamada: (BJC) ubicación geográfica: (Estados Unidos)](../../../img/6-computers/explore-api-example.es.png)

La única diferencia está en que la URL muestra dónde encontrar el procedimiento en Internet.
::::
:::::
::::::

## Laboratorio 5: Derechos de autor

{anchor}`vocab-21`

:::{vocab}
[**Laboratorio 5, página 2**](5-copyrights/2-fairuse.md#vocab-1): **Creative Commons**

{ap-standard}`IOC-1.F.5`

- **Creative Commons** es una familia específica de licencias de derechos de autor que permiten que otros usen y compartan tu trabajo o tal vez incluso lo vendan o lo revisen.
:::

{anchor}`vocab-22`

:::::{vocab}
[**Laboratorio 5, página 2**](5-copyrights/2-fairuse.md#vocab-2): **Software libre**, **código abierto** y **acceso abierto**

{ap-standard}`IOC-1.F.5`

Se utilizan ideas similares a Creative Commons para diferentes tipos de material:

- **Software libre** (*free sofware*) significa software que cualquier persona puede copiar, usar, modificar y redistribuir, incluso comercialmente, siempre que cualquier modificación se haga bajo la misma licencia.

  ::::{endnote}
  ![Leer más](../../../img/icons/read-more.es.png) ¿El "siempre que" no lo hace no libre?

  :::{dropdown} ¿El "siempre que" no lo hace no libre?
  El motivo de esa restricción es evitar que otras personas conviertan una versión modificada del software en software no libre con licencias restrictivas. Eso es lo único que no puedes hacer: hacerlo no libre.
  :::
  ::::

- Software de **código abierto** (*open source*) es un término más general que significa que haces disponible a todos el código de fuente (legible por humanos). Todavía puedes restringir cómo pueden usar el programa las personas.

  ::::{endnote}
  ![Leer más](../../../img/icons/read-more.es.png) ¿Por qué hacerlo disponible si la gente no puede usarlo?

  :::{dropdown} ¿Por qué hacerlo disponible si la gente no puede usarlo?
  Un motivo es la seguridad del software, para que las personas puedan comprobar que el software no proporciona su contraseña u otros datos y, por lo tanto, puedan confiar en el codigo. (Una razón por la que muchas personas no confían en las máquinas de votación computarizadas es que sus fabricantes mantienen su código en secreto). Otra razón para el código abierto es que quisieras que otras personas contribuyan con mejores ajustes para el software propietario (conocido en inglés como "*propietary software*").
  :::
  ::::

- **Acceso abierto** (*open access*) en informes de investigación académica, quiere decir que están disponibles para su descarga gratuita, en lugar de requerir el permiso del editor de una revista.
:::::
