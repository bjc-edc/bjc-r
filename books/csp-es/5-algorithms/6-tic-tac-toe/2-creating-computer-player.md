# Crear un jugador controlado por la computadora

:::{todo}
PG: Light changes. My experience with "explain" questions like #5 is that they tend to be "guess what I'm thinking" questions. A student who writes "there are more ways to win" is completely right, but the explanation won't clarify (convince) for a person who doesn't see why. A kid who says "Because people who go there win more" is also right....

MF: Project still needs to be wrapped up and updated online
:::

:::{learn}
**En esta página**, harás que la computadora juegue contra el jugador humano.
:::

Actualmente, el juego permite que dos jugadores humanos se turnen para jugar. Pero no necesitas una computadora para llevar el control de los movimientos de los dos jugadores. Queremos que el jugador humano se turne con un jugador controlado por la computadora que se mueva automáticamente. Para simplificar el proyecto, asumiremos que el jugador humano siempre se moverá primero (jugando X) y que la computadora está jugando O.

## Hacer que la computadora mueva de manera aleatoria

Por ahora, crearás un jugador controlado por la computadora que se mueva a posiciones aleatorias en el tablero. (No será un muy buen jugador, pero lo arreglarás cuando la estructura del código de la jugada de la computadora esté en su lugar.) Cuando el programa decide a dónde quiere ir, utilizarás `enviar mensaje` para enviar un mensaje para decir al clon el {var}`número de posición`correspondiente para registrar un movimiento. (Para el jugador humano, `cuando me hagan clic` sirve para este propósito, pero los movimientos de la computadora no son impulsados por el usuario al hacer clic en un cuadrado.)

:::{endnote}
Recuerda que los clones son copias temporales de un objeto. Los aprendiste en [Unidad 3 Laboratorio 1 Página 5: Construir un tablero de tres en línea](../../3-lists/1-abstraction/5-building-tic-tac-toe.md#clones).
:::

```{image} ../../../../img/blocks/broadcast.es.png
:alt: "enviar mensaje"
:class: indent
```

```{image} ../../../../img/blocks/when-i-receive.es.png
:alt: "cuando me llegue"
:class: indent
```

:::{sidenote}
Viste por primera vez `enviar mensaje` y `cuando me llegue` en [Unidad 1 Laboratorio 2 Página 2: Hacer que los programas hablen](../../1-introduction/2-gossip-and-greet/2-gossip.md).
:::

`Enviar mensaje` envía un mensaje a todos los objetos del proyecto. Cualquier programa que empiece con `cuando me llegue` y tenga un mensaje coincidente en la ranura de entrada se ejecutará.

Si seleccionas "cualquier mensaje" en el menú desplegable de `cuando me llegue` y haces clic el triángulo que apunta a la derecha, puede usar la variable `datos` para acceder al mensaje.

```{image} ../../../../img/blocks/when-i-receive-any-message.es.png
:alt: "cuando me llegue (cualquier mensaje) (datos)"
:class: indent
```

:::::{for-you-to-do}
1. Si aún no está abierto, abre tu proyecto U5-Tresenlinea.

2. Encuentra el programa que comienza con `cuando me hagan clic`. Ese programa maneja un movimiento del jugador humano. Ahora empieza un nuevo programa al lado de este:

   ```{image} ../../../../img/5-algorithms/when-receive.es.png
   :alt: "cuando me llegue (cualquier mensaje) (datos) { si ((datos) = (número de posición)) }"
   :class: indent
   ```

3. Crea una abstracción para contener todo dentro del enunciado `si` del programa `cuando me (hagan clic)` y úsalo en ambos programas.

   ```{image} ../../../../img/5-algorithms/when-clicked.es.png
   :alt: "cuando me (hagan clic) { si ((# de disfraz) = 1) { mover a este cuadrado } }"
   :class: indent
   ```

   ```{image} ../../../../img/5-algorithms/when-receive-move.es.png
   :alt: "cuando me llegue (cualquier mensaje) (datos) { si ((mensaje) = (número de posición)) { mover a este cuadrado } }"
   :class: indent
   ```

4. ::::{sidenote}
   :size: big

   :::{dropdown} ¿Cómo sé qué cuadrados están vacíos?
   Mira en {var}`tablero`.
   :::
   ::::

   Para depurar el programa `cuando me llegue`, edita el bloque `mover a este cuadrado`. Después de tu código para el turno del Jugador X, elige *temporalmente* un cuadrado aleatorio y usa `enviar mensaje` con ese número de cuadrado como mensaje. (Si tu programa `cuando me llegue` funciona, la computadora moverá al cuadrado correspondiente).

5. Toma turnos con tu compañero jugando tres en línea contra el jugador controlado por la computadora. Arregla cualquier error que encuentres.

:::{todo}
In the first move of the first time I tried this today, the computer played in the same space as I had just played, so I fixed that (knowing, as the curriculum designer that I don't really have to because of what comes next, but because the student won't know what's next), but then I noticed that when X wins, which it generally will against a random player, O then moves again--potentially even "winning" after me. So I tried to fix that, and after trying for a bit, I ended up deciding to stop and write about this potential time sink rather than sinking my own time into it. What to do? --MF, 9/6/18

Also: we have no note about removing the Player O code, which we might consider adding, and the orange box in #3 is too late; I'd already done copy and paste before I saw it. Our directions really inspire "just doing what it says without thinking" I'm not sure what to do about that... (BTW, should we have said that earlier? I can't find a good place because we build up the code slowly, but I wondered it.) --MF, 9/6/18
:::
:::::

## Asigna a la computadora una estrategia simple

En lugar de hacer que la computadora se mueva al azar, comenzarás a dar a la computadora alguna estrategia. A diferencia de las personas, no todos los cuadrados del tablero del tres en línea son creados iguales. Jugar en el centro (posición 5) o en una esquina (posiciones 1, 3, 7, o 9) es mejor que jugar en un borde (posiciones 2, 4, 6, o 8).

```{image} ../../../../img/5-algorithms/position-ranking.png
:alt: "Tablero de tres en línea que muestra caras felices en las esquinas y el centro y caras tristes en los bordes"
:class: indent noshadow
```

:::::{for-you-to-do}
6. ```{image} ../../../../img/icons/talk-with-another-pair.es.png
   :alt: "Habla con otra pareja"
   :class: imageRight
   ```

   ¿Por qué jugar en el centro o en una esquina es mejor que en el borde? Elabora una explicación corta, lógica y convincente. Compara tu explicación con la de otros estudiantes.

7. Crea un bloque ![mejor cuadrado vacío](../../../../img/5-algorithms/best-empty-square.es.png) que reporte la mejor posición en el tablero que aún no se ha ocupado. Úsalo como entrada para tu instrucción `enviar mensaje` en lugar de `aleatorio`.

   ::::{endnote}
   :::{dropdown} Haz clic aquí para ver una pista sobre `el mejor cuadrado vacío`.
   ```{image} ../../../../img/5-algorithms/empties.es.png
   :alt: "lista (5, 1, 3, 7, 9, 2, 4, 6, 8)"
   :class: indent
   ```
   :::
   ::::

8. En turnos, jueguen contra la computadora. Asegúrense que el jugador controlado por la computadora solo elija un borde si todas las esquinas y el centro ya están ocupados.

![Guarda tu trabajo](../../../../img/icons/save-now.es.png)
:::::

::::{todo}
**PRÓXIMO AÑO**

:::{endnote}
Trabajarás en este proyecto más en&nbsp; [Unidad 5 Laboratorio X: Tres en línea con un jugador estratégico controlado por la computadora](https://bjc.edc.org/bjc-r/cur/programming/5-algorithms/tic-tac-toe/3-developing-strategy.es.html?topic=nyc_bjc%2F5-algorithms.es.topic).
:::
::::
