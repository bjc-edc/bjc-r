# Empezar un juego de adivinar números

:::{learn}
**En este laboratorio**, vas a usar *variables* locales y globales para almacenar información.

**En esta página**, vas a empezar a desarrollar un juego para adivinar un número que usa *variables locales* para llevar el registro del número secreto.
:::

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U2L1-AdivinarNumeros"</span>![Cree un nuevo proyecto llamado U2L1-AdivinarNumeros](../../../../img/icons/new-project-called.es.png)
   :::

2. Empieza a crear un nuevo bloque de comandos llamado `Juego de adivinar números` que contendrá el código del juego. Deja el Editor de bloques abierto.
::::

En un juego de adivinanzas, el jugador trata de adivinar el número secreto de la computadora. La computadora necesita una forma de almacenar el número secreto en una *variable* para poder compararlo con las conjeturas del jugador.

```{image} ../../../../img/2-complexity/script-variables-secret-number.es.png
:alt: "variables de programa (número secreto)"
:class: indent
```

{anchor}`vocab-1`

::::{vocab}
:size: full

\: **Variable**

{ap-standard}`AAP-1.A.1`

Una **variable** es como un cuadro que puede contener un valor a cada vez, como una palabra, un disfraz o una lista (que puede contener muchas cosas). Puedes mirar lo que hay dentro las veces que quieras.

:::{endnote}
En [Unidad 1 Laboratorio 2 Página 2: Hacer que los programas hablen](../../1-introduction/2-gossip-and-greet/2-gossip.md), aprendiste sobre *abstracción de procedimientos:* dar nombres a los programas colocándolos en nuevos bloques. Aquí, estamos comenzando a observar la *abstracción de datos*, dando nombres a números, texto, listas, etc. Cuando le das un nombre a algo, puedes referirte a él sin saber exactamente cuál es el valor.
:::
::::

:::::{for-you-to-do}
3. Crea una variable de programa llamada {var}`número secreto` para almacenar el número que el jugador intentará adivinar (instrucciones a continuación).

   ::::{div}
   :class: narrower

   **Crear una variable de programa**

   :::{div}
   :class: list-lower-alpha

   1. **Mueve un bloque de `variable de programa` al Área de programas.** Puedes encontrarlo en la paleta Variables.

      ```{image} ../../../../img/prog/scriptvar.es.png
      :alt: "variables de programas"
      :class: indent
      ```

   2. **Asigna un nombre a la variable** haciendo clic en la {var}`a` naranja al final y escribiendo el nombre que desees. Aquí, debería llamarse {var}`número secreto`.
   :::

   **Más tarde, usarás la variable de programas** arrastrándola fuera del bloque `variable de programa` (de la misma manera que arrastras una entrada) y colocándola donde la necesites en tu código.
   ::::

4. {ap-standard}`AAP-1.A, AAP-3.E`

   Usa <img src="../../../../img/blocks/set-empty.es.png" alt="establecer () a ()" class="nopadtb"> para establecer el valor inicial de {var}`número secreto` en un número aleatorio del 1 al 10. El menú `conjunto` le permite seleccionar qué variable establecer.

   :::{sidenote}
   :size: big

   La variable {var}`número secreto` está disponible en el bloque `asignar a` solo cuando se conecta en algún lugar después del bloque `variable de programa` .
   :::

   ```{image} ../../../../img/2-complexity/set-secret-number-menu.es.jpg
   :alt: "menú del bloque asignar a con número secreto seleccionado"
   :class: indent
   :height: 95px
   ```
:::::

{anchor}`exam-1`

::::{ap-exam}
:size: full

{ap-standard}`AAP-1.B.2`

:::{div}
:class: pseudop

![set (secret number) to (7)](../../../../img/2-complexity/set-secret-number-to-7.es.png) se escribiría como `númeroSecreto ← 7` o <img src="../../../../img/2-complexity/secret-number-assignment-blocktran.es.png" alt="un rectángulo blanco con el texto &#x27;númeroSecreto ← 7&#x27;" class="nopadtb">.
:::
::::

Las variables de programa son una especie de *variable local*; solo funcionan dentro del guion en el que se crean. Si arrastras una a un guion diferente, no funcionará. Ya has visto dos tipos de variables locales antes: entradas a bloques y contadores `para`.

::::{endnote}
:::{dropdown} Mostrar ejemplos que has visto antes.
Has creado variables como entradas a los bloques que creaste:

```{image} ../../../../img/2-complexity/input-variable-for-pinwheelbranches-commented.es.png
:alt: "definición del bloque para molinete y configuración de la entrada a la variable para molinete 'número de ramas'"
:class: indent noshadow
```

Has utilizado la variable de contador que te proporcionó el bloque `para`:

```{image} ../../../../img/2-complexity/local-variable-created-by-for-block-commented.es.png
:alt: "variable local creada por el bloque para"
:class: indent noshadow
```
:::
::::

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Variable local**

Una **variable local** se puede configurar o usar solo en el entorno en el que se define. Este término incluye entradas a procedimientos y variables creadas por el bloque `para` o `variables de programa`.
:::

:::{endnote}
En álgebra, a veces se usa una variable para algo cuyo valor aún no conoces, y el objetivo es averiguar su valor. En programación, *tú decides* los valores de las variables.
:::

{ap-standard}`AAP-1.A.1`

:::{sidenote}
Aprendiste sobre las variables de entrada en [Unidad 1 Laboratorio 3 Página 3: Bloques con entradas](../../1-introduction/3-drawing/3-blocks-with-inputs.md).
:::

:::{div}
:class: pseudop

Cuando asignas un valor a una variable, la variable contiene ese valor, no de dónde proviene. Por ejemplo, si {var}`manzanas` = 2 y ![asignar a (plátano) el valor (manzana)](../../../../img/2-complexity/set-bananas-to-apples.es.png), entonces {var}`plátano` mantendrá el valor 2 y no recordará que haya venido de {var}`manzana`. Esta es la razón por la que `a ← a * 2` significa algo. (Supongamos que {var}`a` = 8. Primero calcula el valor de `a * 2`, es decir, 16, y luego reemplaza el valor anterior de {var}`a` con 16). Hasta ahora, las únicas variables que has usado son variables de entrada, sin asignar nunca un valor a una entrada porque el valor lo da el código que lo llama. Pero una variable de programa no tendrá un valor hasta que le des uno con `conjuntos`.
:::

:::::{for-you-to-do}
{ap-standard}`AAP-1.B, AAP-1.B.3`

5. {anchor}`self-check-1`

   ::::{self-check}
   ¿Qué valor mostrará este código?

   :::{sidenote}
   Ejemplos como este son útiles para probar tu comprensión de la asignación a variables, aunque no usarías una secuencia de asignaciones como esta en un programa real.
   :::

   ```text
   a ← 3
   b ← a
   a ← 4
   DISPLAY(b)
   ```

   :::{choice} 3
   :correct:

   ¡Correcto! A la variable {var}`b` se le asigna el **valor** de la variable {var}`a` (que es 3 cuando se hace `b ← a`).
   :::

   :::{choice} 4
   La variable {var}`b` se le da el **valor** de la variable {var}`a` (que es 3 cuando `b ← a` está hecho); {var}`b` no recuerda que el 3 vino de {var}`a` es por eso que sigue igual cuando se cambia {var}`a`.
   :::

   :::{choice} a
   La variable {var}`b` se ha establecido en el **valor** de la variable {var}`a`, no en la letra "a" en sí.
   :::

   :::{choice} b
   El guion mostrará el **valor de la variable {var}`b`**, no la letra "b" en sí.
   :::
   ::::

   {anchor}`self-check-2`

   ::::{self-check}
   ¿Qué valor reportará este guion?

   ```{image} ../../../../img/2-complexity/variable-assignment-quizlet.es.png
   :alt: "asignar a m el valor de 9, asignar a k el valor de 5, asignar a m el valor de (m + 1), asignar a k el valor de (k - m), reportar k"
   :class: indent
   ```

   :::{choice} -5
   :correct:

   ¡Correcto!
   :::

   :::{choice} 3
   El valor de la variable {var}`m` siempre es mayor que el valor de la variable {var}`k` en este programa, entonces lo que se resta {var}`m` de {var}`k` dará un número negativo.
   :::

   :::{choice} -4
   El valor de la variable {var}`m` es 9 al principio, pero ha cambiado cuando se resta de {var}`k`.
   :::

   :::{choice} 5
   El último comando `conjunto` establece el valor de la variable {var}`k` en el valor {var}`k` – {var}`m`, no {var}`m` – {var}`k`.
   :::
   ::::
:::::
