# Laboratorio 1: Jerarquía de abstracción computacional

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 3**](1-abstraction/03-software-languages.md#self-check-1)
:::

Este código es similar a un procedimiento de orden superior que has aprendido. ![Habla con tu compañero](../../../img/icons/talk-with-your-partner.es.png) Identifica el procedimiento que este código imita:

```{image} ../../../img/6-computers/hard-way.es.png
:alt: "variables de programa (resultado) (índice); fijar el parámetro (resultado) a (lista); fijar el parámetro (índice) a (0); repetir (longitud de (palabras)){incrementar (índice) en (1); añadir (unir (elemento (índice) de (palabras)) s) a (resultado)}; reportar (resultado)"
:class: indent
```

:::{endnote}
- Aprendiste acerca de `para cada` en [Unidad 2 Laboratorio 2: Comprobación de cada respuesta del cuestionario](../2-complexity/2-data-structures-art/3-traversing-list.md).
- Aprendiste acerca de `mantener` en [Unidad 2 Laboratorio 3: `Mantener` elementos de una lista](../2-complexity/3-predicates/5-keeping-list-items.md).
- Aprendiste acerca de `mapear` en [Unidad 3 Laboratorio 2: Transformar cada elemento de la lista](../3-lists/2-contact-list/5-mapping-over-list.md).
- Aprendiste acerca de `combinar` en [Unidad 2 Laboratorio 4: Más reporteros matemáticos](../2-complexity/4-making-computers-do-math/3-other-math-reporters.md).
:::

:::{choice} ![para cada (palabra) de (palabra) {reportar ((unir (palabra) (s)))}](../../../img/6-computers/for-each-s.es.png)
¿El programa original reporta una lista de palabras o reporta cada palabra por separado? ¿Qué haría esto?
:::

:::{choice} ![reportar (mantener los elementos donde (unir () (s)) de (palabras))](../../../img/6-computers/keep-s.es.png)
`Mantener` toma un predicado (una pregunta) como entrada y reporta una lista de los elementos que hacen que ese predicado sea verdadero.
:::

:::{choice} ![reportar (mapear (unir () (s)) sobre (palabras))](../../../img/6-computers/map-s.es.png)
¡Correcto!
:::

:::{choice} ![reportar (combinar los elementos de (unir () (s)) con (palabras))](../../../img/6-computers/combine-s.es.png)
:correct:

`Combinar` toma un predicado con dos espacios en blanco (como () + () o unir () ()) como entrada y reporta del resultado de combinar todos los elementos de la lista usando esa función (por ejemplo, sumándolos todos juntos o uniéndolos todos en una cadena de texto).
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 3**](1-abstraction/03-software-languages.md#self-check-2)
:::

¿Cuáles de las siguientes afirmaciones son correctas sobre un lenguaje de programación de bajo nivel en comparación con un lenguaje de programación de alto nivel?

:::{div}
:class: list-upper-roman

1. Los programas de lenguaje de bajo nivel son generalmente más difíciles de entender para las personas, que los programas escritos en un lenguaje de alto nivel.
2. Un lenguaje de bajo nivel proporciona a los programadores más abstracciones que un lenguaje de alto nivel.
3. Los programas de lenguaje de bajo nivel son generalmente más difíciles de depurar que los programas escritos en un lenguaje de alto nivel.
:::

:::{choice} I solamente.
I es verdadera, pero ¿es la única declaración verdadera?
:::

:::{choice} I y III solamente.
:correct:

Correcto. Ambas afirmaciones son correctas y lo contrario de II es cierto, ya que los lenguajes de alto nivel son más expresivos y capaces de crear abstracciones.
:::

:::{choice} II y III solamente.
Lo contrario de II es verdadera, ya que los lenguajes de alto nivel son más expresivos y capaces de crear abstracciones.
:::

:::{choice} I, II, y III.
Lo contrario de II es verdadera, ya que los lenguajes de alto nivel son más expresivos y capaces de crear abstracciones.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 3**](1-abstraction/03-software-languages.md#self-check-3)
:::

Un programa está escrito en un lenguaje de programación de alto nivel. Identifica la declaración correcta sobre el programa.

:::{choice} El programa también puede ser escrito en lenguaje de máquina usando código binario, pero entonces será menos fácil de entender por la personas.
:correct:

Correcto. Para los humanos, es muy difícil leer el código binario.
:::

:::{choice} El programa también puede ser escrito en lenguaje de máquina usando código binario, lo que disminuirá la posibilidad de errores.
Los errores probablemente aumentarán ya que es más difícil para los humanos darle sentido al código binario.
:::

:::{choice} El programa no puede ser escrito en código binario, ya que solo los datos pueden ser representados utilizando la notación binaria.
Todo el programa puede ser convertido en código binario. Dicho código es en realidad el único código que una máquina puede entender.
:::

:::{choice} Partes simples del programa pueden ser escritas en código binario, pero los elementos de control como los condicionales, los bucles deben ser expresados en un lenguaje de programación de alto nivel.
Todo el programa puede ser convertido en código binario. Dicho código es en realidad el único código que una máquina puede entender.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 9**](1-abstraction/09-digital-logic-gates.md#self-check-1)
:::

¿Cuál de las siguientes expresiones reporta `verdadero`?

:::{div}
:class: list-upper-roman

1. ![(verdadero y falso) y (no (verdadero y falso))](../../../img/6-computers/boolean-quiz-a.es.png)
2. ![(no (verdadero o falso)) o (verdadero o falso)](../../../img/6-computers/boolean-quiz-b.es.png)
:::

:::{choice} I solamente
Primero evalúa cada parte por separado y luego determina qué reporta el bloque más externo de cada expresión. En la expresión I: ¿Qué reporta?`(verdadero) y (falso)`. ¿Qué reporta? `no((verdadero) y (falso))`. En la expresión II: ¿Qué reporta? `(verdadero) o (falso)`. ¿Qué reporta? `no((verdadero) o (falso))`.
:::

:::{choice} II solamente
:correct:

Correcto!
:::

:::{choice} I y II
Echa otro vistazo a la expresión I. ¿Qué reporta `no((verdadero) y (falso))` (a la derecha) al bloque `y` externo?
:::

:::{choice} Ni I ni II
TEcha otro vistazo a la expresión II. ¿Qué reporta `(verdadero) y (falso)` (a la derecha) al bloque `o` externo?
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 9**](1-abstraction/09-digital-logic-gates.md#self-check-2)
:::

¿Cuál de los siguientes circuitos lógicos reportará? ¿`verdadero`? (T representa `Verdadero` y F representa `falso`.)

:::{sidenote}
Este problema es probablemente *más difícil* que algo que verás en el examen, así que si puedes con este, ¡lo estás haciendo muy bien!
:::

:::{div}
:class: bjc-table

<table>
<tr><td><ol start="1"> <li><img src="../../../img/6-computers/logic-gates-quiz-b.es.png" alt="diagrama de compuerta lógica de (no ((T y F)) o (T y F))" class="noshadow"></li> </ol></td><td><ol start="2"> <li><img src="../../../img/6-computers/logic-gates-quiz-a.es.png" alt="diagrama de compuerta lógica de ((T o F) y (no (T o F)))" class="noshadow"></li> </ol></td></tr>
</table>
:::

:::{choice} I solamente
:correct:

¡Correcto!
:::

:::{choice} II solamente
Intenta construir ambos diagramas en Snap! de manera similar a las imágenes de la pregunta 1 anterior.
:::

:::{choice} I y II
Echa otro vistazo al diagrama II. ¿Qué señal envía el lado derecho a la compuerta Y?
:::

:::{choice} Ni I ni II
Echa otro vistazo al diagrama I. ¿Qué señal envía el lado izquierdo a la puerta O?
:::
::::

## Laboratorio 2: Historia e impacto de las computadoras

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 2, página 2**](2-history-impact/2-moore.md#self-check-1)
:::

Como Gordon Moore observó en 1965, los datos muestran que las velocidades de procesamiento por computadora se duplican aproximadamente cada dos años. Las empresas de tecnología utilizan esta observación, ahora conocida como "Ley de Moore", en su planificación. De lo siguiente, identifica cuál describe mejor cómo las empresas de tecnología pueden utilizar la Ley de Moore en la planificación.

:::{choice} Pueden esperar duplicar sus ganancias cada dos años.
No es posible predecir tal cosa usando la Ley de Moore.
:::

:::{choice} Pueden anticipar las fechas precisas en que estarán disponibles los últimos avances informáticos y, por lo tanto, planificar con precisión sus productos con anticipación.
No es posible predecir tal cosa usando la Ley de Moore.
:::

:::{choice} Pueden basar sus objetivos de Investigación y Desarrollo en las velocidades de procesamiento futuras esperadas.
:correct:

Correcto.
:::

:::{choice} Pueden esperar que sus costos se dupliquen con cada aumento en la velocidad del procesador.
No es posible predecir tal cosa usando la Ley de Moore.
:::
::::
