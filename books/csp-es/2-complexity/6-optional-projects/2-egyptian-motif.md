# Patrones islámicos

:::{todo}
Need to rebuild images with plain prototype labels. --MF, 9/26/18
:::

:::{todo}
PG: Islamic art is a great candidate for computer drawing, and the samples in TiF B seem like good ones. I'd prefer to have some good /real/ illustrations. I don't see how the top stuff (everything before TiF B) is Egyptian. Feels like another bow to "some culture" without being genuine. But the project is pretty, so can we give it a learning purpose?

BH: The obvious way to draw the picture in the pink box is as a decorated hexagon.

MF: I want to revise this page. Some suggestions added to the page.
:::

:::{learn}
```{image} ../../../../img/2-complexity/EgyptianMotif_img/HexalDesign1.png
:alt: "Diseño hexagonal"
:class: indent
:height: 250px
```

```{image} ../../../../img/2-complexity/EgyptianMotif_img/HexaDesign2.png
:alt: "Diseño hexagonal en color"
:height: 250px
```

Gran parte del arte islámico aplica principios de geometría y repite patrones simples para formar formas complejas. Por ejemplo, el motivo egipcio de arriba tiene seis rectángulos superpuestos.

**En este proyecto**, aprenderás a extender tu código `molinete` de la Unidad 1 para crear patrones más complejos.
:::

::::{for-you-to-do}
:::{todo}
Why are we giving them the code for these blocks instead of asking that they build and/or import them? I suggest cutting #1 and #2 and merging the first part of #3 into the pink box (I like the #3 images better than those in the pink box anyway). The work starts halfway through problem #3. **I want to revise this page**, but for now I just moved #10 from a solo FYTD into the ITIT box. --MF, 9/26/18
:::

1. En este proyecto, utilizarás rectángulos una y otra vez, así que primero recuerda cómo crear un bloque `rectángulo`.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/rectangleCode.es.png
   :alt: "rectángulo, ancho:(ancho) longitud:(longitud){bajar lápiz; repetir (2) {mover (ancho) pasos; girar (90) grados; mover (longitud) pasos; girar (90) grados};bolígrafo hacia arriba}"
   :class: indent
   ```

   :::{endnote}
   Ten en cuenta el uso de los bloques `lápiz abajo` y `lápiz arriba` dentro de la definición del rectángulo. Normalmente no hacemos esto, pero aquí se hace para simplificar el código más complejo que se avecina. Esto asegurará que una vez que se dibuje un rectángulo, la pluma esté levantada y no tengas que preocuparte por los garabatos no deseados mientras tu objeto para dibujar continúa moviéndose para ejecutar el resto del código.
   :::

2. Recuerda también el código `molinete` que escribiste en la Unidad 1.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/pinwheelCode.es.png
   :alt: "molinete, ramas:(número de ramas) tamaño:(tamaño) copia de seguridad:(copia de seguridad){repetir(número de ramas){mover(tamaño) pasos; mover (-1Xbackup) pasos; girar (360/número de ramas) grados}}"
   :class: indent
   ```

3. En este proyecto, reemplazarás las ***ramas de molinete*** con ***rectángulos*** como se muestra a continuación. Ten en cuenta que el uso del color es opcional y aquí se usa para mayor claridad.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/multiColorPinwheel.png
   :alt: "molinete multicolor"
   :class: indent
   :height: 250px
   ```

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/multiColorPinwheelwithRectangles.png
   :alt: "molinete multicolor con rectángulos"
   :height: 250px
   ```

   Ahora crea un bloque `molinete con rectángulos`. Tendrá dos entradas más {var}`ancho` y {var}`longitud` para el ancho y largo de los rectángulos.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/pinwheelWithRectanglesCodeHeader.es.png
   :alt: "molinete con rectángulos, ramas:(número de ramas) tamaño:(tamaño) respaldo:(respaldo) ancho:(ancho) longitud:(longitud)"
   :class: indent
   ```

   Su código será idéntico al código `molinete` excepto que tiene el bloque `rectángulo` insertado entre los dos bloques `mover` que crearon las ramas del molinete.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/rectangleInBetween.es.png
   :alt: "mover (tamaño) pasos; rectángulo, ancho:(ancho) longitud:(longitud); mover (-1Xrespaldo) pasos"
   :class: indent
   :height: 175px
   ```

4. Ahora, usa el menú "Variables" para crear variables que te permitirán variar todos los aspectos de los diseños que crees y no olvides inicializar estas variables justo después del bloque `cuando se pulse la bandera verde`.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/makeVariables.es.png
   :alt: "Hacer variables: longitud, ancho, respaldo, tamaño, número de ramas"
   :class: indent
   :height: 175px
   ```

   ![Inicializar variables](../../../../img/2-complexity/EgyptianMotif_img/initializeVariables.es.png)

5. Puedes convertir estas variables en controles deslizantes modificables haciendo clic con el botón derecho en el icono de la variable que se muestra en el escenario y eligiendo la opción "control deslizante". Y luego puedes establecer los valores mínimo y máximo de un control deslizante como se muestra.\
   <img src="../../../../img/2-complexity/EgyptianMotif_img/turnToSlider.es.png" alt="Convierte las variables en controles deslizantes" height="150"><img src="../../../../img/2-complexity/EgyptianMotif_img/sliderMax.es.png" alt="Control deslizante máximo" height="150"><img src="../../../../img/2-complexity/EgyptianMotif_img/setSliderMax.es.png" alt="Ajuste del control deslizante máximo" height="150">\
   Los siguientes deben ser valores razonables para el mínimo y el máximo de cada variable:

   :::{sidenote}
   Puedes cambiar estos valores mínimos y máximos a medida que generas y exploras nuevos diseños.
   :::

   :::{div}
   :class: bjc-table indent bordered

   | Variable | Mínimo | Máximo |
   | --- | --- | --- |
   | {var}`numero de ramas` | 3 | 36 |
   | {var}`tamaño` | 0 | 100 |
   | {var}`respaldo` | 0 | 100 |
   | {var}`ancho` | 0 | 150 |
   | {var}`longitud` | 0 | 150 |
   :::

6. Haz clic en la animación a continuación para ver un ejemplo de cómo puedes usar la función de control deslizante en Snap! para generar y explorar una gran cantidad de variaciones de tus diseños.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/sliderAnimationDemo.es.gif
   :alt: "Demostración de animación deslizante"
   :class: indent
   :height: 400px
   ```

7. Tu código debe asegurarse de que la computadora esté atenta en caso de que el usuario cambie alguna de las variables a través de los controles deslizantes. Puedes hacerlo con un bloque `siempre`.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/foreverLoop2.es.png
   :alt: "repetir y repetir{unificar{borrar; molinete con rectángulos, ramas:(número de ramas) tamaño:(tamaño) respaldo:(respaldo) ancho:(ancho) longitud:(longitud) }}"
   :class: indent
   ```

   :::{endnote}
   El bloque `unificar` se asegura de que el `molinete con rectángulos` se dibuje todo a la vez en lugar de hacerlo paso a paso.
   :::

8. Una vez que el código esté escrito, verifica que todo funcione según lo previsto. Es posible que debas colocar el objeto que dibuja de una manera adecuada para aprovechar al máximo el escenario. Ahora mueve cada uno de tus controles deslizantes para generar y explorar una gran variedad de diseños inspirados en el arte islámico.

   :::{endnote}
   Usa estos botones para maximizar el escenario y dar suficiente espacio para tus controles deslizantes.

   ```{image} ../../../../img/2-complexity/EgyptianMotif_img/stagemaximize.png
   :alt: "Botones de maximización de escenario"
   :class: indent
   :height: 50px
   ```
   :::
::::

::::{if-time}
9. Agrega color a sus rectángulos insertando![fijar color del lápiz a (rojo)](../../../../img/2-complexity/EgyptianMotif_img/setColor.es.png) en el inicio del bloque `unificar` en el bucle por siempre siempre e insertando![cambiar el color del lápiz por (10)](../../../../img/2-complexity/EgyptianMotif_img/changeColor.es.png) en el código `molinete con rectángulos`.

10. Toma capturas de pantalla de tus creaciones y compártelas con la clase. Ponlas en una página web de la clase si la tienen. A continuación se muestran algunos ejemplos de los tipos de variaciones que puedes generar.

    :::{sidenote}
    Es posible que desees ![esconder](../../../../img/2-complexity/EgyptianMotif_img/hide.es.png) el objeto para dibujar (puntero) antes de tomar las capturas de pantalla de tus diseños.
    :::

    <img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignA.png" alt="Diseño multicolor A" height="175"><img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignB.png" alt="Diseño multicolor B" height="175"><img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignC.png" alt="Diseño multicolor C" height="175">\
    <img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignD.png" alt="Diseño multicolor D" height="175"><img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignE.png" alt="Diseño multicolor E" height="175"><img src="../../../../img/2-complexity/EgyptianMotif_img/multiColorDesignF.png" alt="Diseño multicolor F" height="175">
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Repite todos los pasos de este proyecto pero, en lugar de usar rectángulos, usa otros polígonos.\
   <img src="../../../../img/2-complexity/EgyptianMotif_img/TrianglePinwheel.png" alt="Molinete triángulo" height="200"> <img src="../../../../img/2-complexity/EgyptianMotif_img/HexagonPinwheel.png" alt="Molinete hexagonal" height="200"><img src="../../../../img/2-complexity/EgyptianMotif_img/DodecaPinwheel.png" alt="Molinete dodecagonal" height="200">

2. Lee más sobre el arte islámico y encuentra otros patrones que se presten a la exploración con programación.\
   <img src="../../../../img/2-complexity/EgyptianMotif_img/islamicpattern1.jpg" alt="Patrón islámico 1" height="300"> <img src="../../../../img/2-complexity/EgyptianMotif_img/islamicpattern2.png" alt="Patrón islámico 2" height="300">
:::
::::
