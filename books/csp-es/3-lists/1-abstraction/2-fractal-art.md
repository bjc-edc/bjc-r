# Arte fractal

:::{learn}
**En este proyecto**, anidarás bloques `repetir` dentro de bloques `repetir` para generar imágenes complejas.

```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/three-color-sierpinski.png
:alt: "Triángulo de color rojo con triángulos hijos de color azul y nietos de color verde"
:class: indent
:height: 300px
```
:::

:::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U3L1-ArteFractal"</span>![Crea un nuevo proyecto llamado U3L1-ArteFractal](../../../../img/icons/new-project-called.es.png)
   :::

2. Crea un guion que dibuje un triángulo rojo, duplícalo dos veces, modifica una copia para dibujar un triángulo azul de la mitad del tamaño del rojo y modifica la otra copia para dibujar un triángulo verde de la mitad del tamaño del azul.

   - Para duplicar una secuencia de comandos, haz clic con el botón derecho (o control-clic) en el primer bloque de la secuencia de comandos (en este caso, el bloque `repetir`) y elige "duplicar".
   - Luego cambia las entradas.

   ::::{endnote}
   :::{dropdown} Haz clic para ver un vídeo.
   ```{image} ../../../../img/1-introduction/duplicating-a-script.gif
   :alt: "duplicar un guion"
   :class: indent
   ```
   :::
   ::::

3. Prueba cada guion por separado para estar seguro de lo que hace. Luego limpia el escenario.

4. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Predice lo que sucederá cuando insertes la secuencia de comandos completa para el triángulo azul entre los bloques `mover` y `girar` del código para el triángulo rojo:

   ```{image} ../../../../img/1-introduction/two-color-sierpinski-code.png
   :alt: "repetir (3) {fijar color del lápiz a (rojo); mover (100) pasos; repetir (3) {fijar color del lápiz a (azul); mover (100) pasos; girar (120) grados}; girar (120) grados}"
   :class: indent
   ```

5. ```{image} ../../../../img/icons/pair-programming-swap.es.png
   :alt: "Intercambio de parejas"
   :class: imageRight
   ```

   Luego constrúyelo para ver qué hace.

6. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)¿Cuántas veces se ejecuta la instrucción `mover 50 pasos` y por qué?

7. Usando los guiones que tienes, encuentra una manera de hacer esta imagen. Usa Pasos visibles para ayudarte a resolver cualquier error.

   ```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/three-color-sierpinski.png
   :alt: "Triángulo de color rojo con triángulos hijos de color azul y nietos de color verde"
   :class: indent noshadow
   :height: 300px
   ```

   ::::{endnote}
   :::{dropdown} Haz clic para un recordatorio sobre Pasos visibles.
   ```{image} ../../../../img/2-complexity/VisualSteppinginFractal.gif
   :alt: "Animación que muestra cómo usar Pasos visibles en Snap!"
   :class: indent
   ```
   :::
   ::::

   ```{image} ../../../../img/icons/save-mini.png
   :alt: "Guarda tu trabajo"
   :class: imageRight
   ```
:::::

:::{if-time}
8. Si lo deseas, incrusta un triángulo más, de la mitad del tamaño del último, de la misma manera.

9. Examina este código sin ejecutarlo:

   ```{image} ../../../../img/2-complexity/blue-square-embedded-in-red-square.es.png
   :alt: "repetir (100) {fijar color del lápiz a (rojo); mover (100) pasos; repetir (4) {fijar color del lápiz a (azul); mover (50) pasos; girar (90) grados}; girar (90) grados}"
   :class: indent
   ```

   1. Predice cuántas formas azules dibujará.
   2. Intenta dibujar lo que producirá.
   3. Si se incrustara una copia más del guion básico dentro del azul, ¿cuántas copias de *esa* forma se dibujarían?
:::
