# Proyecto musical

:::{todo}
This page needs KEEP SUCH THAT updated. --MF, 6/22/20
:::

:::{todo}
PG: I'd very much want to have a map-onto-scale one. (I have an example somewhere.) Kids who care about music will find the switches interesting, and even kids who claim not to be able to hear the differences will.

BH: This is fine as far as it goes, but it calls out for more, starting with a note-name-to-midi-number reporter, and then making a round.

MF: BH has reviewing to do (see TG)

This page has been renumbered; need to check if this throws off the numbering in the solutions or TG. --MF, 4/26/19
:::

:::{todo}
See also:

- [Old sound content collected together](https://bjc.edc.org/bjc-r/cur/programming/3-lists/optional-projects/old/music-project-old.es.html?topic=nyc_bjc%2F3-lists.es.topic&course=bjc4nyc.es.html&novideo&noassignment)
- [Old Looks and Sound page](https://bjc.edc.org/bjc-r/cur/programming/new-ideas/graphics/colors-sound.es.html)
- [The `Map` Block & Music](https://bjc.edc.org/bjc-r/cur/programming/2-complexity/old/new/map-music.es.html) (has invert and round)
:::

:::{learn}
**En este proyecto**, utilizarás el bloque `tocar nota` de Snap! para crear música mientras revisas los tipos de datos abstractos (TDA) y las funciones de orden superior.
:::

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U3-ProyectoMusical"</span>![Crea un proyecto nuevo llamado U3L2-TocarCanción](../../../../img/icons/new-project-called.es.png)
   :::

2. ![Conecta tus auriculares o altavoces](../../../../img/icons/headphones.es.png)
::::

## Revisión de funciones de orden superior con sonido

::::{for-you-to-do}
3. Construye y compara estos programas con el bloque `tocar nota`. Ejecuta cada programa varias veces.

   1. :::{sidenote}
      Los valores de entrada dados al bloque `tocar nota` son tonos musicales. Los valores más altos crean notas más altas. Puedes introducir cualquier entero entre 0 y 127. El número 60 representa la nota do central (C central en notación anglosajona).
      :::

      ![tocar nota (elemento(cualquiera) de (lista (60) (64) (67) (72) (60))) por (1) pulsos](../../../../img/3-lists/compare-play-note-1.es.png)

   2. ![para cada (nota) de (lista (60) (64) (67) (72) (60)) (tocar nota (nota) por (1) pulsos)](../../../../img/3-lists/compare-play-note-2.es.png)

   3. ![para cada (nota) de (mapear (_ + 5) sobre (lista (60) (64) (67) (72) (60))) (tocar nota (nota) por (1) pulsos)](../../../../img/3-lists/compare-play-note-3.es.png)

   4. ![para cada (nota) de (mantener elementos donde (() < 65) de (lista (60) (64) (67) (72) (60))) (tocar nota (nota) por (1) pulsos)](../../../../img/3-lists/compare-play-note-4.es.png)

:::{endnote}
**¿Necesitas revisar?**

- Aprendiste sobre `para cada` en [Unidad 2 Laboratorio 2: Comprobación de cada respuesta del cuestionario](../../2-complexity/2-data-structures-art/3-traversing-list.md).
- Aprendiste sobre `mantener` en [Unidad 2 Laboratorio 3: Mantener elementos de una lista](../../2-complexity/3-predicates/5-keeping-list-items.md).
- Aprendiste sobre `mapear` en [Unidad 3 Laboratorio 2: Transformar cada elemento de la lista](../2-contact-list/5-mapping-over-list.md).
:::
::::

## Creación de un tipo de datos abstracto para organizar datos musicales

::::{for-you-to-do}
4. :::{sidenote}
   :size: big

   El *tono* es la cualidad que determina la altura de una nota musical; el valor del tono se coloca en el primer espacio de entrada del bloque `tocar nota`.

   La *longitud* de una nota es la cantidad de tiempo que la nota se reproduce (el número de pulsos); el valor de la duración se coloca en la segunda ranura del bloque `tocar nota`.
   :::

   Crea una `nota` TDA (tipo de dato abstracto) para administrar el tono y la longitud de cada nota en una canción.

   1. Crear el constructor:

      ```{image} ../../../../img/3-lists/note-constructor.es.png
      :alt: "nota, tono: () longitud: ()"
      :class: indent
      ```

   2. Crear dos selectores:

      ```{image} ../../../../img/3-lists/note-selector-pitch.es.png
      :alt: "tono de nota: ()"
      :class: indent
      ```

      ```{image} ../../../../img/3-lists/note-selector-length.es.png
      :alt: "longitud de nota: ()"
      :class: indent
      ```
::::

```{image} ../../../../img/icons/save-now.es.png
:alt: "Guarda tu trabajo"
:class: imageRight
```

## Creación de bloques para reproducir música

::::::{for-you-to-do}
5. Usa `para cada` junto con sus selectores para crear un bloque<img src="../../../../img/3-lists/play-song-block.es.png" alt="tocar canción {}" class="nopadtb">que tome una lista de notas como entrada y reproduzca cada un {var}`tono` para el número especificado en {var}`longitud`.

   ```{image} ../../../../img/3-lists/play-song-data-type.es.png
   :alt: "Definición del tipo de dato de Tocar canción"
   :class: indent
   ```

   :::::{endnote}
   ::::{dropdown} Gráfico para números de tono de nota
   :::{div}
   :class: center

   ![Imagen de un teclado con teclas etiquetadas con letras y números; 60 es el do central (C central) y los números cambian de 1 en 1 con cada medio tono.](../../../../img/3-lists/keyboard.jpg)
   :::
   ::::
   :::::

6. Crea un bloque reportero para reportar las notas de una canción de tu elección. Aquí hay un ejemplo:

   ```{image} ../../../../img/3-lists/row-row-row-reporter.es.png
   :alt: "definición de bloque reportero para la canción “rema, rema, rema tu barca”"
   :class: indent
   ```

   ```{image} ../../../../img/icons/save-mini.png
   :alt: "Guarda tu trabajo"
   :class: imageRight
   ```

7. Prueba tu canción con tu bloque `tocar canción` y depura cualquier problema.

   ```{image} ../../../../img/3-lists/play-song-row-row-row.es.png
   :alt: "tocar canción (rema, rema, rema tu barca)"
   :class: indent
   ```

   ```{image} ../../../../img/icons/save-now.es.png
   :alt: "Guarda tu trabajo"
   :class: imageRight
   ```
::::::

::::{if-time}
8. :::{sidenote}
   BPM significa "pulsaciones por minuto", en inglés "Beats per minute".
   :::

   Utiliza el bloque ![fijar tempo a () bpm](../../../../img/3-lists/set-tempo-to-empty.es.png) para cambiar el ritmo al que se tocan las notas. Un número más alto hará que tu canción se reproduzca más rápido; un número más bajo hará que lo haga más lento.
::::

## Transposición de música

:::::{for-you-to-do}
9. ```{image} ../../../../img/icons/talk-with-your-partner-mini.png
   :alt: "Habla con tu compañero"
   :class: imageRight
   ```

   Compara el resultado de estos dos programas que creaste anteriormente. Reflexiona sobre lo que hace `mapear + 5` a los sonidos que escuchas:

   ```{image} ../../../../img/3-lists/compare-play-note-2.es.png
   :alt: "para cada (nota) de (lista (60) (64) (67) (72) (60)) (tocar nota (nota) por (1) pulsos)"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/compare-play-note-3.es.png
   :alt: "para cada (nota) de (mapear (_ + 5) sobre (lista (60) (64) (67) (72) (60))) (tocar nota (nota) por (1) pulsos)"
   :class: indent
   ```

10. Usa `mapear` junto con sus bloques de TDA para crear un reportero que transponga (desplace) una lista de notas. Debe tomar una lista de notas y un número que indique cuánto transponer (cambiar) la canción como entrada, y debe reportar la canción ajustada. Por ejemplo:

    ```{image} ../../../../img/3-lists/play-song-transpose-row-row-row-by-19.es.png
    :alt: "tocar canción (transponer (rema, rema, rema tu barca) en (19))"
    :class: indent
    ```

    ::::{endnote}
    :::{dropdown} Haz clic para obtener una pista.
    ![pista sobre la definición del bloque transponer que muestra 'trasnponer (notas) en (turno): reportar (mapear (nota, tono: ((tono de nota (\[ranura de entrada de lista vacía\])) + (\[ilegible\])) longitud: (\[ilegible\])) sobre (\[ilegible\]))'](../../../../img/3-lists/transpose-definition.png)
    :::
    ::::

11. Intenta reproducir tu canción usando tu bloque `transponer` con varios números de turno diferentes para que puedas *oír* el impacto de `mapear`.
:::::

::::{todo}
No funciona en Snap! pero habría sido una buena manera de unir la página... :/

## Creación de una ronda

:::{comment}
Si se mantiene, incluya una explicación de cómo son las rondas en [esta página de borrador](https://bjc.edc.org/bjc-r/cur/programming/2-complexity/old/new/map-music.es.html).
:::

```{image} ../../../../img/3-lists/musical-round.es.png
:alt: "launch(play song(row row row your boat)); wait (3) secs; launch(play song(row row row your boat));"
:class: indent
```

[GitHub Issue #1807](https://github.com/jmoenig/Snap--Build-Your-Own-Blocks/issues/1807)
::::

::::{todo}
¿Aburrido? Tal vez no para niños A/V...

## Uso de un límite de frecuencia

:::{for-you-to-do}
12. ```{image} ../../../../img/icons/talk-with-your-partner-mini.png
    :alt: "Habla con tu compañero"
    :class: imageRight
    ```

    Compara el resultado de estos dos programas que creaste anteriormente. Conversen acerca de lo que hace `mantener < 65` a los sonidos que escuchas:

    ```{image} ../../../../img/3-lists/compare-play-note-2.es.png
    :alt: "para cada (nota) de (lista (60) (64) (67) (72) (60)) (tocar nota (nota) por (1) pulsos)"
    :class: indent
    ```

    ```{image} ../../../../img/3-lists/compare-play-note-4.es.png
    :alt: "for each (note) of (keep items such that (() < 65) from (list (60) (64) (67) (72) (60))) (play note (note) for (1) beats)"
    :class: indent
    ```

13. ...
:::
::::
