# Unidad 5: Algoritmos y Simulaciones

## Laboratorio 1: Algoritmos de búsqueda y eficiencia

{anchor}`vocab-1`

:::{vocab}
[**Laboratorio 1, página 2**](1-searching-lists/2-how-many-five-letter-words.md#vocab-1): **Problema** vs. **instancia de un problema**

{ap-standard}`AAP-4.A.1`

- Un **problema** (*problem*) es una descripción general de una tarea que puede (o no) ser resuelta algorítmicamente.
- La **instancia de un problema** (*instance of a problem*) es el caso de un problema, con entradas específicas.
:::

{anchor}`vocab-2`

:::{vocab}
[**Laboratorio 1, página 2**](1-searching-lists/2-how-many-five-letter-words.md#vocab-2): **Tiempo lineal** vs. **búsqueda lineal**

- Un algoritmo toma **tiempo lineal** (*linear time*) si al multiplicar el tamaño de la entrada por diez se multiplica el tiempo requerido por diez.

  ```{image} ../../../img/5-algorithms/size-vs-time.es.png
  :alt: "gráfico de tamaño contra tiempo mostrando una línea recta a través del origen y un punto situado arriba a la derecha, con coordenadas marcadas para x=10,000 y x=100,000"
  :class: indent noshadow
  :height: 300px
  ```

- {ap-standard}`AAP-2.O.5`

  Un algoritmo de **búsqueda lineal** (*linear search*) o **búsqueda secuencial** (*sequential search*) revisa en orden cada elemento de una lista, un proceso que toma *tiempo lineal*.
:::

{anchor}`vocab-3`

::::{vocab}
[**Laboratorio 1, página 3**](1-searching-lists/3-spell-checker.md#vocab-1): **Búsqueda binaria**

{ap-standard}`AAP-2.P.1, AAP-2.P.2`

Un algoritmo de **búsqueda binaria** (*binary search*) comienza en medio de una lista *ordenada* y elimina repetidamente la mitad de la lista hasta que se encuentra el valor deseado o se han eliminado todos los elementos.

{ap-standard}`AAP-2.O.1`

:::{sidenote}
:size: big

Aprendiste acerca de lista transpuesta en&nbsp;[Unidad 2 Laboratorio 2 Página 3: Comprobación de cada respuesta del cuestionario](../2-complexity/2-data-structures-art/3-traversing-list.md).
:::

La búsqueda lineal hace un recorrido *completo* de la lista. La búsqueda binaria ahorra tiempo al hacer un recorrido *parcial* de la lista.
::::

{anchor}`vocab-4`

:::{vocab}
[**Laboratorio 1, página 4**](1-searching-lists/4-efficiency.md#vocab-1): **Eficiencia**

{ap-standard}`AAP-4.A.3`

La relación entre el tamaño de la entrada y el número de pasos requeridos para resolver un problema es la **eficiencia** (*efficiency*) del algoritmo utilizado para resolver el problema.
:::

{anchor}`vocab-5`

:::{vocab}
[**Laboratorio 1, página 5**](1-searching-lists/5-categorizing-algorithms.md#vocab-1): **Tiempo lineal**, **tiempo sublineal**, **tiempo constante** y **tiempo cuadrático**

- Un algoritmo toma **tiempo lineal** (*linear time*) el número de pasos es proporcional al tamaño de la entrada; doblando el tamaño de la entrada se dobla el tiempo requerido.
- Un algoritmo toma **tiempo sublineal** (*sublinear time*) si el tiempo aumenta más lentamente que el tamaño.
- Un algoritmo toma **tiempo constante** (*constant time*) si toma la misma cantidad de tiempo sin importar el tamaño de la entrada.
- Un algoritmo toma **tiempo cuadrático** (*quadratic time*) si el número de pasos es proporcional al *cuadrado* del tamaño de la entrada.
:::

{anchor}`vocab-6`

:::{vocab}
[**Laboratorio 1, página 5**](1-searching-lists/5-categorizing-algorithms.md#vocab-2): **Tiempo polinómico** y **tiempo exponencial**

- Un algoritmo toma **tiempo polinómico** si el número de pasos es menor o igual a una potencia del tamaño de la entrada, como la constante (*n*{sup}`0`), sublineal, lineal (*n*{sup}`1`), cuadrático (*n*{sup}`2`), o cúbico (*n*{sup}`3`).
- Un algoritmo toma **tiempo exponencial** si el número de pasos es menor o igual a una función como 2<sup>*n*</sup>, 10<sup>*n*</sup>, etc., que es mucho más lento que cualquier polinomio.
:::

{anchor}`vocab-7`

:::{vocab}
[**Laboratorio 1, página 6**](1-searching-lists/6-heuristics.md#vocab-1): **Problema de decisión** vs. **problema de optimización&nbsp;**

{ap-standard}`AAP-4.A.2`

- Un **problema de decisión** (*decision problem*) es un problema con una respuesta verdadera/falsa (por ejemplo, "¿es 5,825,496,221 un número primo?").
- Un **problema de optimización** (*optimization problem*) es uno con el objetivo de encontrar la mejor solución entre muchos (por ejemplo, "¿cuál es el mejor horario de la escuela para colocar a cada estudiante en la mayor cantidad posible de sus clases solicitadas?").
:::

{anchor}`vocab-8`

:::{vocab}
[**Laboratorio 1, página 6**](1-searching-lists/6-heuristics.md#vocab-2): **Problema resoluble** vs. **problema indecidible**

{ap-standard}`AAP-4.B.1, AAP-4.B.2, AAP-4.B.3`

Un problema **resoluble** (*decidable*) es un problema de decisión para el cual es posible escribir un algoritmo que dará una salida correcta para todas las entradas.

Un problema&nbsp;**indecidible** (*undecidable*) es lo opuesto.&nbsp; *No* es posible escribir un algoritmo que dará una salida correcta para todas las entradas—aunque podría ser posible para algunos de ellos.
:::

{anchor}`vocab-9`

:::{vocab}
[**Laboratorio 1, página 8**](1-searching-lists/8-sequential.md#vocab-1): **Computación secuencial** vs. **computación en paralelo**

{ap-standard}`CSN-2.A.1, CSN-2.A.2`

Esta sección cubre dos modelos de computación:

- En **computación secuencial** (*sequential computing*), las operaciones se realizan en orden de una en una.
- En **computación en paralelo** (*parallel computing*), el programa se divide en pasos más pequeños, algunos de los cuales se realizan al mismo tiempo. Las computadoras modernas tienen múltiples procesadores (2, 4, u 8) en una sola computadora, para que puedas hacer un procesamiento paralelo a pequeña escala en la máquina de tu escritorio.
:::

{anchor}`vocab-10`

:::{vocab}
[**Laboratorio 1, página 8**](1-searching-lists/8-sequential.md#vocab-2): **Computación distribuida**

{ap-standard}`CSN-2.A.3`

**Computación distribuida** (*distributed computing*) es una forma de computación paralela que utiliza múltiples computadoras (tal vez incluso se extienda por todo el mundo).
:::

{anchor}`vocab-11`

::::{vocab}
[**Laboratorio 1, página 8**](1-searching-lists/8-sequential.md#vocab-3): **Procesador**

Un **procesador** (*processor*) es una pieza de circuitos dentro de una computadora que procesa las instrucciones de los programas de computación.

:::{div}
:class: center

![CPU](../../../img/6-computers/Hardware_img/CPU_small.jpg)
:::

<span class="small">Créditos de la imagen: Wikipedia usuario Solipsist</span>
::::

{anchor}`vocab-12`

:::{vocab}
[**Laboratorio 1, página 8**](1-searching-lists/8-sequential.md#vocab-4): **Aceleración**

{ap-standard}`CSN-2.A.7`

Los programadores se refieren a la **aceleración** (*speedup*) de la solución paralela para describir cuántas veces más rápido se compara la solución paralela con la solución secuencial:\
$\text{aceleración} = \frac{\text{tiempo secuencial}}{\text{tiemo paralelo}}$
:::

## Laboratorio 2: Simulaciones

{anchor}`vocab-13`

:::{vocab}
[**Laboratorio 2, página 1**](2-simulation/1-intro-to-simulations.md#vocab-1): **Simulaciones**

{ap-standard}`AAP-3.F.1, AAP-3.F.2`

Las **simulaciones** (*simulations*) son representaciones por computadora de cosas o situaciones reales que varían con el tiempo. Una simulación es una abstracción diseñada para un propósito en particular.
:::

## Laboratorio 3: Transformar datos en información

{anchor}`vocab-14`

:::{vocab}
[**Laboratorio 3, página 1**](3-turning-data-information/1-health-data.md#vocab-1): **Datos** vs. **información**

{ap-standard}`DAT-2.A.1`

- Los **datos** (*data*) son los valores que los ordenadores reciben de varias fuentes, incluyendo la actividad humana, los sensores, etc.
- La **información** (*information*) son los patrones humanamente útiles extraídos de los datos.

{ap-standard}`DAT-2.A.2`

Los datos proporcionan oportunidades para identificar tendencias, establecer conexiones y abordar problemas. La información es el resultado del análisis de esos datos.
:::

{anchor}`vocab-15`

:::::{vocab}
[**Laboratorio 3, página 1**](3-turning-data-information/1-health-data.md#vocab-2): **Correlación**

Una **correlación** (*correlation*) es un tipo particular de información, es decir, una dependencia entre dos variables en una situación. Por ejemplo, en la primera imagen aquí, mientras una variable sube, la otra baja. También es una correlación cuando una variable sube o baja y la otra cambia de la misma manera.

::::{div}
:class: center

:::{div}
:class: center

![Un gráfico con un montón de puntos de datos, en el cual generalmente siguen una línea recta desde la parte superior izquierda hasta la parte inferior derecha](../../../img/5-algorithms/correlation-negative.png)

![Un gráfico con un montón de puntos de datos, en el cual generalmente siguen una línea recta desde la parte inferior izquierda hasta la parte superior derecha](../../../img/5-algorithms/correlation-positive.png)

![Un gráfico con un montón de puntos de datos dispersos por todas partes, sin seguir una línea](../../../img/5-algorithms/correlation-none.png)

correlación negativa

correlación positiva&nbsp;

no hay correlación
:::
::::
:::::

{anchor}`vocab-16`

:::{vocab}
[**Laboratorio 3, página 1**](3-turning-data-information/1-health-data.md#vocab-3): **Insight**

{ap-standard}`DAT-2.E.4`

**Insight** es una conclusión significativa extraída del análisis de la información.
:::

{anchor}`vocab-17`

:::{vocab}
[**Laboratorio 3, página 3**](3-turning-data-information/3-importing-data.md#vocab-1): **Registros**, **campos** y **columnas**

- Un **registro** (*record*) es una fila de un conjunto de datos (distinta de la primera fila, que contiene los títulos de las columnas). Un registro único puede ser los datos de un estudiante de su escuela, los datos de un terremoto que ocurrió, los datos de un hospital en los EE. UU., o los datos de un contacto en tu lista de contactos. En otras palabras, un registro es un segmento horizontal del conjunto de datos.
- Un **campo** (*field*) es un elemento de un registro en un conjunto de datos. Puede ser el tutor o maestro de una persona, la magnitud de un terremoto en Los Ángeles la semana pasada, el propietario de un hospital en Chicago, o el número de teléfono de una persona en tu lista de contactos.
- Una **columna** (*column*) es una lista que contiene los datos de un campo para todos los registros de un conjunto de datos. Una columna podría ser el profesor de un salón de clases para *cada* estudiante en tu escuela, la magnitud de *cada* terremoto en el conjunto de datos, el propietario de *cada* hospital en los EE. UU. o el número de teléfono de *cada* persona de tu lista de contactos. En otras palabras, una columna es un segmento vertical del conjunto de datos.

```{image} ../../../img/5-algorithms/cars-table-view-parts.gif
:alt: "Animación de tres fotogramas del reporte del conjunto de datos de automóviles presentado como una tabla con columnas y filas; en el primer fotograma, se destaca la cuarta fila de la tabla y se etiqueta como 'registro (fila)'; en el segundo fotograma, se destaca la tercera columna de la tabla y se etiqueta como 'columna'; en el tercer fotograma, se destaca la celda en la cuarta fila y tercera columna y se etiqueta como 'campo'"
:class: indent
:height: 300px
```
:::

{anchor}`vocab-18`

:::{vocab}
[**Laboratorio 3, página 3**](3-turning-data-information/3-importing-data.md#vocab-2): **Limpieza de datos**

{ap-standard}`DAT-2.C.4, DAT-2.E.2`

**Limpieza de datos** (*cleaning data*) es el proceso de hacer los datos uniformes *sin cambiar su significado* (como el reemplazo de abreviaturas, ortografía y mayúsculas por la palabra deseada o la conversión de millas a kilómetros). Los programadores pueden utilizar programas para filtrar y limpiar los datos digitales, obteniendo así una mayor visión y conocimiento.
:::

{anchor}`vocab-19`

:::{vocab}
[**Laboratorio 3, página 5**](3-turning-data-information/5-visualizing-data.md#vocab-1): **Clasificar los datos**

{ap-standard}`DAT-2.E.3 solamente clasificando`

**Clasificar los datos** (*classifying data*) es extraer grupos de datos con una característica en común.
:::

{anchor}`vocab-20`

:::{vocab}
[**Laboratorio 3, página 5**](3-turning-data-information/5-visualizing-data.md#vocab-2): **Modo**

El **modo** (*mode*) de un conjunto de datos es el valor que aparece con más frecuencia.
:::

{anchor}`vocab-21`

:::{vocab}
[**Laboratorio 3, página 6**](3-turning-data-information/6-metadata.md#vocab-1): **Metadatos**

{ap-standard}`DAT-2.B.1`

Los **metadatos** (*metadata*) son datos sobre datos. Por ejemplo, el dato puede ser una imagen, mientras que los metadatos pueden incluir la fecha de creación o el tamaño del archivo de la imagen.
:::

## Laboratorio 4: Problemas irresolubles e indecidibles

{anchor}`vocab-22`

:::{vocab}
[**Laboratorio 4, página 1**](4-unsolvable-undecidable/1-logical-inconsistency.md#vocab-1): **Prueba por contradicción**

Una **prueba por contradicción** (*proof by contradition*) es una prueba de dos pasos para saber si algo es falso que se realiza:

1. asumiendo que es verdad
2. mostrando cómo eso es imposible (que crea una contradicción)
:::

{anchor}`vocab-23`

:::{vocab}
[**Laboratorio 4, página 1**](4-unsolvable-undecidable/1-logical-inconsistency.md#vocab-2): **Declaración indecidible** vs. **declaración autocontradictoria**

Una declaración **indecidible** (*undecidable*) puede ser verdadera o falsa; no sabemos cuál.

Una declaración **autocontradictoria** (*self-contradictory*) no puede ser verdadera ni falsa.
:::

{anchor}`vocab-24`

:::{vocab}
[**Laboratorio 4, página 2**](4-unsolvable-undecidable/2-halting-problem.md#vocab-1): **Bucle infinito**, **problema irresoluble** y **problema indecidible**

Un **bucle infinito** (*infinite loop*) es una secuencia de instrucciones de computadora que se repite para siempre.

Un **problema irresoluble** (*unsolvable problem*) es aquel para el que nunca se puede escribir un algoritmo para encontrar la solución.

Un **problema indecidible** (*undecidable problem*) es aquel para el que nunca se puede escribir un algoritmo que siempre dé una *decisión verdadero/falso* correcta para cada valor de entrada. Los problemas indecidibles son una subcategoría de problemas irresolubles que incluyen solo problemas que deberían tener una respuesta sí/no (como: ¿mi código tiene un error?).
:::
