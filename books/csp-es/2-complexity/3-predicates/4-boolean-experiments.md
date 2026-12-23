# Experimentos de expresiones booleanas

:::{learn}
**En esta página**, combinarás las expresiones booleanas con las imágenes que esas expresiones ayudaron a crear.
:::

::::{for-you-to-do}
1. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) Lee este guion detenidamente, convérsalo con tu compañero y asegúrate que comprendes por qué el guion produce esa imagen en el escenario:

   ```{image} ../../../../img/2-complexity/dotscript.es.png
   :alt: "borrar subir lápiz por siempre { ir a (cualquier posición) si (ratón x < ratón y) { fijar color de lápiz a violeta } sino { fijar color de lápiz a naranja } hacer un punto }"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/y-gtr-x.png
   :alt: "Imagina una elevación de 45 grados hacia la derecha que atraviesa el centro del escenario. El área de arriba a la izquierda es violeta hasta el centro del escenario. El área de abajo a la derecha es naranja."
   :class: indent
   ```

2. Cambiar la expresión booleana del bloque `si` hará que cambie la imagen. Discute por qué la expresión ![(ratón x > 0) y (distancia a manzana> 100)](../../../../img/2-complexity/apple-script.es.png) genera esta imagen:

   ```{image} ../../../../img/2-complexity/apple.png
   :alt: "Hay una manzana en el centro. Todo el área a la izquierda es naranja, hay un círculo alrededor de la manzana. Lo demás es violeta."
   :class: indent
   ```

3. {ap-standard}`AAP-2.E parte b, AAP.-2.C`

   Relaciona las expresiones booleanas con las imágenes. Hay más expresiones que imágenes.

   :::{div}
   :class: list-upper-alpha

   1. ![ratón x < -100](../../../../img/2-complexity/x-lt--100-script.es.png)
   2. ![ratón x < 100](../../../../img/2-complexity/x-lt-100-script.es.png)
   3. ![ratón x + ratón y < 100](../../../../img/2-complexity/x+y-lt-100-script.es.png)
   4. ![ratón y > -100](../../../../img/2-complexity/y-gt--100-script.es.png)
   5. ![ratón y < (-100 - ratón x)](../../../../img/2-complexity/x+y-lt--100-script.es.png)
   6. ![ratón y < -100](../../../../img/2-complexity/y-lt--100-script.es.png)
   7. ![distancia a manzana > 100](../../../../img/2-complexity/dist-gt-100-script.es.png)
   8. ![ratón x > -100](../../../../img/2-complexity/x-gt--100-script.es.png)
   9. ![ratón y > (100 - ratón x)](../../../../img/2-complexity/x+y-gt-100-script.es.png)
   10. ![(ratón x * ratón y) > 0](../../../../img/2-complexity/xy-gt-0-script.es.png)
   11. ![(ratón x + ratón y) > -100](../../../../img/2-complexity/x+y-gt--100-script.es.png)
   12. ![(ratón x * ratón y) < 0](../../../../img/2-complexity/xy-lt-0-script.es.png)
   13. ![ratón y > ((ratón x ^ 2) / 100)](../../../../img/2-complexity/quadratic.es.png)
   14. ![ratón y > -ratón x O ratón x > 0](../../../../img/2-complexity/y-minus-x-or-x-gt-0.es.png)
   15. ![ratón y < 100](../../../../img/2-complexity/y-lt-100-script.es.png)
   16. ![ratón y > 100](../../../../img/2-complexity/y-gt-100-script.es.png)
   :::

   :::{div}
   :class: horizontal

   1. ![Escenario dividido en cuatro partes por sus ejes x e y. Los cuadrantes a la izquierda arriba y a la derecha abajo son naranjas, los cuadrantes a la derecha arriba y a la izquierda abajo son violentas.](../../../../img/2-complexity/xy-gt-0.png)
   2. ![Barra vertical estrecha a la izquierda del escenario es de color violeta, el resto del escenario es naranja.](../../../../img/2-complexity/x-lt--100.png)
   3. ![Una manzana en el centro del escenario con un círculo naranja alrededor de ella. El resto del escenario es violeta.](../../../../img/2-complexity/dist-gt-100.png)
   4. ![Barra vertical estrecha naranja en el lado izquierdo del escenario, el resto del escenario es violeta.](../../../../img/2-complexity/x-gt-100.png)
   5. ![Escenario dividido en cuartos por sus ejes x e y. La parte superior izquierda y la inferior derecha son violetas, la superior derecha y la inferior izquierda son naranjas.](../../../../img/2-complexity/xy-lt-0.png)
   6. ![Barra horizontal estrecha naranja en la parte superior del escenario, el resto del escenario es violeta.](../../../../img/2-complexity/y-lt-100.png)
   7. ![Manzana en el centro del escenario. El área alrededor de la manzana en el lado izquierdo entre el sur (hacia abajo) y el noroeste (hacia arriba y a la izquierda) es naranja. El área entre el sur y el noroeste, pero en el lado derecho es violeta.](../../../../img/2-complexity/dir-to-apple-gt-135.png)
   8. ![Barra horizontal estrecha naranja en la parte inferior del escenario, el resto del escenario es violeta.](../../../../img/2-complexity/y-gt--100.png)
   9. ![El interior de una parábola que toca el centro del escenario y se abre hacia arriba es de color violeta. El área debajo de la parábola es naranja.](../../../../img/2-complexity/parabola.png)
   10. ![Imagina una línea de 45 grados que desciende de izquierda a derecha. La línea golpea el borde izquierdo del escenario, no exactamente en la esquina superior; golpea el borde inferior del escenario aproximadamente a 2/3 del camino desde la izquierda. El área debajo y a la izquierda de esta línea es violeta; el área encima y a la derecha es naranja.](../../../../img/2-complexity/x+y-lt--100.png)
   11. ![Una estrecha barra horizontal de color violeta en la parte superior del escenario, el resto del escenario es de color naranja.](../../../../img/2-complexity/y-gt-100.png)
   :::

4. Compara las respuestas con otra pareja de estudiantes y resuelve cualquier desacuerdo.

5. En papel, dibuja los dibujos de las expresiones que no emparejaste con los dibujos del problema anterior (sin usar Snap!).

6. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/2-complexity/U2L3-Dots.es.xml)

7. {ap-standard}`AAP-2.F parte a`

   Inventa expresiones booleanas que puedas conectar al guion de imágenes-de-puntos para generar estas imágenes:

   :::{div}
   :class: horizontal

   1. ![El escenario es mayoritariamente de color violeta, excepto por un rectángulo naranja y alto en el borde derecho, que no llega hasta arriba (así que hay violeta encima).](../../../../img/2-complexity/x-lt-100-or-y-gt-100.png)
   2. ![El escenario es mayoritariamente de color naranja, excepto por un rectángulo violeta y ancho en la esquina superior izquierda, que se extiende aproximadamente 2/3 del camino hacia la derecha.](../../../../img/2-complexity/x-lt-100-and-y-gt-100.png)
   3. ![Imagina una línea de 45 grados que se inclina hacia arriba de izquierda a derecha. La línea golpea el borde izquierdo del escenario casi en la parte inferior y golpea el borde superior alrededor de 2/3 del camino desde la izquierda hacia la derecha. El área por encima y a la izquierda de esta línea es violeta; el área por debajo y a la derecha es naranja.](../../../../img/2-complexity/x-y-lt--100.png)
   :::
::::
