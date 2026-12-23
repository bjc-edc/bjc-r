# Construir un tablero de “tres en línea”

:::{learn}
**En este proyecto**, desarrollarás un programa que juegue al tres en línea tan bien como tú.

**En esta primera página**, usarás *clones* para mostrar un tablero de tres en línea y permite que dos jugadores humanos ingresen movimientos.

```{image} ../../../../img/3-lists/TTT1_img/Three States of TTT.png
:alt: "Tres estados de tres en línea: en progreso, victoria, empate"
:class: indent
:width: 550px
```
:::

El proyecto se distribuye en unidades diferentes porque hay mucho que hacer y porque algunos pasos requieren técnicas que aún no has aprendido. En *esta* página, aprenderás sobre la *clonación* de un objeto (es como copiarlo, pero mejor). En el futuro, extenderás el proyecto para detectar victorias y empates y, en última instancia, para permitir que la computadora sea uno de los jugadores.

Un enfoque para construir este juego es usar *múltiples objetos*; cada cuadrado del tablero es un objeto separado. Cada objeto sabe dónde está en el tablero y, una vez posicionados, los objetos nunca se mueven. El jugador hace clic en uno de los nueve cuadrados y ese objeto cambia su disfraz para mostrar el movimiento.

:::{for-you-to-do}
1. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/3-lists/U3L1-TicTacToe.xml)

2. El primer objeto ya está configurado. Tiene tres disfraces: Vacío, X y O. Haz clic ![siguiente disfraz](../../../../img/blocks/next-costume.es.png) varias veces para verlos todos.

   ```{image} ../../../../img/3-lists/TTT1_img/Costumes.png
   :alt: "Disfraces de cuadrado: vacío, X y O"
   :class: indent noshadow
   :height: 100px
   ```
:::

Utilizarás clones para crear el tablero 3×3 de tres en línea.{anchor}`clones`

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Clon**

Un **clon** (*clone*) es una copia de un objeto que *comparte información* con su objeto padre (el objeto original). Por ejemplo, los clones tienen copias de cualquier secuencia de comandos del padre, y si se cambia la secuencia de comandos del padre, entonces las secuencias de comandos de los clones también cambian. Sin embargo, los cambios que realiza en un clon *no* se comparten con el padre, por lo que puede hacer cosas como mover cada clon a una posición diferente.
:::

Los clones comienzan con la misma posición, disfraces y guiones de sus padres. Pero los clones hechos por un programa...

- *No* aparecen en el corral de objetos.
- Son *temporales*. Al hacer clic en el botón de detener o en la bandera verde, se eliminarán todos los clones temporales del proyecto.

(También puede haber clones permanentes, que se crean de manera diferente, pero no se usan en este proyecto).

:::{endnote}
En este proyecto, necesitarás *nueve* clones, uno para cada cuadrado del tablero de tres en línea. Entonces, necesitarías algo como:

```{image} ../../../../img/2-complexity/9-copies.es.png
:alt: "repetir (9){crear un clon de (mí mismo)}"
:class: indent
```

El código real que escribas será un poco más que esto, pero esta es la idea central. Necesitarás hacer nueve clones y ocultar al padre. Esto te permitirá controlar los cuadrados de la cuadrícula con bloques como:

```{image} ../../../../img/blocks/when-i-start-as-clone.es.png
:alt: "Cuando comienzo como clon"
:class: indent
```
:::

:::::{for-you-to-do}
3. Antes de hacer clic en cualquier otra cosa, lee este guion de demostración con tu compañero. Discutan lo que sucederá cuando hagas clic en el objeto.

   :::{sidenote}
   Este guion te ayudará a aprender acerca de los clones, pero no será parte de tu proyecto final.
   :::

4. Luego haz clic en el objeto en el escenario y compara lo que sucede con lo que esperabas.

   :::{div}
   :class: narrower

   - Observa que el objeto principal (no el clon) se mueve a la nueva posición aleatoria después de clonarse. Vuelve a mirar el código; ¿Por qué esto tiene sentido?
   - Ten en cuenta que *tanto* los clones como el padre *son objetos*. Se puede hacer clic en ambos (pruébalo) y arrastrar (pruébalo también). Esto es diferente del efecto del bloque de lápiz `sellar`, que solo deja una imagen del objeto en el escenario.
   - El bloque `crear un clon` toma una entrada porque puede copiar *cualquier* objeto. En este proyecto, solo hay un objeto al principio, por lo que tus opciones son {var}`mí mismo` o {var}`cuadrado` (el nombre del objeto), que en este caso significa lo mismo.
   :::

5. Prepárate para crear tu proyecto:

   1. Elimina el guion de demostración `cuando me hagan clic` del ejercicio 3.

   2. Conecta el bloque `cuando se pulse` <span style="color:green">⚑</span> hacia la parte inferior del área de guiones con el guion justo debajo.

      ```{image} ../../../../img/3-lists/TTT1_img/make-board-script.es.png
      :alt: "hacerTablero, asignar a (¿turno de X?) el valor de (verdadero) [Comentario: X juega primero.]"
      :class: indent
      ```

   3. Lee ese guion y observa...

      ::::{div}
      :class: narrower

      - El bloque `hacerTablero` está vacío. Lo escribirás en el siguiente problema.

      - La variable {var}`¿Turno de X?` será `verdadero` cuando sea el turno de X o `falso` cuando sea el turno de O.

        :::{endnote}
        Al alternar entre dos valores, es conveniente usar valores booleanos porque puedes usar `no` para cambiar entre ellos y puedes usar `si` para *probar* la variable. (Recuerde que `si` requiere una entrada `verdadero`/`falso`).

        ```{image} ../../../../img/3-lists/TTT1_img/setXsturn.es.png
        :alt: "asignar a (¿turno de X?) el valor de (no (¿turno de X?))"
        :class: indent
        ```

        ```{image} ../../../../img/2-complexity/if-x-turn.es.png
        :alt: "si (¿turno de X?){}"
        :class: indent
        ```
        :::
      ::::

6. Edita el bloque `hacerTablero` para configurar nueve clones en tres filas de tres.

   ```{image} ../../../../img/3-lists/TTT1_img/Row1.png
   :alt: "Una fila de cuadrados"
   :class: indent
   :height: 100px
   ```

   <img src="../../../../img/3-lists/TTT1_img/Row2.png" alt="Dos filas de cuadrados" height="100"> <img src="../../../../img/3-lists/TTT1_img/Row3.png" alt="Tres filas de cuadrados" height="100">

   ::::{div}
   :class: narrower

   Consejos:

   - Todos los disfraces miden 50 pasos de alto y 50 pasos de ancho.

   - Asegúrate que los clones comiencen con el disfraz cuadrado vacío.

   - Asegúrate `mostrar` el objeto original antes de clonarlo, para que los clones sean visibles. Después de clonar nueve veces para crear el tablero, `oculta` el objeto original para que no interfiera con el juego como un décimo cuadrado.

   - :::{dropdown} Haz clic si necesitas una pista adicional sobre `hacerTablero`.
     ```{image} ../../../../img/3-lists/TTT1_img/for-row-column.es.png
     :alt: "para (fila) = 1 a 3 {para (columna) = 1 a 3 {} }"
     :class: indent
     ```
     :::
   ::::

7. Ahora termina:

   1. Escribe un guion `cuando me hagan clic` que hará que cada clon use el disfraz adecuado cuando se haga clic: X u O dependiendo de quién sea el turno.

   2. Decide cómo debe comportarse un cuadrado cuando se hace clic en él mientras ya llevas puesto un disfraz de X u O.

   3. Haz que el objeto principal *no* se pueda arrastrar para que los cuadrados clonados no se muevan accidentalmente cuando el jugador haga clic.

      ```{image} ../../../../img/2-complexity/not-draggable.es.png
      :alt: "cuadrado con la casilla de arrastrable sin marcar"
      :class: indent
      ```

8. Juega uno o dos juegos de tres en línea con tu compañero y corrige cualquier error. Luego, piensa qué más te gustaría agregar al proyecto.

   :::{endnote}
   Puedes dejar comentarios en el archivo del proyecto para recordar cosas que quizás desees hacer más adelante.
   :::

   ![Guarda tu trabajo. Lo usarás más adelante.](../../../../img/icons/save-use-later.es.png)
:::::
