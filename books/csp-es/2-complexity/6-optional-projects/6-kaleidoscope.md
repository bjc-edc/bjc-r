# Hacer un caleidoscopio

:::{learn}
**En este proyecto**, crearás una aplicación que te permita dibujar como un caleidoscopio.

```{image} ../../../../img/1-introduction/topic1-kaleidoscope.gif
:alt: "Actividad caleidoscopio"
:class: indent
```
:::

Un objeto sigue al ratón. Otros tres objetos reflejan el movimiento de ese objeto de formas ligeramente diferentes.

::::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U2-Caleidoscopio"</span>![Crea un nuevo proyecto llamado U2-Caleidoscopio](../../../../img/icons/new-project-called.es.png)
   :::

2. ```{image} ../../../../img/2-complexity/draggable-check-box.es.png
   :alt: "casilla arrastrable marcada"
   :class: imageRight
   ```

   Primero, crea y prueba el código para hacer que el primer objeto siga al puntero y dibuje una línea que siga su ruta.

   1. Usa un *evento* para activar el comportamiento del caleidoscopio para que los usuarios no tengan que abrir cada objeto y hacer clic en cada secuencia de comandos para iniciar el dibujo.
   2. Haz que el objeto se dibuje solo cuando el ratón esté presionado (deberás desmarcar la casilla "arrastrable" para que Snap!&nbsp;no crea que estás tratando de arrastrar el objeto cuando haces clic).

   ::::{endnote}
   :::{dropdown} ¿Necesitas un recordatorio sobre cómo hacer que el primer objeto siga al ratón, detectar un evento o dibujar solo cuando el ratón está pulsado?
   Aprendiste cómo hacer que el objeto siga al ratón en [Unidad 1 Laboratorio 5 Página 1: Seguir al puntero de tu ratón](../../1-introduction/5-follow-the-leader/1-following-sprites.md). Aprendiste a detectar un evento en [Unidad 1 Laboratorio 1 Página 2: Programar un juego](https://bjc.edc.org/bjc-r/cur/programming/1-introduction/1-building-an-app/2-start-your-first-snap-app.es.html?topic=nyc_bjc%2F1-intro-loops.es.topic&course=bjc4nyc.es.html&novideo&noassignment). Y aprendiste a dibujar solo cuando el ratón está presionado usando `si / sino` con `¿ratón pulsado?` en[Unidad 2 Laboratorio 3 Página 1: ¿Qué es un predicado?](../3-predicates/1-what-is-predicate.md).
   :::
   ::::

3. Crea un segundo objeto que refleje el movimiento del primero.

   :::::{endnote}
   Una forma de crear el segundo objeto es duplicar el primero y modificarlo. Haz clic derecho en el botón de objeto en el corral de objetos (en la parte inferior derecha de la ventana Snap!) y selecciona "duplicar" en el menú contextual que aparece. El nuevo objeto tendrá los mismos scripts que el original, por lo que la duplicación es más fácil que crear nuevos objeto desde cero.

   ::::{dropdown} ¿Necesitas una pista sobre cómo hacer que el segundo objeto refleje el primero?
   Necesitarás que el segundo objeto *cualquiera* vaya a la misma posición *x* y la posición inversa *y* *o* para ir a la posición *x* inversa y la misma posición *y*.

   :::{dropdown} ¿Necesitas otra pista?
   Usa ![(-1) × (ratón x)](../../../../img/2-complexity/inverse-mouse-x.es.png) en el interior ![ir a x: () y: ()](../../../../img/blocks/go-to-x-y-full-size.es.png).
   :::
   ::::
   :::::

4. Prueba tu código y depura cualquier problema.

   :::{endnote}
   Es posible que desees utilizar un evento (como presionar la tecla "c") para indicarle al programa que borre el escenario y detenga todos los guiones. Esto facilitará las pruebas y la depuración.
   :::

5. Crea dos objetos más que reflejen los dos que tienes.

   :::{endnote}
   Si tu segundo objeto reflejó el primero horizontalmente, entonces los objetos tercero y cuarto deberían reflejarlos verticalmente, y viceversa.
   :::
::::::

::::{if-time}
6. Experimenta con algunas de las siguientes ideas o inventa tus propios cambios en el caleidoscopio.

   - Cambia los lápices:

     :::{sidenote}
     :size: big

     Aprendiste sobre `fijar el color del lápiz a` y `fijar el tamaño del lápiz` en [Unidad 1 Laboratorio 3 Página 1: Explorar el movimiento](../../1-introduction/3-drawing/1-exploring-motion.md).
     :::

     - Agrega algunos colores.
     - Ajusta los tamaños de las lápices.

   - Crea más objetos:

     - Agregue nuevos objetos que usen `ratón x` como entrada *y* y `ratón y` como entrada *x*.
     - Agregue nuevos objetos que se muevan a cierta distancia de otro objeto.

   - Crea tus propias variaciones.
::::
