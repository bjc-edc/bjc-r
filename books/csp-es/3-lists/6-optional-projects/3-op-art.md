# Op art (arte óptico)

:::{todo}
BH: Only the last TIF is TIFfy, and I really think it should be a regular FYTD. Coloring the picture by hand is weird.

MF: BH has reviewing to do (see TG)
:::

::::{learn}
**En este proyecto**, crearás herramientas para explorar el op art—una forma de arte visual que utiliza ilusiones ópticas.

:::{comment}
I find the little circle confusing amidst all the shapes. Anyone else? --MF, 9/10/18
:::

```{image} ../../../../img/3-lists/OpArt_img/OpArtAnimation.gif
:alt: "Animación del usuario dibujando una colección de rectángulos superpuestos y luego coloreando cada región de blanco y negro de tal manera que ninguna región adyacente tenga el mismo color."
:class: indent
:height: 300px
```
::::

Inicialmente, el ratón se utiliza para dibujar rectángulos. Luego, cuando el usuario presiona la barra espaciadora, la fase de dibujo termina y el clic del ratón se convierte en un cubo de pintura que llena las regiones acotadas con pintura. Aquí hay dos ejemplos de fase 1 (dibujar rectángulos) y fase 2 (regiones de llenado):

:::{div}
:class: indent

Ejemplo 1: <img src="../../../../img/3-lists/OpArt_img/OpArt2Phase1.png" alt="Op Art 1 Fase 1" height="175"> <img src="../../../../img/3-lists/OpArt_img/OpArt2Phase2.png" alt="Op Art 1 Fase 2" height="175">
:::

:::{div}
:class: indent

Ejemplo 2: <img src="../../../../img/3-lists/OpArt_img/OpArt3Phase1.png" alt="Op Art 2 Fase 1" height="175"> <img src="../../../../img/3-lists/OpArt_img/OpArt3Phase2.png" alt="Op Art 2 Fase 2" height="175">
:::

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U3-OpArt"</span>![Crea un proyecto llamado U3-OpArt](../../../../img/icons/new-project-called.es.png)
   :::

2. En la fase de dibujo (fase 1), dibujarás muchos rectángulos haciendo clic y arrastrando de esquina a esquina opuesta, por lo que será útil tener un tipo de datos abstractos (ADT) para administrar los puntos de esquina.

   :::{comment}
   ## POINT está siendo opcionalizado en U2.

   La `esquina` ADT funcionará igual que el `punto` ADT que creaste en [Unidad 2 Laboratorio 2: Hacer arte con estructuras de datos, Página 2](https://bjc.edc.org/bjc-r/cur/programming/2-complexity/optional-projects/future/2-data-types.es.html?topic=nyc_bjc%2F2-conditionals-abstraction.es.topic&course=bjc4nyc.es.html&novideo&noassignment).
   :::

   ```{image} ../../../../img/3-lists/OpArt_img/corner12.png
   :alt: "Esquinas opuestas de un rectángulo"
   :class: indent
   :height: 150px
   ```

   1. Crea un constructor `esquina` que reporte una lista de las coordenadas *x* e*y* de una esquina.

      ```{image} ../../../../img/3-lists/corner-reporting.es.png
      :alt: "esquina x:(ratón x) y:(ratón y) reporta {-1213, -22}"
      :class: indent
      ```

   2. Crea dos selectores `x de esquina` y `y de esquina` que reporten de cualquiera de los valores de *x* o *y* para una entrada {var}`esquina`.

      ```{image} ../../../../img/3-lists/x-of-corner-reporting.es.png
      :alt: "x de esquina: (esquina) reporta -239"
      :class: indent
      ```

      ```{image} ../../../../img/3-lists/y-of-corner-reporting.es.png
      :alt: "y de esquina: (esquina) reporta 38"
      :class: indent
      ```

3. Crea dos variables globales para almacenar temporalmente los dos puntos de cada rectángulo a medida que se dibuja:

   - {var}`esquina actual 1`: Para almacenar las coordenadas en las que se hace clic con el ratón por primera vez
   - {var}`esquina actual 2`: Para almacenar las coordenadas en las que se mueve el ratón a medida que se dibuja el rectángulo (cuando se suelta el ratón), este valor será la posición final de la segunda esquina

4. Ahora crea un `rectángulo` ADT para almacenar las dos esquinas opuestas de un solo rectángulo.

   ```{image} ../../../../img/3-lists/rectangle-reporting.es.png
   :alt: "rectángulo, esquina 1: (esquina 1 actual) esquina 2: (esquina 2 actual) reporta {{-239, 38}, {41, -7}}"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/corner-1-of-rectangle-reporting.es.png
   :alt: "Esquina 1 del rectángulo informando {-239, 38}"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/corner-2-of-rectangle-reporting.es.png
   :alt: "Esquina 2 del rectángulo reporta {41, -7}"
   :class: indent
   ```
::::

Al igual que en el proyecto Estudio de animación en la página anterior, el escenario tendrá que ser despejado y redibujado muchas veces para que el usuario pueda ver cada nuevo rectángulo cambiando de tamaño a medida que dibuje. El programa necesita una forma de almacenar todos los rectángulos que ya se han dibujado para que puedan volver a dibujarse junto con el rectángulo actual después de que cada etapa se borre.

:::::::{for-you-to-do}
5. Crea una variable global {var}`lista de rectángulos` para almacenar todos los rectángulos que se han dibujado.

6. Tu programa necesita una forma de saber si el usuario ha terminado de dibujar. Crea una variable global {var}`¿dibujo hecho?` que almacene un valor booleano (cualquiera de los dos `verdadero` o `falso`) para realizar un seguimiento de la fase del programa (dibujo o pintura).

   :::{todo}
   I don't think we need this. --MF, 9/10/18\
   Es inicialmente `false` pero cuando se presiona la barra espaciadora—que concluye la fase de dibujo—Se establece en `true`.
   :::

7. El programa también necesita una forma de dibujar un rectángulo dadas sus dos esquinas definitorias. Crea un bloque `dibujar rectángulo`, y prueba que dibuje correctamente un rectángulo con las esquinas de entrada.

   ```{image} ../../../../img/3-lists/draw-rectangle-with-stage.es.png
   :alt: "Escenario que muestra un rectángulo dibujado y el área de secuencias de comandos que muestra el guion: limpiar, dibujar rectángulo esquina 1: (esquina, x: (-139) y: (38)) esquina 2: (esquina, x: (41) y: (-7))"
   :class: indent
   :height: 300px
   ```

8. Utiliza los siete bloques y las cuatro variables que creaste para hacer un programa que:

   - recoja repetidamente los rectángulos hasta que el usuario termine la fase 1 (dibujo):

     - recopilando las coordenadas de la primera esquina cuando el usuario comienza a dibujar un rectángulo
     - recopilando, de manera repetida, las coordenadas de la segunda esquina y volviendo a dibujar ese rectángulo y todos los rectángulos anteriores hasta que el usuario suelte el ratón para terminar el rectángulo
     - almacenando las coordenadas finales de cada rectángulo para que puedan dibujarse de nuevo

   - utilice una tecla (como la tecla de espacio) para indicar a la computadora que cambie a la fase 2 (pintura) y, a continuación, rellene las áreas en las que se ha hecho clic

   ::::::{endnote}
   :::::{dropdown} Haz clic para obtener sugerencias sobre cómo crear este programa.
   ```{image} ../../../../img/icons/talk-with-your-partner.es.png
   :alt: "Habla con tu compañero"
   :class: imageRight
   ```

   ::::{div}
   :class: list-square

   - ¿Qué variables deben inicializarse? ¿Por qué?

   - ¿Cómo se puede detectar el estado del ratón? ¿Cómo se puede localizar el estado del ratón?

     :::{comment}
     **Brian**, how do you like this characterization of warp. I think it's only been in TIFs so far in the course. --MF, 9/10/18
     :::

   - Es posible que desees utilizar los bloques ![unificar](../../../../img/blocks/warp.es.png) y ![esconder](../../../../img/blocks/hide.es.png) para mejorar la eficiencia y la apariencia de tu programa. El bloque `unificar` permite que el dibujo se realice rápidamente, y`esconder` oculta el objeto.
   ::::
   :::::
   ::::::

   :::{todo}
   I thought about keeping some version of this, but I think it is not needed given the above. --MF, 9/9/18

   Se recomienda que primero escribas el algoritmo que detalla la secuencia de eventos en el programa y lo que debería suceder en cada caso antes de compilar el código real.
   :::
:::::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Crea una versión de tu programa Op Art que use polígonos.\
   <img src="../../../../img/3-lists/OpArt_img/PolyOpArt1.png" alt="Ejemplo 1 de Op Art con polígonos" height="200"> <img src="../../../../img/3-lists/OpArt_img/PolyOpArt2.png" alt="Ejemplo 2 de Op Art con polígonos" height="200"> <img src="../../../../img/3-lists/OpArt_img/PolyOpArt3.png" alt="Ejemplo 3 de Op Art con polígonos" height="200">

2. Crea una versión de tu programa Op Art que utilice círculos.\
   <img src="../../../../img/3-lists/OpArt_img/CircleOpArt2.png" alt="Ejemplo 1 de Op Art con círculos" height="200"> <img src="../../../../img/3-lists/OpArt_img/CircleOpArt.png" alt="Ejemplo 2 de Op Art con círculos" height="200"> <img src="../../../../img/3-lists/OpArt_img/CircleOpArt3.png" alt="Ejemplo 3 de Op Art con círculos" height="200">

3. Estudia las obras de artistas legendarios del arte óptico como [Victor Vasarely](https://www.google.com/search?q=Victor+Vasarely&tbm=isch) y [Bridget Riley](https://www.google.com/search?q=Bridget+Riley&tbm=isch) para tener una idea de lo que es posible en esta forma de arte.\
   <img src="../../../../img/3-lists/OpArt_img/Vasarely1.png" alt="Op Art de Vasarely #1" height="150"> <img src="../../../../img/3-lists/OpArt_img/Vasarely2.png" alt="Vasarely #2" height="150"> <img src="../../../../img/3-lists/OpArt_img/Riley1.jpeg" alt="Op Art de Riley #1" height="150"> <img src="../../../../img/3-lists/OpArt_img/Riley2.png" alt="Op Art de Riley #2" height="150"> <img src="../../../../img/3-lists/OpArt_img/Riley3.jpg" alt="Op Art de Riley #3" height="150">

4. Es posible automatizar completamente la fase de pintura utilizando el siguiente algoritmo:

   - por cada píxel de la pantalla, averigua dentro de cuántos rectángulos está dentro
   - colorea cada píxel de negro si el número es impar y blanco si el número es par (o viceversa)

   Para entender por qué funciona este algoritmo, usa papel y lápiz para aplicarlo a casos simples con pocos rectángulos superpuestos.\
   <img src="../../../../img/3-lists/OpArt_img/autoOpArt1.png" alt="Rectángulos superpuestos" height="200"><img src="../../../../img/3-lists/OpArt_img/autoOpArt2.png" alt="Rectángulos superpuestos enumerados" height="200"><img src="../../../../img/3-lists/OpArt_img/autoOpArt3.png" alt="Regiones superpuestas coloreadas" height="200">
:::
::::
