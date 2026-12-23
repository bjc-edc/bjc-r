# La mente maestra

:::{todo}
If I'm not misunderstanding these instructions, I think it's confusing to have the students play with two sequences at once (which I've never seen before) and then build the project with only one sequence at a time (except for the TIF?). I think it should be one at a time in the "on paper" example too. --MF
:::

:::{todo}
PG: This has the same potential as TTT to be a multistage (year long) project. I'd elevate it, provided that a good /learning/ goal is clarified.

BH: What a great project! We should finish it with the computer guessing.

MF: I want to revise this page to reduce the text wall and to make the rest of the page look more like the rest of our content.
:::

:::{learn}
**En este proyecto**, comenzarás a crear el juego Mastermind™ (La mente maestra). En este juego, un jugador selecciona una secuencia de cuatro colores secretos y el otro jugador intenta adivinarlo.

```{image} ../../../../img/1-introduction/mm-snapshot.es.png
:alt: "Captura del juego"
:class: indent
:width: 250px
```
:::

::::{for-you-to-do}
1. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/2-complexity/U2-Mastermind.es.xml)\
   Mira los guiones. Hay seis objetos, cuatro para la suposición del jugador y dos para la retroalimentación del adivinador.

   :::{div}
   :class: narrower

   **Los comentarios para el adivinador** son dos números (como se muestra en cada fila del juego en la imagen de arriba):

   - ¿Cuántos colores hay en las posiciones *correctas*? (El objetivo es tener los cuatro correctos).
   - ¿Cuántos colores correctos hay en posiciones *incorrectas*?
   :::

2. Juega una partida del juego de La mente maestra *en papel* con tu compañero.

   :::{div}
   :class: narrower

   **La mente maestra**

   - **Cada jugador deberá escribir una secuencia de cuatro colores** sin que tu compañero la vea.

     - Para mayor comodidad, puedes usar la primera letra de cada nombre de color para representar ese color: <strong><u>r</u></strong>ojo, <strong><u>n</u></strong>aranja, <strong><u>a</u></strong>marillo, <strong><u>v</u></strong>erde, <strong><u>b</u></strong>lanco y <strong><u>g</u></strong>ris. (Por ahora, no uses el mismo color más de una vez, aunque la gente también juega de esa manera).

   - **Tomen turnos para adivinar los colores del compañero**. Cuando tu compañero adivine, dile dos números como retroalimentación como se describe arriba.

     - Por ejemplo, si tus colores secretos son **rnav** y tu compañero dice **vnba**, respondes "uno y dos", porque un color (naranja) está en la posición correcta y dos colores (amarillo y verde) están en la secuencia secreta pero no en las posiciones correctas.

   - **Usa la información que tienes de conjeturas anteriores** para hacer las mejores conjeturas que puedas.

     - Por ejemplo, después de **vnba** en el ejemplo anterior, podrías pensar: "Uno de mis colores está en la posición correcta y otros dos colores están correctos. Supongo que el verde está en la posición correcta, y el naranja y el amarillo están en algún lugar de la lista. Así que una buena suposición siguiente sería **vanb** porque tiene el verde en el mismo lugar que antes, y el naranja y el amarillo se movieron". Tu compañero responderá "cero y tres", lo que suena como un progreso negativo porque ahora ninguno está en el lugar correcto, pero no lo es porque ahora sabes con seguridad que el verde no estaba en la posición correcta, así que en tu próximo intento podrías probar naranja en la segunda posición, y así sucesivamente.
   :::

3. Construirás el programa La mente maestra en etapas a lo largo del año. Ahora tu objetivo es apoyar a dos jugadores humanos que usen la computadora como un bloc de notas para registrar conjeturas y comentarios:

   - Averigua los nombres de los dos jugadores para que puedas usarlos para realizar un seguimiento de quién es el turno.

   - Pide a un jugador que realice una conjetura (usando cuatro letras como **vnAa** arriba).

     ```{image} ../../../../img/2-complexity/mm1.es.png
     :alt: "interacción de primera suposición"
     :class: indent noshadow
     ```

   - Muestra esa conjetura en la pantalla.

     ```{image} ../../../../img/2-complexity/mm2.png
     :alt: "cuatro colores mostrados"
     :class: indent noshadow
     ```

   - Pide al otro jugador su retroalimentación, como dos números.

     ```{image} ../../../../img/2-complexity/mm3.es.png
     :alt: "preguntar interacción"
     :class: indent noshadow
     ```

     ```{image} ../../../../img/2-complexity/mm4.es.png
     :alt: "cuatro colores 2 puntos"
     :class: indent noshadow
     ```

   - Sigue haciéndolo hasta que el adivinador obtenga la respuesta correcta.

   :::{endnote}
   Te resultará útil que un programa pueda decirle qué hacer a un objeto en particular. Hay una herramienta para hacer eso: el bloque ![decir a (objeto) a (acción)](../../../../img/1-introduction/tell.es.png). Por ejemplo:

   ```{image} ../../../../img/1-introduction/tell-alonzo.es.png
   :alt: "decir a (Alonzo) que (decir...)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/tell-correct.es.png
   :alt: "decir a (posición correcta) que (mostrar valor (# correcto))"
   :class: indent
   ```
   :::
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. En lugar de pedirle al jugador que esté adivinando que escriba cuatro letras, podrías tener seis botones de colores en los que el adivinador podría hacer clic en orden. Para hacer esto, haz seis objetos más, cada uno con un color, y colócalos a un lado del escenario para que no se confundan con las conjeturas registradas. También deberías tener un objeto de "borrar" con este personaje como disfraz: ⌫ y un objeto de "bien", tal vez con una marca de verificación: ✓. Asegúrate que estos botones actualicen la pantalla correctamente.
2. Deja que ambos jugadores tengan secuencias de colores secretas y se turnen para adivinar la lista del otro. Tendrás que agregar una segunda columna de conjeturas hacia el lado derecho del escenario y un segundo conjunto de objetos. El juego termina cuando cualquiera de los jugadores acierta la lista.
:::
::::
