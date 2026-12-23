# Hacer variaciones a tu árbol

:::{todo}
[Comments and request by Tim Matthies at Piazza](https://piazza.com/class/h8yx482idav52y?cid=1993) about how to improve this page such as including animated gifs for each task and also a [suggested solution file](<https://snap.berkeley.edu/snapsource/snap.html#present:Username=tmatthies&ProjectName=1718%20U7L1p5%20Trees%20in%20a%20Forest%20Vary%20Your%20Tree%20(solution%20file)>).
:::

:::{learn}
**En esta página**, experimentarás con libertad el procedimiento de `árbol` para descubrir cómo puedes modificar la apariencia del resultado.

```{image} ../../../../img/7-recursion/thicktree.png
:alt: "árbol con tronco grueso"
:class: indent
```

![un quinto árbol aleatorio con longitudes y ángulos de ramas aleatorios](../../../../img/7-recursion/random-tree5.jpg)
:::

:::{todo}
I think this should be an optional page or perhaps since our "safe to skip" language isn't as relevant after the exam, this should be an optional project at the end of the unit. --MF, 4/3/19
:::

:::::{for-you-to-do}
1. ¡Experimenta! Intenta hacer variaciones a tu árbol de las siguientes maneras:

   - Cambia el ángulo de giro.
   - Cambia el factor de escala.
   - Cambia el número de sucursales en cada nivel
   - Cambia la estructura de ramificación . Por ejemplo, los árboles pueden tener ramas a lo largo del tronco <img src="../../../../img/7-recursion/tree-with-five-branches.png" alt="árbol con dos ramas en lugares diferentes a lo largo del tronco y tres ramas en la parte superior" height="150"> o incluso un tronco doblado <img src="../../../../img/7-recursion/tree-with-bent-trunk.png" alt="Árbol con tronco que se inclina hacia la derecha 5 grados en cada lugar donde emergen las ramas" height="165">.

   ::::{todo}
   Brian thinks this is useless and confusing.

   :::{endnote}
   Cuando usas estructuras más complicadas o doblas el tronco, devolver el objeto a su posición original (mantener la transparencia del estado) se vuelve más molesto. En lugar de deshacer cada movimiento y girar paso a paso, puede registrar la posición inicial de esta manera

   ![variables de programa(estado de objeto); asignar a (estado de objeto) el valor (0); fijar color de lápiz a (marrón)](../../../../img/7-recursion/set-sprite-state.es.png)

   usando un bloque como este

   ![posición y dirección del objeto {reportar(lista{posición x, posición y, dirección})}](../../../../img/7-recursion/sprite-pos-and-direction.es.png)

   y construye un bloque ![devolver objeto (estado del objeto)](../../../../img/7-recursion/return-sprite.es.png) que devuelve el objeto a su posición original.
   :::
   ::::

2. Cambia el grosor del lápiz de un nivel a otro, de modo que el tronco sea muy grueso y las hojas delgadas.

   ![árbol con tronco grueso](../../../../img/7-recursion/thicktree.png)

3. Haz un tronco marrón y ramas y hojas verdes.

   :::{sidenote}
   No tienes que conseguir que sea exactamente como en el de la imagen.
   :::

   ```{image} ../../../../img/7-recursion/leafytree.png
   :alt: "árbol realista"
   :class: indent
   ```

   :::{endnote}
   Probablemente hayas encontrado las hojas verdes más difíciles de depurar que el grosor variable. ¿Qué salió mal al dibujar las hojas verdes? ¿Por qué no surgió el mismo problema para el grosor?
   :::
:::::

::::{if-time}
4. Haz que elección de ángulos y/o factores de escala sea aleatoria. Aquí tienes unos ejemplos:

   :::{div}
   :class: center

   ![un árbol aleatorio con longitudes y ángulos de ramas al azar](../../../../img/7-recursion/random-tree1.jpg) ![un segundo árbol aleatorio con longitudes y ángulos de ramas al azar](../../../../img/7-recursion/random-tree2.jpg) ![un tercer árbol aleatorio con longitudes y ángulos de ramas al azar](../../../../img/7-recursion/random-tree3.jpg)
   :::

   :::{div}
   :class: center

   ![un cuarto árbol aleatorio con longitudes y ángulos de ramas al azar](../../../../img/7-recursion/random-tree4.jpg) ![un quinto árbol aleatorio con longitudes y ángulos de ramas al azar](../../../../img/7-recursion/random-tree5.jpg) ![un sexto árbol aleatorio con longitudes y ángulos de ramas al azar](../../../../img/7-recursion/random-tree6.jpg)
   :::

5. Haz un bosque plantando árboles variados al azar en el escenario.

   ```{image} ../../../../img/7-recursion/forest.png
   :alt: "bosque de árboles"
   :class: indent
   ```
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. En la naturaleza, la gravedad afecta la forma en que crecen las plantas. Aquí hay un ejemplo del árbol fractal que usa un bloque de `gravity` para pesar las ramas más o menos como lo haría la gravedad. La estructura de ramificación de este árbol se parece así: <img src="../../../../img/7-recursion/tree-with-bent-trunk.png" alt="árbol con tronco que se dobla hacia la derecha 5 grados en cada lugar donde emergen las ramas" height="165">. La siguiente imagen muestra lo que sucede cuando agregamos gravedad. Experimenta con esta idea o trabaja en cualquier alternativa que encuentres interesante y hermosa.

   ```{image} ../../../../img/7-recursion/tree-with-gravity.jpg
   :alt: "árbol con gravedad"
   :class: indent
   ```

   ```{image} ../../../../img/7-recursion/gravity-block.es.png
   :alt: "gravedad(fuerza#){apuntar en dirección(dirección+sseno de (dirección)*fuerza)}"
   :class: indent
   ```
:::
::::
