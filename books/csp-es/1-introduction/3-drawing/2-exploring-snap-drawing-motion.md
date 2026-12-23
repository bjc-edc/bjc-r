# Ángulos y giros

:::{learn}
**En esta página**, aprenderás sobre ángulos, elementos necesarios para dibujar polígonos. Para comenzar, se dibujan asteriscos similares a los siguientes:

```{image} ../../../../img/1-introduction/Three-spokes.png
:alt: "asterisco de tres ramas"
:class: indent
```

![asterisco de cinco ramas](../../../../img/1-introduction/Five-spokes.png) ![asterisco de ocho ramas](../../../../img/1-introduction/Eight-spokes.png)
:::

En el ejercicio anterior se buscaba dibujar un triángulo equilátero, un posible código es el siguiente:

```{image} ../../../../img/1-introduction/half-hex-code.es.png
:alt: "repetir (3) {mover (100) pasos; girar a la derecha (60) grados}"
:class: indent
```

y presenta el siguiente resultado: ![tres lados de un hexágono regular](../../../../img/1-introduction/half-hex-pic.png)\
Es común intentar dicha aproximación, ya que se sabe que los ángulos de un triángulo equilateral tienen todos 60 grados. Sin embargo, el cursor debe girar 120 grados, y es importante entender la razón y la forma correcta para definir los ángulos de otros polígonos (cinco lados, siete lados, etc.).

:::::{for-you-to-do}
1. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/1-introduction/U1L3-AngleExperiments1.es.xml)

2. Ejecuta los cuatro experimentos (A-D) y lee los comentarios asociados a cada uno. Mientras se realiza el experimento debes conversar con tu compañero el resultado sobre lo que observen y por qué ocurre.

3. Luego, experimenta con el último ejercicio (D) (se muestra a la derecha):

   ```{image} ../../../../img/1-introduction/angles-and-turning.es.png
   :alt: "repetir (2): {mover (100) pasos, mover (-100) pasos, girar (180)}"
   :class: imageRight
   ```

   1. Experimenta con un *cuarto* de vuelta (`gira` 90 grados en lugar de 180). Ajusta el número de repeticiones (es el número que se asigna al bloque `repetir`) hasta que se logre llevar al cursor a la misma posición en la que empezó.

      ```{image} ../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3P2-AngleExperiment-4.gif
      :alt: "Experimento de ángulo con 4 giros."
      :class: indent
      :height: 150px
      ```

   2. Experimenta con una *décima* parte del giro (`giro` a 36 grados). ¿Qué valor se debe asignar al bloque `repetir` para lograr que el cursor finalice con la misma orientación que tenía cuando empezó?

   3. *Sin intentarlo aún en la computadora,* piensa el ángulo de giro para dibujar un asterisco de cinco puntas. Asegúrate de razonarlo con tu compañero.

   4. Luego, prueba el experimento.

4. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Describe qué has aprendido acerca de ángulos de giro.

5. Al inicio del ejercicio se conversaba sobre triángulos. Para seguir en esa dirección, dibuja un asterisco con tres puntas.

   ::::{endnote}
   :::{dropdown} Haz clic para obtener una pista.
   ```{image} ../../../../img/1-introduction/3-point-asterisk.gif
   :alt: "imagen de un asterisco de tres puntas que se dibuja lentamente con el sprite dejando un trazo de diferente color en cada tercio"
   :class: indent
   ```
   :::
   ::::
:::::

:::{take-note}
Un giro de 360° representa una vuelta completa. La mitad de eso (180°) es una media vuelta. Un cuarto de 360° ![360 dividido entre 4 con un resultado de 90](../../../../img/1-introduction/360-divided-by-4-with-result-90.png) es un giro de noventa grados. No es necesario que hagas la división, ya que Snap! tiene una función para ello. Se puede utilizar el bloque ![girar 360 dividido entre 7 grados](../../../../img/1-introduction/turn-360-divided-by-7-degrees.es.png) o el bloque ![girar 360 dividido entre 3 grados](../../../../img/1-introduction/turn-360-divided-by-3-degrees.es.png) para una séptima parte de una vuelta, o un tercio de giro.
:::

![Intercambio de pareja de programación](../../../../img/icons/pair-programming-swap.es.png)

Al inicio del ejercicio ya conocías la forma de hacer un triángulo por medio de giros de 120°, aunque posiblemente no sabías la razón. Ahora ya sabes que el ejercicio de crear un *asterisco de tres puntas* necesita giros de 120°, ¿pero cuál es la relación de los giros de 120° con los triángulos?

::::{for-you-to-do}
6. Prueba diferentes valores negativos dentro del bloque `mover` {var}`-100` `pasos` (de primero prueba con -90, luego -50, luego -10), y realiza más experimentos con cada valor. ¿Estos cambios afectan en los valores que se necesitan para los bloques `repetir` o `girar`? Estas imágenes se llaman "molinetes".

7. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/1-introduction/U1L3-AngleExperiments2.es.xml)\
   Ahora ejecuta el ejercicio (A) y experimenta con los siguientes valores:

   1. Cambia los valores del ejercicio A para dibujar el asterisco con:

      :::{div}
      :class: list-lower-roman

      1. 5 ramas
      2. 8 ramas
      3. 3 ramas
      :::

   2. Haz una copia del programa para dibujar un asterisco con tres ramas (clic-derecho o control-clic en el programa y elige "duplicar").

      :::{div}
      :class: list-lower-roman

      1. En la copia, elimina el bloque `mover` {var}`-100` `pasos`.
      2. ¿Qué hace el nuevo código?
      :::

   3. Haz una nueva copia del programa para dibujar un asterisco con tres ramas, luego:

      :::{div}
      :class: list-lower-roman

      1. Cámbialo para que dibuje cuatro ramas.
      2. Remueve el bloque `mover` {var}`-100` `pasos`.
      3. ¿Qué hace este nuevo código?
      :::
::::

:::{take-note}
<strong>Depurando con el bloque ![decir por segs](../../../../img/2-complexity/Debugging/say-for-secs-block.es.png)</strong>

Es posible usar el bloque `decir por` para obtener información acerca del estado del programa que se encuentra en ejecución. La siguiente animación muestra la forma de usar el bloque `decir por` para entender el posible error en el código utilizado para dibujar un rectángulo. Toma nota de la forma en que el programa hace una pausa y proporciona información útil para ayudarte a identificar la posible fuente del error.

```{image} ../../../../img/2-complexity/Debugging/say-for-in-rectangle.gif
:alt: "Animación que muestra cómo usar los bloques decir por para depurar un rectángulo con errores de construcción."
:class: indent
```
:::

:::{if-time}
8. El ejercicio B en el archivo descargado muestra la forma de hacer que un asterisco de 60 ramas se comporte similar a la aguja segundera de un reloj. ¡Pruébalo!

   - ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png)Asegúrate que eres capaz de explicar *cómo* este programa hace lo que ves en pantalla.

   - ¿Por qué es útil cambiar el color del lápiz y su tamaño en esta parte del ejercicio?

     ```{image} ../../../../img/1-introduction/turning-angle-clock.es.png
     :alt: "borrar;repetir(60){fijar color de lápiz a (negro); fijar tamaño de lápiz a (1); mover (100) pasos; esperar (1) segs; fijar color de lápiz a (blanco); fijar tamaño de lápiz a (3); mover (-100) pasos; girar(360/60) grados}"
     :class: indent
     ```
:::

::::::{for-you-to-do}
9. {anchor}`self-check-1`

   :::::{self-check}
   ¿Qué forma dibujaría el siguiente guion?

   ```{image} ../../../../img/1-introduction/pentagon-draw-script.es.png
   :alt: "borrar; bajar lápiz; repetir (5) {avanzar (100) pasos; girar (360-divido-por-5) grados}"
   :class: indent
   ```

   ::::{choice}
   :correct:

   ```{image} ../../../../img/1-introduction/pentagon-with-sprite.png
   :alt: "pentagon"
   :class: noshadow
   ```

   :::{feedback}
   ¡Correcto! Los ángulos de giro, el número de pasos y el número de giros necesarios para hacer esta forma coinciden con el guion.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/1-introduction/five-branch-asterisk.png
   :alt: "asterisk with five branches"
   :class: noshadow
   ```

   :::{feedback}
   Esta forma requiere que el sprite se mueva hacia atrás además de moverse hacia adelante.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/1-introduction/five-sides-not-closed.png
   :alt: "figure with five sides, but not a closed polygon"
   :class: noshadow
   ```

   :::{feedback}
   Los ángulos de giro necesarios para hacer esta forma no coinciden con el guion.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/1-introduction/circle-with-sprite.png
   :alt: "circle"
   :class: noshadow
   ```

   :::{feedback}
   El número de giros, los ángulos de giro y el número de pasos necesarios para hacer esta forma no coinciden con el guion.
   :::
   ::::
   :::::
::::::

:::{div}
:class: takeItTeaser

![art loosely inspired by Alma Thomas](../../../../img/1-introduction/alphie-small.png)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/Thomas/Stage (19).png" alt="art loosely inspired by Alma Thomas">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="../../../../img/1-introduction/Thomas/Stage (16).png" alt="art loosely inspired by Alma Thomas">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ![art loosely inspired by Alma Thomas](../../../../img/1-introduction/painted-small.png)
:::

:::::{take-it-further}
```{image} ../../../../img/1-introduction/GraphicArt_img/AlmaThomas2.jpg
:alt: "Alma Thomas"
:class: imageRight
:height: 150px
```

::::{div}
:class: list-upper-alpha

1. A la derecha se presenta una pintura de Alma Thomas. ¿Te insipira a dibujar tu propio trabajo?.\
   **Es tu inspiración. Tienes libertad para expresarte.**

   :::{dialogue}
   <strong>Omar:</strong> Me parece la figura de un mapa. Veo casas a la derecha, el centro de la ciudad a la derecha. Veo la municipalidad, el parque de bomberos y un supermercado.

   <strong>Betty:</strong> Probablemente. A mí me parece que la izquierda representa las huellas dactilares. Por otra parte, la sección a la derecha representa claramente a una persona que mira a la derecha y tiene la nariz hacia arriba.

   <strong>Morgan:</strong> No importa mucho a qué se parece la pintura. ¿Cómo vamos *nosotros* a lograr que nuestro trabajo *luzca parecido?*

   <strong>Betty:</strong> Algunas partes de la pintura tienen un aspecto curvo y líneas de puntos gruesas. Podemos hacer algo como lo siguiente:

   ```{image} ../../../../img/1-introduction/betty-code.es.png
   :alt: "fijar color de lápiz a (cuadrado marrón); fijar tamaño de lápiz a (10); fijar el parámetro (punta de lápiz plana) a (verdadero); repetir (2) {bajar lápiz; mover (15) pasos; subir lápiz; mover (5) pasos; girar a la derecha (5) grados}"
   :class: indent
   ```

   ![objeto dibuja una línea de puntos gruesa](../../../../img/1-introduction/betty-line.png)

   Aunque no estoy segura cómo generarlos en gran cantidad y lograr que estén acomodados juntos.

   <strong>Morgan:</strong> La aleatoriedad es nuestra amiga. Hagamos muchas líneas de puntos, de diferente grosor y que apunten en diferentes direcciones.

   ```{image} ../../../../img/1-introduction/alphie-dotted.es.png
   :alt: "línea punteada: fijar color de lápiz a (cuadrado marrón); fijar tamaño de lápiz a (10); fijar el parámetro (punta de lápiz plana) a (verdadero); repetir (número al azar entre (8) y (20)): {bajar lápiz; mover (número al azar entre (10) y (20)) pasos; subir lápiz; mover (número al azar entre (1) y (8)) pasos; girar a la derecha (número al azar entre (-10) y (20)) grados}"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/alphie-lines.es.png
   :alt: "repetir (10): {línea punteada; apuntar hacia (puntero del ratón); girar a la derecha (número al azar entre (-90) y (90) grados)}"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/alphie-pic.png
   :alt: "varias líneas de puntos irregulares conectadas"
   :class: indent
   ```

   <strong>Betty:</strong> ¡Wow! Muy buena idea.

   <strong>Morgan:</strong> Aunque el resultado no es lo que tenía en mente para el ejercicio.

   <strong>Betty:</strong> ¿A qué te refieres? Recuerda la primera instrucción que se encuentra en negrilla al inicio del ejercicio en la caja azul.

   <strong>Morgan:</strong> Sí, lo tengo presente, pero la frase "Tienes libertad" no significa "Quédate con el resultado que salga en el primer intento." Yo tengo otra idea. Hemos estado pensando en la pintura de "Thomas" en la forma de cuadros de color café sobre un fondo blanco, aunque es realmente más café que blanco. ¿Qué tal si empezamos con un fondo café y dibujamos líneas blancas sobre él?

   <strong>Omar:</strong> ¿Qué sucede con el centro de la ciudad a la derecha?

   <strong>Betty:</strong> Esto no es un mapa. Pero para hacerte feliz, cuando se dibujen las líneas blancas hacia la derecha, pueden ser más gruesas. De esta forma la parte derecha tendrá más espacio en blanco que la parte izquierda.

   <strong>Morgan:</strong> Uh oh... Si ves detenidamente la pintura original, puedes notar que los elementos en color café no tienen todos la misma tonalidad.

   <strong>Betty:</strong> Alphie, te preocupas demasiado. Pero para hacerte feliz *de nuevo*, una vez que tengamos el espacio dividido en regiones, podemos usar el bloque ![llenar](../../../../img/1-introduction/fill.es.png) para rellenarlas en varias tonalidades de color café.

   <strong>Omar:</strong> ¡Hey, amigos! ¿Recuerdan que importamos la biblioteca de crayones? ¿Adivinen qué? ¡Tenemos una biblioteca "Mapamundi", también! Esta bibloteca dibuja mapas con "acuarelas" que se ven de la siguiente forma:

   ```{image} ../../../../img/1-introduction/water.png
   :alt: "mapa incompleto de una ciudad"
   :class: indent
   ```

   Luego recorrí cada uno de los puntos del escenario utilizando los bloques ![(brillo) en (mí mismo)](../../../../img/1-introduction/my-brightness.es.png) y ![(tonalidad) en (mí mismo)](../../../../img/1-introduction/my-hue.es.png) para decidir entre hacer el punto blanco o café:

   ```{image} ../../../../img/1-introduction/painted.png
   :alt: "mismo mapa incompleto de una ciudad, pero ahora en tonos marrón y blanco"
   :class: indent
   ```
   :::

2. ¿Cuál era la idea original de Alma Thomas al realizar su pintura: un mapa, una huella dactilar u otra cosa? Investiga un poco.
::::
:::::
