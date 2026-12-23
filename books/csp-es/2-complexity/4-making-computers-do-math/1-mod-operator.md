# El operador `módulo`

:::{learn}
**En esta práctica de laboratorio**, programarás procedimientos para realizar procesos matemáticos.

**En esta página**, crearás un predicado para verificar si un número es divisible entre otro.
:::

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U2L4-BibliotecaMatemática"</span>![Comienza un nuevo proyecto llamado U2L4-BibliotecaMatemática](../../../../img/icons/new-project-called.es.png)
   :::

2. Experimenta con el bloque ![() mod ()](../../../../img/blocks/mod.es.png).

   :::{div}
   :class: list-lower-roman

   1. **Prueba varias entradas**.
   2. **Mantén el segundo número constante** y prueba varias entradas para el primer número.
   3. **Formula una hipótesis.** ¿Qué observas?
   :::
::::

:::{take-note}
El bloque `módulo` (también llamado "residuo") **reporta el resto** cuando la primera entrada se divide entre la segunda. Por ejemplo, ![(17) módulo (5)](../../../../img/1-introduction/17-mod-5.es.png) reporta 2 porque cuando 17 se divide entre 5, el resto es 2. Cuando un número divide a otro por igual, el resto es 0. Entonces, por ejemplo, ![(15) módulo (5)](../../../../img/1-introduction/15-mod-5.es.png) reporta 0.
:::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

::::{div}
:class: pseudop

:::{sidenote}
Los distintos lenguajes de programación tienen diferentes formas de manejar entradas negativas a la función módulo. Por lo tanto, no verás ningún uso de módulo con un número negativo en el examen.
:::

**El operador `módulo`** ("mod", en inglés): la expresion <img src="../../../../img/1-introduction/17-mod-5.es.png" alt="(17) módulo (5)" class="nopadtb"> se escribiría en inglés como `17 MOD 5` en el examen. Si ves una expresión con variables como entrada para `módulo`, tal como `a MOD b`, puedes asumir que {var}`a` es cero o positivo, y {var}`b` es estrictamente positivo (porque no se puede dividir por 0).
::::

{ap-standard}`AAP-2.B.5, AAP-2.C.1, AAP-2.C.2, AAP-2.C.3, AAP-2.C.4`

:::{div}
:class: pseudop

En el examen, puede ver estos cuatro operadores aritméticos: `+`, `-`, `*`, `/` (más, menos, multiplicar, dividir) así como `MOD`. Los operadores aritméticos son parte de la mayoría de los lenguajes de programación. (La mayoría de los lenguajes de texto utilizan `*` en lugar de `×` para la multiplicación porque`×` no está en la mayoría de los teclados, y porque se parece demasiado a la letra x.)
:::

{ap-standard}`AAP-2.L.2`

:::{div}
:class: pseudop

**Orden de operaciones:** En un lenguaje de bloques, la anidación de bloques determina el orden de las operaciones. Por ejemplo, en <img src="../../../../img/6-computers/3-times(5+4).png" alt="3 × (5 + 4)" class="nopadtb"> puedes *ver* que el bloque `+` es una entrada al bloque `×`, entonces la expresión significa 3×(5+4). De manera similar, <img src="../../../../img/6-computers/(3-times-5)+4.png" alt="(3 × 5) + 4" class="nopadtb"> significa (3×5)+4. En Snap!, es como si hubiera paréntesis alrededor de *todas* las operaciones. Pero en lenguajes de texto, puedes escribir `3 * 4 + 5` sin paréntesis, entonces ahí sí necesitas las reglas que aprendiste en la clase de matemáticas (multiplicación antes de la suma, etc.). El operador `módulo` es como la multiplicación y la división; ocurre *antes* de la suma y la resta. Así por ejemplo, `7 + 5 MOD 2 - 6` significa `7 + 1 - 6`, que es, por supuesto, 2.
:::
:::::

::::{for-you-to-do}
3. :::{sidenote}
   En una práctica de laboratorio posterior, puedes usar tu bloque `¿par?` para dibujar una [pared de ladrillos](../../3-lists/1-abstraction/4-brick-wall.md) porque las filas pares e impares son diferentes.

   ![Ejemplo de una pared de ladrillo](../../../../img/abstraction/new-brickwall/wall.png)
   :::

   Usa `módulo` para construir un <img src="../../../../img/2-complexity/divisible-by.es.png" alt="¿El número () es divisible por el () ?" class="nopadtb"> predicado que prueba la divisibilidad.

   ```{image} ../../../../img/2-complexity/15-divisible-by-3-reporting-true.es.png
   :alt: "¿El número (15) es divisible por el (3) ? reporta verdadero"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/15-divisible-by-6-reporting-false.es.png
   :alt: "¿El número(15) es divisible por el (6) ? reporta falso"
   :class: indent
   ```

4. Utiliza este predicado `¿divisible por?` para crear un predicado que pruebe si tu entrada es par (divisible entre 2).

   ```{image} ../../../../img/2-complexity/even--22-reporting-true.es.png
   :alt: "¿Es (-22) un número par? reporta verdadero"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/even-7-reporting-false.es.png
   :alt: "¿Es (7) un número par? reporta falso"
   :class: indent
   ```

5. ![Guarda tu trabajo](../../../../img/icons/save-now.es.png)
::::

:::{at-work}
:size: full

```{image} ../../../../img/atwork/Katherine_Johnson.jpg
:alt: "foto de Katherine Johnson"
:class: noshadow imageRight
:height: 200px
```

Katherine Johnson (1918-2020) fue una tecnóloga aeroespacial con un doctorado en Matemáticas que trabajó para la NASA calculando el movimiento de naves espaciales. Johnson, originalmente contratada como una computadora humana, verificó los cálculos de las computadoras digitales, ayudó a calcular la trayectoria del Apolo 11 (la primera vez que los humanos caminaron sobre la Luna), trabajó en planes para una misión a Marte y alentó a los estudiantes a seguir carreras en ciencia, tecnología, ingeniería y matemáticas.

[Video de la NASA en su memoria: "Katherie Johson: una heroína norteamericana"](https://www.youtube.com/watch?v=nKxgieXQ82w)
:::

{anchor}`exam-2`

:::::{ap-exam}
:size: full

{ap-standard}`AAP-2.H.2`

::::{sidenote}
:::{div}
:class: pseudop

Los procedimientos `mover()` y `girar_sentidoreloj()` no están integrados en el lenguaje del AP y por eso que se escriben en letras minúsculas al igual que otros procedimientos definidos por un programador.
:::
::::

::::{div}
:class: pseudop

La expresión condicional ![si (tamaño> 15) {repetir (4) {mover (tamaño) pasos, girar (90) grados}}](../../../../img/2-complexity/if-example-preview-fractal-art.es.png) se escribiría como

:::{div}
:class: pre-container

`IF(tamaño > 15) { REPEAT 4 TIMES { mover(tamaño) girar_sentidoreloj(90) } }`
:::

o ![IF(tamaño > 15) { REPEAT 4 TIMES { mover(tamaño) girar_sentidoreloj(90) } }](../../../../img/2-complexity/if-blocktran.es.png)
::::

Como en Snap!, si la condición `(`{var}`tamaño``) > 15` es `verdadero`, se ejecuta el código dentro de la instrucción `si`; pero si la condición es `falso`, el código no se ejecuta.
:::::

:::::{for-you-to-do}
6. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.L.2"

   Los algoritmos que tienen el mismo aspecto pueden tener resultados diferentes. El siguiente fragmento de código incompleto fue diseñado para probar si `número` es impar:

   ```text
   IF (MISSING CONDITION)
   {
     DISPLAY "Es impar".
   }
   ```

   ¿Cuál de los siguientes se puede usar en lugar de MISSING CONDITION?

   :::{choice} `número MOD 1 = 0`
   `MOD` devuelve el resto cuando la primera entrada se divide por la segunda. Si un número es par o impar depende de la divisibilidad por 2.
   :::

   :::{choice} `número MOD 1 = 1`
   `MOD` devuelve el resto cuando la primera entrada se divide entre la segunda. Si un número es par o impar depende de si es divisible entre 2.
   :::

   :::{choice} `número MOD 2 = 0`
   `número MOD 2` devuelve el resto cuando `número` se divide entre 2. Si el resto es cero, ¿el número es par o impar?
   :::

   :::{choice} `número MOD 2 = 1`
   :correct:

   ¡Correcto! `número MOD 2` devuelve el resto cuando `numero` se divide por 2. Si `número MOD 2` es 1, entonces el numero es impar.
   :::
   ::::

7. {anchor}`self-check-2`

   ::::{self-check}
   ¿Cuál es el valor de ![11 módulo (2 + 3)](../../../../img/2-complexity/11mod2+3.es.png)?

   :::{choice} 1
   :correct:

   ¡Correcto!
   :::

   :::{choice} 0.2
   El resto siempre solo puede ser números enteros.
   :::

   :::{choice} 2
   `Módulo` te da el resto, no el cociente.
   :::

   :::{choice} 2.2
   Es cierto que la división y el módulo tienen algunas similitudes, pero módulo te da solo el resto.
   :::
   ::::

8. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) ¿Es cierto que (12 MÓDULO 2) > (11 MÓDULO 2)? Explica tu razonamiento.
:::::

:::{if-time}
9. Crea un predicado que compruebe si tu entrada es un número entero. Puede que ![redondear ()](../../../../img/blocks/round-a-number.es.png) te resulte útil.

   ```{image} ../../../../img/2-complexity/integer-4(with-result-true).es.png
   :alt: "¿integer? (4) reporta verdadero"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/integer-4-point-1(with-result-false).es.png
   :alt: "¿integer? (4.1) reporta falso"
   :class: indent
   ```
:::

::::::{take-it-further}
Abre tu proyecto **U2L3-Puntos** y guárdalo de nuevo como **U2L4-PuntosTIF**. Recuerda cómo las imágenes están determinadas por las expresiónes booleanas utilizadas.

:::::{div}
:class: list-upper-alpha

1. Inventa expresiones booleanas para estas imágenes:

   :::{div}
   :class: horizontal

   1. ![El escenario es casi completamente de color naranja, excepto por cinco delgadas franjas verticales de color violeta espaciadas uniformemente.](../../../../img/2-complexity/x-div-100-mod-10.png)
   2. ![Un patrón de tablero de ajedrez de color naranja y violeta. Alrededor del eje x hay cinco cuadrados, con el violeta en los bordes izquierdo y derecho y en el centro. Alrededor del eje y, hay tres cuadrados completos y dos cuadrados parciales en los bordes; los cuadrados parciales y el cuadrado central son violetas y los dos cuadrados restantes son naranjas. Los dos colores alternan en toda el área como un tablero de ajedrez.](../../../../img/2-complexity/div-100-mod-2-x=y.png)
   3. ![Un patrón de tablero de ajedrez como en ii, excepto que en cada fila los cuadrados alternan dos naranjas y uno violeta. Por lo tanto, la fila superior (parcial) es naranja, violeta, naranja, naranja, violeta. La segunda fila es violeta, naranja, naranja, violeta, naranja. La fila del medio es naranja, naranja, violeta, naranja, naranja. La cuarta fila es naranja, violeta, naranja, naranja, violeta. Y la fila inferior (parcial) es violeta, naranja, naranja, violeta, naranja.](../../../../img/2-complexity/div-100-mod-3-x=y.png)
   4. ![Hay una manzana en el centro. Irradiando desde el centro hay 18 cuñas alternando en color naranja y violeta.](../../../../img/2-complexity/dir-div-20-mod-2.png)
   5. ![Hay una manzana en el centro. Detrás de la manzana hay un pequeño círculo naranja. Luego viene una pequeña banda circular violeta alrededor del círculo naranja. Luego una pequeña banda circular naranja, y así sucesivamente hacia afuera.](../../../../img/2-complexity/dist-div-20-mod-2.png)
   6. ![Tough Stuff](../../../../img/icons/tough-stuff-mini.png)![Imagina una línea recta que desciende desde una manzana en el centro del escenario. También imagine una espiral que comienza en el origen y se expande en sentido horario, a través de un poco del tercer cuadrante, luego el segundo cuadrante, y finalmente alcanza el borde derecho del escenario en el primer cuadrante. El área por encima y a la izquierda de la línea y la espiral es violeta; el área por debajo y a la derecha es naranja.](../../../../img/2-complexity/dist-gt-dir.png)
   :::

   ::::{endnote}
   :::{dropdown} Haz clic para obtener una pista.
   Algunos de estos incluyen expresiones de la forma![((redondear (() / 20)) módulo 2)](../../../../img/2-complexity/hint-script.es.png) con algo como ![ratón x](../../../../img/blocks/x-position.es.png) en la ranura de la entrada vacía, y tal vez diferentes números en lugar de 20 y 2.
   :::
   ::::
:::::
::::::
