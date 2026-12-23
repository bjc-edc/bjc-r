# Recordar movimientos y posibles victorias

:::{learn}
**En este laboratorio**, continuarás con tu [Proyecto "tres en línea"](../1-abstraction/5-building-tic-tac-toe.md) para hacer que el programa *analice* el tablero de juego para detectar victorias y empates.

**En esta página**, te prepararás permitiendo que el programa registre los movimientos que se realizan y enseñándole los grupos ganadores de tres casillas.
:::

Cuando escribiste Tres en línea por primera vez, era fácil detectar movimientos ilegales (moverse a un cuadrado que ya lleva un disfraz de X u O) porque cada objeto podía probar eso sin conocer el resto del tablero de juego. Pero para detectar victorias y empates, el programa necesita una forma de probar el estado del *tablero de juego completo*, no solo de una pieza individual. Por eso, usarás una *variable global*, ![tablero](../../../../img/5-algorithms/board.es.png), para rastrear si el cuadrado en cada posición está vacío o si contiene una X o una O.

:::{sidenote}
Aprendiste sobre **variables globales** en [Unidad 2 Laboratorio 1, Página 4: Mantener la puntuación con variables globales](../../2-complexity/1-variables-games/4-keeping-score.md).
:::

```{image} ../../../../img/3-lists/ttt-board-var.es.png
:alt: "imagen de: visualizador del tablero con la variable que muestra {O, O, X, 4, X, 6, X, 8, 9}; y el juego de tres en línea con X, X, O en la primera fila; vacío, X, fila del medio vacía; y X, vacío, fila inferior vacía"
:class: indent noshadow
```

:::{for-you-to-do}
1. Abre tu proyecto **U3L1-TresEnLínea** y guárdalo como **U3L3-TrenEnLínea** para que conserves la versión anterior cuando edites la nueva.
2. Haz una variable global llamada {var}`tablero` que, al comienzo del juego, contenga una lista con los números del 1 al 9.
:::

Cada objeto necesita conocer su propia posición en el tablero para que pueda usar el bloque `objeto de` para reemplazar esa posición con una X o una O. Entonces, crearás una *variable de objeto*, <img src="../../../../img/3-lists/position-number.es.png" alt="número de posición" class="nopadtb">, y cada clon tendrá su *propia versión* de esta variable.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Variable del objeto**

Una **variable del objeto** (*sprite variable*) es como una variable global en el sentido de que *no* pertenece a un *programa* en particular, pero sí pertenece a un *objeto en particular.*
:::

:::::{for-you-to-do}
3. :::{sidenote}
   Aprendiste sobre **inicialización de variables** en [Unidad 2, Laboratorio 1, Página 1: Desarrollo de un juego de adivinanzas numéricas con variables de programa](../../2-complexity/1-variables-games/1-number-guessing-game.md).
   :::

   Crea una variable de objeto {var}`número de posición`.

   :::{div}
   :class: narrower

   La forma de hacer una variable de objeto es similar a la forma de hacer variables globales:

   - Haz clic en <img src="../../../../img/1-introduction/make-a-variable.es.png" alt="botón para hacer una variable" class="nopadtb noshadow"> en la paleta Variables.
   - Luego, mientras escribes el nombre de la variable, selecciona "solo para este objeto" para convertirlo en una variable de objeto.

   ```{image} ../../../../img/3-lists/square-number-var.es.png
   :alt: "ventana de diálogo de nombre de la variable con la opción “solo para este objeto” seleccionada"
   :class: indent
   ```
   :::

4. A medida que creas los clones, establece el {var}`número de posición` de cada uno en el valor apropiado (1-9).

   ::::{endnote}
   :::{dropdown} Haz clic para obtener una sugerencia sobre cómo configurar el {var}`número de posición`.
   En el bucle que hace los clones, aumenta la variable del programa principal en uno para cada nuevo clon para que cada clon tenga un valor único.
   :::
   ::::

   :::{take-note}
   Asegúrate que el {var}`número de posición` del padre no termine siendo un número del 1 al 9 para que no entre en conflicto con un clon.
   :::

5. Cuando se haga clic en un cuadrado, reemplaza la entrada de ese cuadrado en la lista {var}`tablero` con X u O según corresponda.

6. Observa los valores almacenados en la variable {var}`tablero` mientras juegas un juego de tres en línea. Asegúrate que se actualiza como esperas y corrige cualquier error.
:::::

## Almacenamiento de todas las formas de ganar

Para programar una forma de detectar una victoria, debes determinar qué se considera una victoria. Almacenarás cada triple ganador posible como una lista de tres números de posición (un *triple*). Por ejemplo, este triple ganador podría representarse como <img src="../../../../img/3-lists/{3,5,7}.es.png" alt="lista{3, 5, 7}"> porque la victoria está en las posiciones 3, 5 y 7:

```{image} ../../../../img/3-lists/winning-combo-357.png
:alt: "victoria diagonal desde la esquina inferior izquierda hasta la esquina superior derecha"
:class: indent noshadow
```

:::{for-you-to-do}
7. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)

   1. ¿Cuántos triples ganadores son posibles?
   2. Anota cada uno de los triples ganadores posibles.
:::

*Podrías* verificar cada posible ganancia por separado:

```{image} ../../../../img/3-lists/silly-check-win.es.png
:alt: "¿hay una victoria? (Comentario: ¡No construyas esto! Solo léelo): si (¿hay una victoria en (1) (2) (3) ?) reportar (verdadero); si (¿hay una victoria en (4) (5) (6) ?) reportar (verdadero); ...; si (¿hay una victoria en (3) (5) (7) ?) reportar (verdadero); reportar (falso)"
:class: indent
```

Pero eso es demasiado código, especialmente porque tendrás que hacer algo muy similar más adelante, cuando la computadora juegue contra ti. En su lugar, crearás una lista para almacenar todos los posibles triples ganadores para que puedas compararla con el estado actual del juego almacenado por {var}`tablero`.

:::{for-you-to-do}
8. ```{image} ../../../../img/icons/save-mini.png
   :alt: "Guarda tu trabajo"
   :class: imageRight
   ```

   Crea un reportero que genere una lista de todos los posibles triples ganadores. Se verá parecido a lo siguiente:

   ```{image} ../../../../img/3-lists/winning-triples.es.png
   :alt: "bloque de posibles triples ganadores que muestra una lista con al menos dos listas dentro de él {1,2,3} y {2,5,8}"
   :class: indent
   ```

9. ![Guarda tu trabajo. Lo usarás más adelante.](../../../../img/icons/save-use-later.es.png)
:::
