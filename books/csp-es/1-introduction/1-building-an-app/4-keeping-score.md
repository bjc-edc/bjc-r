# Valorar al jugador

:::{learn}
Ahora el juego es más desafiante, pero no los jugadores no pueden saber si juegan bien ya que Alonzo salta por la pantalla aunque no hagas clic sobre él. **En esta página**, crearás una forma para que el jugador de tu juego sepa cuán bien lo está haciendo.
:::

## Confirmar si Alonzo fue presionado con un clic

Inicialmente, al jugador le gustaría saber en todo momento si su intento de atrapar con un clic a Alonzo fue exitoso ya que se mueve muy rápido.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Objetos** y **disfraces**

El personaje de Alonzo lleva el nombre de Alonzo Church, uno de los principales contribuyentes a las primeras ciencias de la computación. En este proyecto, hay tres objetos relacionados con Alonzo:

- Uno es un ***objeto*** (*sprite*), que es como un actor en el escenario que sabe cómo hacer muchas cosas diferentes, como caminar por el escenario y pronunciar las frases de la obra.
- Los otros dos son ***disfraces*** (*costumes*), una imagen que puede 'usar' un objeto.
:::

:::{for-you-to-do}
Programa a Alonzo para voltear hacia el lado contrario cuando le hagamos clic. <img src="../../../../img/1-introduction/alonzo.png" alt="objeto Alonzo" height="60"> <img src="../../../../img/1-introduction/alonzo-flipped-other-way.png" alt="objeto Alonzo volteando hacia el otro lado" height="60">

1. El proyecto que trabajamos tiene dos disfraces—uno orientado hacia la derecha y el otro orientado a la izquierda—por lo que usaremos el bloque de apariencia: ![siguiente disfraz](../../../../img/blocks/next-costume.es.png) para hacer que el objeto se oriente hacia el lado opuesto. Agrega el bloque `siguiente disfraz` en la posición en tu programa en la que el usuario ha presionado con un clic en Alonzo.
2. Prueba tu programa. Asegúrate que Alonzo se oriente al lado contrario cada vez que hacen clic sobre él, pero no cuando salta solo sin hacerle clic.
:::

## Guardar la puntuación

El jugador necesita saber su progreso durante el juego. El bloque de apariencia ![cambiar efecto fantasma en ()](../../../../img/1-introduction/ghosteffect.es.png) puede controlar la *transparencia* de Alonzo.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Transparencia**

La **transparencia** (*transparency*) de una imagen es cuánto puedes ver lo que hay detrás de ella. Por ejemplo, aquí se muestra el objeto de Alonzo con tres transparencias diferentes (que se han configurado usando el bloque de `efecto fantasma` ).

```{image} ../../../../img/1-introduction/transparency2.es.png
:alt: "tres imágenes de Alonzo, con efecto fantasma de 0%, 25% y 50%, sobre una pared de ladrillo"
:class: indent
```
:::

:::{for-you-to-do}
Usa la transparencia para decirle al usuario cuando le falta para ganar: cada vez que hace clic, Alonzo se vuelve más invisible y, cuando desaparece por completo, gana el juego.

3. Arrastra el bloque de `cambiar efecto (fantasma)` al centro del área de trabajo, y experimenta con diferentes valores (haciendo clic repetidamente después de cada cambio) para experimentar cómo funciona. ¿En qué valor el efecto fantasma vuelve a Alonzo completamente invisible? Puedes utilizar el bloque de apariencia ![quitar efectos gráficos](../../../../img/1-introduction/clear-graphic-effects.es.png) para hacer a Alonzo totalmente opaco de nuevo.
4. A continuación, modifica tu programa para que cada vez que hagamos clic en Alonzo, él se convierta un poco más transparente. Piensa en cómo los valores que has definido afectan la duración de tu juego. Prueba tu juego.
:::

## Agregar más retos al juego

Hasta ahora, incluso el jugador más novato *eventualmente* va a hacer que Alonzo desaparezca para ganar. El juego va a ser mucho más interesante si penalizamos al jugador si falla al hacer clic.

::::{for-you-to-do}
5. Piensa en qué lugar debemos agregar a nuestro programa el bloque con la instrucción `cambiar efecto (fantasma) en (-5)`, con el objetivo que Alonzo restablezca su color cada vez que se mueve *sin* que el jugador logre hacer un clic.

6. Prueba tu juego varias veces y ajusta tu programa para que refleje el nivel de dificultad deseado.

   :::{endnote}
   Podemos cambiar tanto el valor del `efecto fantasma` como el `tiempo de espera` para hacer el juego más fácil o más difícil.
   :::
::::

## Terminar el juego

:::{for-you-to-do}
En el momento que Alonzo sea completamente transparente, el juego debería *terminar.*

7. Agrega el siguiente bloque en el lugar apropiado en tu programa para terminar el juego.

   ```{image} ../../../../img/1-introduction/if-done-stop.es.png
   :alt: "si ((efecto fantasma) = 100) [quitar efectos gráficos] [detener todos]"
   :class: indent
   ```

8. ![Ahora es un buen momento para guardar tu trabajo](../../../../img/icons/save-now.es.png)
:::
