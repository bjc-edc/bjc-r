# Mondrian recursivo

:::{learn}
**En esta página**, utilizarás la recursividad para crear arte abstracto al estilo de Piet Mondrian. ![Actividades desafiantes](../../../../img/icons/tough-stuff.es.png)
:::

:::{todo}
PG: And, of course, I'd be inconsistent here if I said keep this, though I love the project. Here, too, I'd want to check the supports. I'm really not sure we've done enough to prepare students to be able to /do/ this with confidence and independence. Of course, it should be a challenge, but one that /we/ are confident they can manage. Otherwise, we're teaching them that they /can't/ program and that CS is really /not/ for them. If we're going to do pages 2-5 here, we need to have done much more earlier (which, of course, I think we /should/ do).\
Generic editing: I find the constantly flicking gifs enormously distracting, annoying and, frankly, show-offy. Two /static/ pictures—or three if we desperately need them—are enough. The constant motion is like these distracting pop-up ads, and serves only to show off how clever we all are. Please let us let the /students/ be the clever ones who show off /their/ creations without having to compete with ours.

- The image in #4 below should be a data-gifffered. --MF, 4/3/19

BH: See Paul's comment in the big red box.

- I agree with you both. --MF, 4/3/19
:::

:::::{for-you-to-do}
1. La recursividad no es solo para fractales. [Busca al pintor holandés Mondrian](https://duckduckgo.com/?q=mondrian&ia=images) para ver ejemplos de su obra.

::::{endnote}
:::{dropdown} ¿Por qué no son fractales?
Son como fractales en cuanto a que están hechos de pequeños cuadros del mismo tipo. Sin embargo, debido al uso de la aleatoriedad, los cuadros más pequeños no se parecen tanto al grande. Un fractal es "autosimilar", lo que significa que se parece exactamente a una parte de sí mismo.
:::
::::
:::::

Mondrian no usó una computadora, pero podemos usar la recursividad para *modelar* sus pinturas y crear imágenes similares. El caso base es un rectángulo con un borde negro alrededor de este. Eso es más complicado que cualquier caso base en el que has trabajado hasta ahora, así que utilizarás una abstracción llamada `rectángulo` para esconder el programa del dibujo del caso base.

```{image} ../../../../img/7-recursion/mondrian.jpg
:alt: "Cuadro de Mondrian creado con recursividad"
:class: indent noshadow
```

```{image} ../../../../img/7-recursion/mondrian-base-case-blue.png
:alt: "Caso base de Mondrian: un rectángulo azul con un borde negro"
:class: indent noshadow
```

:::::{for-you-to-do}
2. :::{comment}
   PG: There's no time to fix this now, but this is *so* scaffolded that the only work the student is left to do is *not* about the recursion. The recursion is harder here, but that's what the lesson should be about. Instead, learning about recursion is sidestepped. The student chooses numbers—an exercise in fractions—but never needs even to look at the structure and does no actual programming beyond the base case, a Unit 1 task. In revision, reverse the scaffolding. Also not clear why we have the scripts with hat blocks. This is all stuff the student can do.
   :::

   [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/7-recursion/U7L2-Mondrian.xml)

   El proyecto ya tiene parte del código y el programa que llama a `Mondrian` ya está configurado.

   ```{image} ../../../../img/7-recursion/set-colors.es.png
   :alt: "fijar (colores) a {lista(fijar color de lápiz a rojo), (fijar color de lápiz a amarillo), (fijar color de lápiz a azul), (fijar color de lápiz a blanco), (fijar color de lápiz a negro)}"
   :class: indent
   ```

   :::{endnote}
   Observa que esta es una lista de *programas*. En Snap *!* es muy importante saber utilizar el código como datos.
   :::

   Hay bloques escritos parcialmente para el caso base, `rectángulo`, y para el procedimiento recursivo completo, `Mondrian`.

   ```{image} ../../../../img/7-recursion/rectangle-block.es.png
   :alt: "rectángulo, ancho: (400) alto: (300)"
   :class: indent
   ```

   ```{image} ../../../../img/7-recursion/Mondrian-block.es.png
   :alt: "Mondrian, nivel: (5) ancho: (400) alto: (300)"
   :class: indent
   ```

   :::{endnote}
   Puede que necesite crear un programa que comience con `cuando se pulse la tecla (r)` para el rectángulo y otro con `cuando se pulse la tecla (m)` para el Mondrian. Puedes incluir un `limpiar` y la posición y la dirección inicial del objeto.
   :::

   También hay dos definiciones de bloques completas a continuación. Revisa ambas para entender lo que hacen.

   ```{image} ../../../../img/7-recursion/set-pen-to-paint.es.png
   :alt: "asignar el lápis para pintar con espesor: (espesor) { fijar tamaño del lápiz a (espesor) ejecutar (elemento (aleatorio) de (colores)) fijar (punta de lápiz plana) a (verdadero) }"
   :class: indent
   ```

   ```{image} ../../../../img/7-recursion/set-pen-to-line.es.png
   :alt: "fijar punta de lápiz para línea negra { fijar tamaño del lápiz a (5) fijar (brillo) del lápiz a (0) fijar (punta de lápiz plana) a (falso) }"
   :class: indent
   ```

3. Primero, termina de programar el caso base, el bloque `rectángulo`. Tu código debe

   - Pintar un rectángulo de un color aleatorio.
   - Dibujar un borde negro.

   Puedes hacerlo en el orden que prefieras, el que mejor funcione con tus algoritmos.

   ::::{endnote}
   :::{dropdown} ¿Cómo se pinta?
   Una forma de dibujar una línea de color es tomar el ancho o el alto del rectángulo como tamaño del lápiz.
   :::
   ::::

4. Depura errores; asegúrate que `rectángulo` está configurado correctamente. Cada vez que lo ejecutes, deberías obtener un rectángulo con uno de los cinco colores adentro y un borde negro.

   ```{image} ../../../../img/7-recursion/mondrian-base-case-blue.png
   :alt: "caso base de Mondrian: un rectángulo azul con un borde negro"
   :class: indent noshadow
   ```

   ```{image} ../../../../img/7-recursion/mondrian-base-case-yellow.png
   :alt: "caso base de Mondrian: un rectángulo amarillo con un borde negro"
   :class: indent noshadow
   ```

5. Programa `Mondrian` escribiendo el código de su caso base, que simplemente llama a `rectángulo`.

6. Ahora, programa el código para el caso recursivo. Tu código debería

   :::{sidenote}
   :size: big

   Sugerencia: Si tienes dos casos ligeramente diferentes que dependen de cuál de los dos valores {var}`ancho` y {var}`alto` sea más grande, puede que necesites crear un bloque `ayudante de Mondrian` como una abstracción para la parte en común.
   :::

   - Decidir cómo subdividir el rectángulo. Escoge un valor decimal aleatorio entre 0.2 y 0.8 y almacénalo en una variable; lo utilizarás más de una vez.
   - Dividir el rectángulo por el lado que sea más grande: el {var}`ancho` o el {var}`alto`.
   - Dibujar un `Mondrian` de nivel bajo en cada parte.

   ::::{endnote}
   El rango 0.2 a 0.8 garantiza que cada subdivisión sea lo suficientemente ancha para que se vea.

   :::{dropdown} ¿Cómo puedes obtener el negativo de un valor?
   Har varias maneras:

   ```{image} ../../../../img/7-recursion/neg-zero-minus.png
   :alt: "(0) - (valor)"
   :class: indent
   ```

   ```{image} ../../../../img/7-recursion/neg-1-times.png
   :alt: "(-1) × (valor)"
   :class: indent
   ```

   ```{image} ../../../../img/7-recursion/neg-of.png
   :alt: "(neg) de (valor)"
   :class: indent
   ```
   :::

   :::{dropdown} ¿Código con errores? Aquí hay algunas cosas que debes tener en cuenta.
   **Será más fácil pensar en tu código si `rectángulo` y `Mondrian` mantiene el mismo estado.** El objeto debería terminar en la misma posición y dirección que al principio. Verifica esto en cada parte del código (es decir, en `rectángulo` y en cada rama del `si` dentro de `Mondrian`).

   - Si alguna parte de tu código (como `rectángulo` o una rama de un `si`) gira, el objeto debería terminar mirando en la misma dirección en la que comenzó.
   - Es más difícil mantener tu código en el mismo estado si te desplazas a un lugar específico o giras en una dirección específica, como usar `ir a`, `asignar a x`, `asignar a y` o `apuntar en dirección`. En su lugar, usa bloques como `girar ↻`, `girar ↺`, y `mover` para que puedas deshacer estos cambios antes de salir de esa parte del código.
   :::

   :::{dropdown} Aquí tienes algunos consejos para situaciones específicas.
   - Si tienes dos llamadas recursivas a `Mondrian` en la misma parte del código, podría ayudarte en la depuración agregar un `pausar todo` justo antes de la segunda.
   - Si tu primera llamada recursiva mueve `ancho × fracción`, asegúrate que la segunda llamada se desplace a través de `ancho × (1 - fracción)`.
   - Si a veces rotas 90 grados antes de una llamada recursiva a `Mondrian`, es posible que necesites intercambiar {var}`ancho` y {var}`alto` en la llamada recursiva. Esto es posible pero puede resultar confuso al pensar en ello.
   :::
   ::::

   Cuando `Mondrian` funcione, debería producir imágenes como esta:

   ```{image} ../../../../img/7-recursion/mondrian-animation.gif
   :alt: "cuadros de Mondrian"
   :class: indent
   ```
:::::

:::::{if-time}
8. Hasta ahora en esta página, haz utilizado solo colores primarios (rojo, amarillo y azul), además de blanco y negro. Mondrian utilizó estos colores en la mayoría de sus pinturas geométricas, con uso de colores más suaves solo en algunas ocasiones. Pero ahora tú eres el artista y puedes usar colores diferentes si lo prefieres. ¿Por qué crees que Mondrian eligió estos colores intensos? Si lo deseas, realiza alguna investigación para averiguarlo.

   ::::{endnote}
   :::{dropdown} ¿No son los colores primarios el rojo, el *verde* y el azul?
   El color es complicado. Al mezclar diferentes colores de luz, como lo hace la pantalla de tu computadora, se utilizan rojo, verde y azul. Pero al mezclar colores de *pintura*, se utilizan rojo, amarillo y azul como colores primarios.
   :::
   ::::

9. Realiza una comparación cuidadosa entre las pinturas de tu programa y las de Mondrian. ¿Qué tan fiel es este algoritmo (dividir un rectángulo y dividir cada pieza recursivamente) a la forma en que Mondrian usaba líneas para dividir su lienzo? La elección aleatoria de color en cada rectángulo a veces utiliza el mismo color en rectángulos contiguos. ¿Es algo que observas en el trabajo de Mondrian? Piensa en cómo tu programa podría mejorarse. Es decir, para cada problema que notes, ¿qué cambios específicos en el código ayudarían?
:::::

Estas pinturas geométricas surgieron hacia el final de la carrera de Mondrian. Comenzó pintando paisajes realistas y gradualmente se movió hacia una mayor abstracción con el tiempo. Para conocer más sobre la diversidad del trabajo de Mondrian, lee [este artículo de Wikipedia](https://es.wikipedia.org/wiki/Piet_Mondrian).
