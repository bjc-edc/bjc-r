# Dominio digital: Compuertas lógicas

:::{learn}
**En esta página**, revisarás tres operadores booleanos (`y`, `o` y `no`) y aprenderás cómo se relacionan con los circuitos electrónicos.
:::

En un circuito con miles de millones de transistores, o incluso miles de transistores, los diseñadores de hardware no pueden pensar en cada transistor individual. Del mismo modo que los programadores usan la abstracción, los arquitectos de hardware usan abstracciones, en las que un grupo de transistores y otros elementos del circuito se consideran una sola cosa. ¿Qué tipo de cosas? Básicamente hay dos tipos, uno para la memoria y otro para el cálculo.

::::{endnote}
:::{dropdown} Aprende más sobre la memoria.
La memoria está hecha de *flip-flops.* Un *flip-flop* es un circuito que tiene dos estados estables, encendido y apagado. Una señal de entrada puede indicarle que se encienda, apague o cambie su estado. Una vez que eso sucede, el *flip-flop* permanece en el nuevo estado hasta que recibe otra señal. Tiene una salida que refleja su estado: encendido si el *flip-flop*p está encendido, apagado si está apagado.
:::
::::

## Operadores booleanos

Los circuitos para hacer cálculos son más interesantes. Estos calculan *funciones,* al igual que los reporteros en Snap!. Dado que las computadoras hacen mucha aritmética, podrías pensar que los circuitos básicos de funciones serían la suma, la resta, la multiplicación y la división, pero ese no es el caso. Por supuesto, *hay* circuitos para hacer esas cosas, pero están hechos de *compuertas lógicas:* circuitos que calculan **funciones booleanas**: `y`, `o` y `no`.

La razón por la que las funciones booleanas se consideran más fundamentales es que sus entradas y salidas se pueden representar con un solo cable que entra o sale del circuito. Eso no es así en las funciones aritméticas. Si consideras que un voltaje en un cable significa 1, y ningún voltaje significa 0, entonces debes ver que un sumador tendrá *tres* posibles valores de salida, porque 1+1=2, que no es ni 0 ni 1. Por el contrario, si considera que un voltaje en un cable significa Verdadero y ningún voltaje significa Falso, entonces la salida de una función booleana de dos entradas solo puede ser Verdadero o Falso, por lo que solo se necesita un cable de salida.

Viste algunos ejemplos en [Unidad 2 Laboratorio 3: ¿Qué es un predicado?](../../2-complexity/3-predicates/1-what-is-predicate.md): `Y`, `O`, y `NO`:

```{image} ../../../../img/6-computers/logical-operators/and-TT-reporting.es.png
:alt: "(verdadero) y (verdadero) reporta verdadero"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/and-TF-reporting.es.png
:alt: "(verdadero) y (falso) reporta falso"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/and-FF-reporting.es.png
:alt: "(falso) y (falso) reporta falso"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/or-TT-reporting.es.png
:alt: "(verdadero) o (verdadero) reporta verdadero"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/or-TF-reporting.es.png
:alt: "(verdadero) o (falso) reporta verdadero"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/or-FF-reporting.es.png
:alt: "(falso) o (falso) reporta falso"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/not-T-reporting.es.png
:alt: "no (verdadero) reporta falso"
:class: indent
```

```{image} ../../../../img/6-computers/logical-operators/not-F-reporting.es.png
:alt: "no (falso) reporta verdadero"
:class: indent
```

:::::{endnote}
**Algunas otras formas de pensar sobre los operadores booleanos:** Es posible emular operaciones booleanas electrónicamente y estas operaciones a veces se representan como tablas de verdad (ya sea con verdadero/falso o unos/ceros).

- ::::{dropdown} Un circuito de emulación y tablas de verdad para `y`.
  Este circuito eléctrico muestra una forma simplificada de emular el operador booleano `y` electrónicamente. Los dos interruptores están en *serie*; si ambos interruptores están encendidos, la corriente fluye y la bombilla se enciende.

  :::{sidenote}
  Este símbolo en los diagramas de circuito representa una batería.\
  <img src="../../../../img/6-computers/LogicGates_img/Circuits/BatterySymbol.png" alt="Símbolo de batería en un circuito" height="75"> <img src="../../../../img/6-computers/LogicGates_img/Circuits/Battery.png" alt="Batería" height="75">
  :::

  ```{image} ../../../../img/6-computers/LogicGates_img/Animations/gif/AND_Animation.gif
  :alt: "Circuito eléctrico para Y: la animación muestra un solo bucle de cable que conecta una bombilla, una batería y dos interruptores en serie (uno tras otro). Cuando uno o ambos interruptores están abiertos, la luz está apagada, y cuando ambos interruptores están cerrados, la luz se enciende."
  :class: indent
  :width: 333px
  :height: 250px
  ```

  :::{sidenote}
  Estas dos tablas son idénticas. Uno solo muestra el mismo patrón con verdadero/falso y el otro con unos/ceros.
  :::

  :::{div}
  :class: bjc-table truth

  <table>
  <tr><th colspan="2" scope="colgroup">entradas</th><th scope="col">salida</th></tr>
  <tr><th scope="col">A</th><th scope="col">B</th><th scope="col">A <code>y</code> B</th></tr>
  <tr><td>Falso</td><td>Falso</td><td>Falso</td></tr>
  <tr><td>Falso</td><td>Verdadero</td><td>Falso</td></tr>
  <tr><td>Verdadero</td><td>Falso</td><td>Falso</td></tr>
  <tr><td>Verdadero</td><td>Verdadero</td><td>Verdadero</td></tr>
  </table>
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th colspan="2" scope="colgroup">entradas</th><th scope="col">salida</th></tr>
  <tr><th scope="col">A</th><th scope="col">B</th><th scope="col">A <code>y</code> B</th></tr>
  <tr><td>0</td><td>0</td><td>0</td></tr>
  <tr><td>0</td><td>1</td><td>0</td></tr>
  <tr><td>1</td><td>0</td><td>0</td></tr>
  <tr><td>1</td><td>1</td><td>1</td></tr>
  </table>
  :::
  ::::

- ::::{dropdown} Un circuito de emulación y tablas de verdad para `o`.
  Este circuito eléctrico muestra una forma simplificada de emular el operador booleano `o` electrónicamente. Los dos interruptores están en *paralelo*; Si cualquiera (o ambos) de los interruptores están encendidos, la corriente fluye y la bombilla se enciende.

  ```{image} ../../../../img/6-computers/LogicGates_img/Animations/gif/OR_Animation.gif
  :alt: "Circuito eléctrico para O: La animación muestra una batería que se conecta a dos interruptores en paralelo (uno encima del otro) mediante la bifurcación de un cable eléctrico y luego el cable que se bifurca y se conecta a una bombilla antes de volver a la batería. Cuando uno o ambos interruptores están cerrados, la luz está encendida, y cuando ambos interruptores están abiertos, la luz se apaga."
  :class: indent
  :width: 335px
  :height: 250px
  ```

  :::{sidenote}
  :size: big

  Al igual que con las tablas `y`, Estas dos tablas son idénticas, excepto en si usan verdadero/falso o unos/ceros.

  En el lenguaje ordinario, la palabra "o" puede tener dos significados ligeramente diferentes. *o inclusivo* significa "al menos uno de estos": si está lloviendo *o* hace mucho frío, necesitas tu abrigo. (Si llueve y hace frío, igual usarías el abrigo.) *o exclusivo* significa "esto o aquello, pero no ambos": Come tus verduras *o* no obtendrás ningún postre. (Te sentirías engañado si comieras las verduras y aún no recibieras el postre.) En computación (como en matemáticas) la palabra "o" por sí mismo siempre significa un o inclusivo, como puede ver en esta tabla de verdad. Si te refieres a "o exclusivo," tienes que decirlo
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th colspan="2" scope="colgroup">entradas</th><th scope="col">salida</th></tr>
  <tr><th scope="col">A</th><th scope="col">B</th><th scope="col">A <code>o</code> B</th></tr>
  <tr><td>Falso</td><td>Falso</td><td>Falso</td></tr>
  <tr><td>Falso</td><td>Verdadero</td><td>Verdadero</td></tr>
  <tr><td>Verdadero</td><td>Falso</td><td>Verdadero</td></tr>
  <tr><td>Verdadero</td><td>Verdadero</td><td>Verdadero</td></tr>
  </table>
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th colspan="2" scope="colgroup">entradas</th><th scope="col">salida</th></tr>
  <tr><th scope="col">A</th><th scope="col">B</th><th scope="col">A <code>o</code> B</th></tr>
  <tr><td>0</td><td>0</td><td>0</td></tr>
  <tr><td>0</td><td>1</td><td>1</td></tr>
  <tr><td>1</td><td>0</td><td>1</td></tr>
  <tr><td>1</td><td>1</td><td>1</td></tr>
  </table>
  :::
  ::::

- ::::{dropdown} Un circuito de emulación y tablas de verdad para `no`.
  Este circuito eléctrico muestra una forma simplificada de emular el operador booleano. `no` electrónicamente. Este interruptor es básicamente un *disyuntor*: si el interruptor está *encendido*, el flujo de corriente se interrumpe y la bombilla se apaga; Si el interruptor está apagado, la corriente fluye directamente a la bombilla y la bombilla se enciende.

  ```{image} ../../../../img/6-computers/LogicGates_img/Animations/gif/NOT_Animation2.gif
  :alt: "Circuito eléctrico para NO: la animación muestra un solo bucle de cable que conecta una batería a un disyuntor y una bombilla. Cuando el disyuntor está abierto, la luz está encendida y cuando el disyuntor está cerrado, la luz se apaga."
  :class: indent
  :width: 335px
  :height: 250px
  ```

  :::{sidenote}
  Al igual que con las otras tablas, estas son idénticas para verdadero/falso vs a unos/ceros.
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th scope="col">entrada</th><th scope="col">salida</th></tr>
  <tr><th scope="col">A</th><th scope="col"><code>no</code> A</th></tr>
  <tr><td>Falso</td><td>Verdadero</td></tr>
  <tr><td>Verdadero</td><td>Falso</td></tr>
  </table>
  :::

  :::{div}
  :class: bjc-table truth bordered

  <table>
  <tr><th scope="col">entrada</th><th scope="col">salida</th></tr>
  <tr><th scope="col">A</th><th scope="col"><code>no</code> A</th></tr>
  <tr><td>0</td><td>1</td></tr>
  <tr><td>1</td><td>0</td></tr>
  </table>
  :::
  ::::
:::::

## Compuertas lógicas

Dentro de una computadora, las operaciones booleanas se implementan en circuitos físicos utilizando compuertas lógicas. (Una sola compuerta implementa una de las funciones básicas `y`, `o` o `no`.) Los circuitos lógicos a menudo se representan con dibujos que ayudan a los ingenieros a ver cómo fluirá la información a través de un circuito. Por ejemplo, el siguiente diagrama de un circuito lógico con dos compuertas representa la expresión booleana ![A o (A y B)](<../../../../img/6-computers/(a)or((a)and(b))-booleans.es.png>). ¿Puedes ver cómo?

```{image} ../../../../img/6-computers/(a)or((a)and(b))-gate.es.png
:alt: "diagrama de compuerta lógica de (A o (A y B))"
:class: indent noshadow
```

:::{for-you-to-do}
1. ![Habla con un compañero](../../../../img/icons/talk-with-your-partner-mini.png) Mira el circuito lógico dibujado arriba. ¿Para qué valores de A y B la salida será `verdadero`?
:::

:::{take-note}
En la página anterior, aprendiste sobre tungsteno y estaño, y aquí estamos hablando de funciones booleanas. ¿En qué sentido es esto menos abstracto? **Desde el punto de vista del diseñador de chips, las compuertas lógicas son los bloques de construcción fundamentales de un circuito digital.** (La fabricación real de chips físicos se encuentra en un nivel aún más bajo de abstracción, en el dominio analógico).

```{image} ../../../../img/6-computers/hardware-abstraction.es.png
:alt: "diagrama de jerarquía de abstracción de computadora que muestra tres niveles de abstracción decreciente: dominio del software (que incluye aplicaciones, lenguajes de programación, bibliotecas y sistemas operativos), dominio digital (que incluye arquitectura, componentes, circuitos integrados y compuertas lógicas) y dominio analógico (que incluye transistores); hay una línea divisoria entre el dominio del software y el dominio digital etiquetada como 'barrera de abstracción del programa' y una línea divisoria entre el dominio digital y el dominio analógico etiquetada como 'barrera de abstracción digital'; hay una flecha vertical de doble cabeza a la derecha que indica que los elementos enumerados primero en la lista (y sus sublistas) tienen un 'alto nivel de abstracción' y aquellos más abajo en la lista tienen un 'bajo nivel de abstracción'"
:class: indent noshadow
```
:::

:::::{for-you-to-do}
2. Revisa `y`, `o`, y `no` con las siguientes preguntas, que son similares al tipo de preguntas que verás en el examen AP CSP.

   {anchor}`self-check-1`

   ::::{self-check}
   ¿Cuál de las siguientes expresiones reporta `verdadero`?

   :::{div}
   :class: list-upper-roman

   1. ![(verdadero y falso) y (no (verdadero y falso))](../../../../img/6-computers/boolean-quiz-a.es.png)
   2. ![(no (verdadero o falso)) o (verdadero o falso)](../../../../img/6-computers/boolean-quiz-b.es.png)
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

   {anchor}`self-check-2`

   ::::{self-check}
   ¿Cuál de los siguientes circuitos lógicos reportará? ¿`verdadero`? (T representa `Verdadero` y F representa `falso`.)

   :::{sidenote}
   Este problema es probablemente *más difícil* que algo que verás en el examen, así que si puedes con este, ¡lo estás haciendo muy bien!
   :::

   :::{div}
   :class: bjc-table

   <table>
   <tr><td><ol start="1"> <li><img src="../../../../img/6-computers/logic-gates-quiz-b.es.png" alt="diagrama de compuerta lógica de (no ((T y F)) o (T y F))" class="noshadow"></li> </ol></td><td><ol start="2"> <li><img src="../../../../img/6-computers/logic-gates-quiz-a.es.png" alt="diagrama de compuerta lógica de ((T o F) y (no (T o F)))" class="noshadow"></li> </ol></td></tr>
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
:::::

::::{endnote}
:::{dropdown} ¿Cómo dibujan los ingenieros las compuertas lógicas?
```{image} ../../../../img/6-computers/logic-gates-example-circuit.es.png
:alt: "diagrama de compuerta lógica de (no y) y (o)"
:class: imageRight
```

Los ingenieros generalmente dibujan compuertas lógicas horizontalmente y usan formas especiales que representan cada compuerta:

```{image} ../../../../img/6-computers/LogicGates_img/Gates/AND.es.png
:alt: "compuerta-Y"
:class: indent
:width: 151px
:height: 80px
```

```{image} ../../../../img/6-computers/LogicGates_img/Gates/OR.es.png
:alt: "compuerta-O"
:class: indent
:width: 156px
:height: 81px
```

```{image} ../../../../img/6-computers/LogicGates_img/Gates/NOT.es.png
:alt: "compuerta-NO"
:class: indent
:width: 126px
:height: 69px
```

Por ejemplo, los ingenieros dibujarían el circuito lógico que se muestra a la derecha de esta manera:

```{image} ../../../../img/6-computers/LogicGates_img/Circuits/notandandor.es.png
:alt: "Versión de puerta lógica de un ingeniero de (no y) y (o)"
:class: indent
:height: 250px
```

Haz una [búsqueda de imágenes de "diagramas de compuerta lógica"](https://www.google.com/search?q=diagramas+compuerta+logica&tbm=isch) para ver más ejemplos.
:::
::::
