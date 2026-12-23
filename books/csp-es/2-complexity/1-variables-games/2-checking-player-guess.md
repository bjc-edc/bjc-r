# Comprobar la respuesta del jugador

:::{learn}
**En esta página**, vas a continuar desarrollando un juego para adivinar un número. Recibiremos los intentos del jugador hasta que adivine la respuesta correcta.
:::

Necesitaremos que la computadora pida a los jugadores que adivinen una y otra vez hasta que acierten. Para hacer eso, usa el bloque <img src="../../../../img/2-complexity/repeat-until.es.png" alt="repetir hasta que" class="nopadtb">. `Repetir hasta que` es un *bucle* (al igual que `repetir`, `para siempre` y `para`) pero también un *condicional* (como `si` y `si / sino`). Se repite hasta que se cumple una determinada condición. Para este programa, el código debe repetirse hasta que la respuesta del jugador sea igual al número secreto.

:::{endnote}
Aprendiste sobre bucles en [Unidad 1 Laboratorio 3 Página 6: Iterar con un contador](../../1-introduction/3-drawing/6-the-for-block.md).

Has visto condicionales en [Unidad 1 Laboratorio 2 Página 5: Agregar variedad a `Chisme`](../../1-introduction/2-gossip-and-greet/5-if-else.md) y [Unidad 1 Laboratorio 5 Página 2: Seguir al líder](../../1-introduction/5-follow-the-leader/2-sprite-interaction.md).
:::

::::{for-you-to-do}
```{image} ../../../../img/icons/pair-programming-swap.es.png
:alt: "Intercambio de pareja"
:class: imageRight
```

1. Usa `repetir hasta que` para preguntarle al jugador (<img src="../../../../img/blocks/ask-empty-full-size.es.png" alt="preguntar () y esperar" class="nopadtb">) que adivine el número secreto hasta que su ![respuesta](../../../../img/blocks/answer-full-size.es.png) sea igual al {var}`número secreto`.

   :::{endnote}
   - Arrastra la variable {var}`número secreto` fuera del bloque `variables de programa` para usarla.
   - Los bloques `preguntar` y `respuesta` van juntos. Si usas `preguntar` para hacer una pregunta, la respuesta del usuario será reportada por `respuesta`.
   :::
::::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

::::{div}
:class: pseudop

El código ![preguntar (¿Por qué la gallina cruzó la calle?) y esperar; asignar a (respuesta de usuario) el valor (respuesta)](../../../../img/2-complexity/chicken-script.es.png) se escribiría como

:::{div}
:class: pre-container

`DISPLAY ("¿Por qué la gallina cruzó la calle?") respuestaUsuario ← INPUT()`
:::

o ![un rectángulo blanco que contiene dos pequeños rectángulos blancos: El primero contiene la palabra 'DISPLAY' en mayúsculas seguido de un rectángulo pequeño blanco que contiene el texto '¿Por qué la gallina cruzó la calle?'. El segundo contiene el texto 'respuestaUsuario ← INPUT()'](../../../../img/2-complexity/chicken-script-blocktran.es.png).
::::

{ap-standard}`AAP-3.A.8, AAP-3.A.9`

:::{div}
:class: pseudop

Observa que el procedimiento `INPUT()` (Entrada) acepta el valor del usuario y devuelve ese valor de entrada, que luego se asigna a la variable `respuestaUsuario` con la `←` sintaxis. En Snap!, así es cómo `respuesta` acepta un valor del usuario y lo reporta, y ese reporte es a lo que la computadora `asigna` la variable {var}`respuesta del usuario`.
:::
:::::

:::{for-you-to-do}
{ap-standard}`AAP-2.B`

2. Después de que el jugador adivine el número secreto, haz que la computadora felicite al jugador.
3. **Prueba y depura.** Toma turnos para jugar y solucionen cualquier problema con el código antes de continuar.
:::

`Repetir hasta que` tome su decisión basándose en la salida de un bloque *predicado* hexagonal.

{anchor}`vocab-1`

:::::{vocab}
:size: full

\: **Predicado** y **valor booleano**

::::{sidenote}
:size: big

:::{dropdown} ![Leer más](../../../../img/icons/read-more-mini.png) ¿Cuál es el origen de la palabra *booleano*?
La palabra booleano se origina en el nombre de una persona, George Boole, que inventó la rama de las matemáticas que se ocupa de las operaciones booleanas (como `y`, `o`, y `no`).
:::
::::

Un **predicado** (*predicate*) es un reportero en forma de hexágono que hace una pregunta de verdadero/falso como estos ejemplos:

```{image} ../../../../img/2-complexity/8-gt-7-reporting-true.es.png
:alt: "8 > 7 reporta verdadero"
:class: indent
```

```{image} ../../../../img/2-complexity/6-gt-7-reporting-false.es.png
:alt: "6 > 7 reporta falso"
:class: indent
```

{ap-standard}`AAP-2.E.1`

Los predicados reportan un **valor booleano** (*Boolean value*) (ya sea ![verdadero](../../../../img/blocks/true.es.png) o ![falso](../../../../img/blocks/false.es.png)).
:::::

Los predicados caben en ranuras de entrada hexagonales de condicionales, como en ![bloque si](../../../../img/blocks/if-full-size.es.png) y ![repetir hasta](../../../../img/blocks/repeat-until.es.png). Los predicados ayudan a los condicionales a *decidir cuándo hacer algo*.

{anchor}`vocab-2`

:::::{vocab}
:size: full

\: **Condiciones** y **condicionales**

Los bloques `si`(*if*) y `si / sino` (*if-else*) se denominan **condicionales** porque controlan el código en función de una **condición** verdadera o falsa.

::::{endnote}
:::{dropdown} Haz clic para ver ejemplos de predicados que se usan dentro de condicionales.
[<img src="../../../../img/1-introduction/more-complicated-who-script.es.png" alt="más complicado quién { si (número al azar entre (1) y (4)) = (3) { reportar (unir (quién) (&#x27;, quién&#x27;) (hace) ( ) (quién) (,)) } sino { reportar (quién) } }" class="indent">](../../1-introduction/2-gossip-and-greet/5-if-else.md) [<img src="../../../../img/1-introduction/move-tiny-no-comment.es.png" alt="cuando se pulse bandera verde: repetir hasta que (tocando (líder)?) { apuntar en dirección (líder) mover (1) pasos }" class="indent">](../../1-introduction/5-follow-the-leader/2-sprite-interaction.md)
:::
::::
:::::

::::::{for-you-to-do}
4. {anchor}`self-check-1`

   ::::{self-check}
   ```{image} ../../../../img/2-complexity/mystery-function.es.png
   :alt: "función misteriosa (entrada): si (entrada < 5) (repetir hasta que (entrada = 5) ( decir (entrada) por (1) segs, asignar a (entrada) el valor (entrada + 1) ) reportar (terminado)"
   :class: imageRight
   ```

   ¿Qué entradas a `función misteriosa` reportarán "terminado"?

   :::{choice} Cualquier número entero
   :correct:

   ¡Correcto! No importa cuál sea el número de entrada (siempre y cuando sea un número entero), el bloque de reporte finalmente se ejecutará. (Esto no sucede necesariamente en todos los procedimientos, pero aquí sucederá).
   :::

   :::{choice} Solo números enteros mayores o iguales a 5
   Escribe algunos ejemplos de lo que sucede cuando la entrada es menor que 5. Por ejemplo, si la entrada es 3, el personaje dirá 3, la entrada cambiará a 4, el personaje dirá 4, la entrada cambiará a 5, el bucle `repetir hasta` se detendrá y la función reportará "terminado".
   :::

   :::{choice} Solo números enteros menores que 5
   El comando `reportar` no está dentro de `si`.
   :::

   :::{choice} Solo 5
   El bloque `repetir hasta` comprueba el valor de {var}`entrada` cada vez que pasa por el bucle, no solo su valor inicial.
   :::
   ::::

5. {anchor}`self-check-2`

   :::::{self-check}
   :::{todo}
   La retroalimentación no ha terminado porque me di cuenta de que BH podría oponerse a cambiar el valor de una variable de entrada... --MF, 3/1/19
   :::

   ```{image} ../../../../img/2-complexity/mystery-function.es.png
   :alt: "función misteriosa (entrada): si (entrada < 5) (repetir hasta que (entrada = 5) ( decir (entrada) por (1) segs, asignar a (entrada) el valor (entrada + 1) ) reportar (terminado)"
   :class: imageRight
   ```

   **¿Qué dirá el personaje** si ejecutas la misma función con la entrada 1?

   ::::{choice}
   :correct:

   ```{image} ../../../../img/2-complexity/say4.png
   :alt: "burbuja de texto con un '4'"
   :class: noshadow
   :height: 75px
   ```

   :::{feedback}
   Dice 4 al final, pero dice otras cosas antes de eso.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/2-complexity/say5.png
   :alt: "burbuja de texto con un '5'"
   :class: noshadow
   :height: 75px
   ```

   :::{feedback}
   ¿Cómo funciona `repetir hasta que`?
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/2-complexity/say1234.png
   :alt: "cuatro burbujas de texto con un '1', '2', '3' y '4'"
   :class: noshadow
   :height: 75px
   ```

   :::{feedback}
   ¡Correcto! El bloque `repetir hasta` ejecuta el código en su ranura de programa **hasta** {var}`entrada` = 5, luego la computadora salta al siguiente comando, `reporte (`{var}`terminado``)`, sin que el personaje diga nunca 5.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/2-complexity/say12345.png
   :alt: "cinco burbujas de texto con un '1', '2', '3', '4' y '5'"
   :class: noshadow
   :height: 75px
   ```

   :::{feedback}
   El bloque `repetir hasta` prueba el valor de {var}`entrada` **antes** de ejecutar el código en su ranura de programa.
   :::
   ::::
   :::::

6. {anchor}`self-check-3`

   ::::{self-check}
   :::{todo}
   La retroalimentación no ha terminado porque me di cuenta de que BH podría oponerse a cambiar el valor de una variable de entrada... --MF, 3/1/19
   :::

   ```{image} ../../../../img/2-complexity/mystery-function.es.png
   :alt: "función misteriosa (entrada): si (entrada < 5) (repetir hasta que (entrada = 5) ( decir (entrada) por (1) segs, asignar a (entrada) el valor (entrada + 1) ) reportar (terminado)"
   :class: imageRight
   ```

   **¿Qué sucederá** si ejecutas la misma función con la entrada 9?

   :::{choice} El personaje dirá 9 y el bloque reportará "terminado".
   ¿Qué hace el bloque `si` cuando la {var}`entrada` es 9?
   :::

   :::{choice} El personaje dirá 9, 8, 7, 6 y el bloque reportará "terminado".
   ¿Qué hace la instrucción `conjunto` al valor de {var}`entrada`?
   :::

   :::{choice} El personaje dirá 9, 10, 11, 12, 13,... y seguirá contando, y el bloque nunca reportará "terminado".
   Cuando la {var}`entrada` es 9, ¿se ejecutará el código dentro del comando `si`?
   :::

   :::{choice} El personaje no dirá nada y el bloque reportará "terminado".
   :correct:

   ¡Correcto! El código dentro del comando `si` no se ejecutará.
   :::
   ::::
::::::

::::{if-time}
7. Cuando la computadora felicite al jugador por adivinar correctamente, haz que la computadora diga el número. Por ejemplo, podría decir: "¡Lo has adivinado! Mi número secreto era el 7".

   :::{endnote}
   Usa `unir` para enlazar el texto "¡Lo has adivinado! Mi número secreto era" con el valor de la variable {var}`número secreto`.
   :::
::::
