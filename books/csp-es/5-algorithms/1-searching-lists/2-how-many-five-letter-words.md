# ¿Cuántas palabras de cinco letras hay?

:::{learn}
**En esta página**, verás cuánto tiempo se tarda en ejecutar un algoritmo de&nbsp; *búsqueda lineal*.
:::

En la [Unidad 2 Laboratorio 3 Página 6: Resolver un crucigrama](../../2-complexity/3-predicates/6-solving-word-puzzle.md), construiste un bloque <img src="../../../../img/5-algorithms/does-word-have-number-letters.es.png" alt="¿la palabra () tiene () letras?" class="nopadtb"> y lo utilizaste con `mantener` para encontrar palabras de una longitud específica en una lista de palabras. Pero, **¿cuánto tiempo toma un proceso como este?**

::::{for-you-to-do}
1. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/5-algorithms/U5L1-Spell-Checker.es.xml)

   :::{endnote}
   Este proyecto provee las variables {var}`1,000 palabras`, {var}`10,000 palabras` y {var}`100,000 palabras` (cada una de ellas con una lista de palabras) y una copia del predicado `¿la palabra () tiene () letras?`
   :::

2. ¿Cuántas palabras de cinco letras hay en una lista de {var}`10,000 palabras`?

3. Utiliza el bloque ![tiempo de ejecución computacional de (ranura de entrada)](../../../../img/5-algorithms/computation-time-of.es.png) proporcionado en este proyecto para determinar cuánto tiempo le lleva a la computadora responder a esa pregunta.
::::

El bloque `tiempo de ejecución computacional` toma cualquier reportero (con sus entradas completas), computa el resultado, pero lo ignora, y en su lugar reporta *el tiempo que tomó* hacer el cálculo (en milisegundos).

```{image} ../../../../img/5-algorithms/computation-time-reporting.es.png
:alt: "Tiempo de ejecución computacional de (números de (1) a (1000)) reporta 27"
:class: indent
```

En este ejemplo, tomó 27 milisegundos calcular la lista de números enteros del 1 al 1000. (El reporte que verás dependerá de la velocidad de tu computadora y de los programas que se ejecuten en él.)

Puedes ver dentro del bloque `tiempo de ejecución computacional` para ver cómo funciona.

:::{for-you-to-do}
4. Haz clic en el bloque `tiempo de ejecución computacional` que utilizaste en la pregunta anterior tres veces más y nota el rango de respuestas. No son exactamente iguales debido a otras cosas que el ordenador está haciendo al mismo tiempo, por lo que siempre debes tomar cualquier resultado que te dé como&nbsp; *aproximado*.
5. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)¿Cuánto tiempo crees que se tardará en contar palabras de cinco letras si la lista tuviera 100,000 palabras?
6. Utiliza `tiempo de ejecución computacional` para comprobarlo usando la lista de {var}`100,000 palabras`.
:::

La búsqueda de todas las palabras de cinco letras en una lista de palabras específica es una *instancia* de un problema más general: la búsqueda de todas las palabras de una longitud determinada.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Problema** vs. **instancia de un problema**

{ap-standard}`AAP-4.A.1`

- Un **problema** (*problem*) es una descripción general de una tarea que puede (o no) ser resuelta algorítmicamente.
- La **instancia de un problema** (*instance of a problem*) es el caso de un problema, con entradas específicas.
:::

:::{for-you-to-do}
7. Supongamos que en lugar de eso contamos las palabras de *siete* letras. Esto tomará: <img src="../../../../img/icons/write-out-thoughts.es.png" alt="Escribe tus ideas" class="imageRight">

   1. Más tiempo ya que siete letras son más que cinco.
   2. Menos tiempo porque hay menos palabras de siete letras que de cinco.
   3. El mismo tiempo porque no es la longitud de la palabra lo que importa; es el tamaño del diccionario.

8. Experimenta para averiguarlo con seguridad.
:::

La única manera de responder a este problema es revisando cada una de las palabras del diccionario. Por lo tanto, si hay &nbsp;**diez veces más** palabras en el diccionario, tomará **diez veces más tiempo** revisarlas todas.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Tiempo lineal** vs. **búsqueda lineal**

- Un algoritmo toma **tiempo lineal** (*linear time*) si al multiplicar el tamaño de la entrada por diez se multiplica el tiempo requerido por diez.

  ```{image} ../../../../img/5-algorithms/size-vs-time.es.png
  :alt: "gráfico de tamaño contra tiempo mostrando una línea recta a través del origen y un punto situado arriba a la derecha, con coordenadas marcadas para x=10,000 y x=100,000"
  :class: indent noshadow
  :height: 300px
  ```

- {ap-standard}`AAP-2.O.5`

  Un algoritmo de **búsqueda lineal** (*linear search*) o **búsqueda secuencial** (*sequential search*) revisa en orden cada elemento de una lista, un proceso que toma *tiempo lineal*.
:::
