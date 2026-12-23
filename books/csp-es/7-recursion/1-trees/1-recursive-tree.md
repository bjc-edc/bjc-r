# El árbol recursivo

:::{learn}
**En esta práctica de laboratorio**, construirás un programa para dibujar árboles que utiliza la recursión para dibujar las ramas creando árboles cada vez más pequeños.

**En esta página**, explorarás la anidación del código para árboles dentro del código para árboles.
:::

El patrón de ramificación de muchas plantas tiene una estructura **fractal**: las partes más pequeñas son como copias en miniatura de la planta completa.

{anchor}`vocab-1`

:::{vocab}
\: **Fractal**

Un **fractal** es un patrón repetido infinito formado por copias (o ligeras variaciones) de la misma forma. En esta imagen, la rama verde tiene (esencialmente) la misma forma que la imagen completa.
:::

```{image} ../../../../img/7-recursion/greentree.gif
:alt: "árbol fractal"
:class: indent noshadow
```

::::{for-you-to-do}
1. :::{div}
   :class: newProject

   <span class="text">"U7L1-árbol"</span>![Comienza un proyecto nuevo llamado U7L1-Árbol](../../../../img/icons/new-project-called.es.png)
   :::

2. Construyendo el primer nivel:

   1. Cree un bloque `árbol 1`. Parece sencillo, pero pronto se volverá más complicado.

      ```{image} ../../../../img/7-recursion/tree1.es.png
      :alt: "árbol 1 tamaño:(tamaño#){mover(tamaño) pasos; mover(-1*tamaño) pasos}"
      :class: indent
      ```

   2. Apunta el objeto hacia arriba, baja el lápiz y ejecuta. Deberías obtener un resultado como este:![árbol 1 tamaño:(50)](<../../../../img/7-recursion/tree-1(50).es.png>).

      ```{image} ../../../../img/7-recursion/tree-level1.png
      :alt: "resultado de árbol 1: dibujo del tronco del árbol"
      :class: indent noshadow
      ```

   3. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) ¿Dónde comienza tu objeto? ¿En qué dirección está mirando? ¿Dónde se detiene?

3. :::{sidenote}
   Usar `árbol 1` para dibujar las ramas en `árbol 2` es usar *abstracción*.
   :::

   Construye un bloque `árbol 2` que utilice `árbol 1` como sus ramas.

   :::{div}
   :class: indent borderless-table two-col

   ```{image} ../../../../img/7-recursion/tree2.es.png
   :alt: "árbol2 tamaño:(tamaño#){mover(tamaño) pasos; girar (25) grados; árbol 1 tamaño:(tamaño*0.65); girar (25) grados; girar (35) grados; árbol 1 tamaño:(tamaño*0.85); girar (35); move(-1*tamaño) pasos}"
   :class: indent
   ```

   ![Tamaño del árbol 1:(50)](<../../../../img/7-recursion/tree-2(50).es.png>)

   ```{image} ../../../../img/7-recursion/tree-level2.jpg
   :alt: "tree 2 result: Trunk of tree and two branches drawn"
   :class: noshadow
   ```
   :::

4. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png)Describe exactamente la posición y la dirección del objeto cuando el primer `árbol 1` deja de ejecutarse. ¿Por qué es esencial para que funcione `árbol 2`?
::::

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Transparencia del estado**

**Transparencia del estado** (*state transparency*): volver a poner todo (objeto, lápiz, etc.) exactamente como estaba cuando comenzaste, es importante cuando los bloques dependen de otros bloques. Por lo general, esto significa devolver el objeto a la misma posición y dirección, y el lápiz al mismo color y tamaño que tenían.
:::

:::::{for-you-to-do}
5. Haz un bloque `árbol 3` que use el bloque `árbol 2` como ramas.

   ::::{endnote}
   Haz clic con el botón derecho del ratón (o control-clic en Mac) sobre un bloque para "duplicarlo" o "renombrarlo" para hacer estas tareas más rápido. Haz clic para mostrar un ejemplo.

   :::{dropdown} Haz clic para mostrar un ejemplo.
   ```{image} ../../../../img/7-recursion/dup-and-relabel.gif
   :alt: "opción del menú para duplicar y renombrar"
   :class: indent
   ```
   :::
   ::::

6. Haz un bloque `árbol 4` que use el bloque `árbol 3` como ramas.

7. Si lo deseas, crea un bloque `árbol 5` que utilice el bloque `árbol 4`. Al ejecutar ![árbol 5 tamaño:(50)](<../../../../img/7-recursion/tree-5(50).es.png>) debería producir un resultado como este:

   ```{image} ../../../../img/7-recursion/tree5.png
   :alt: "resultado de árbol 5: árbol con tronco y ramas"
   :class: indent noshadow
   ```

   ```{image} ../../../../img/icons/save-now.es.png
   :alt: "Es un buen momento para guardar tu trabajo"
   :class: imageRight
   ```
:::::

Todos estos bloques se ven esencialmente iguales excepto que `árbol 5` usa `árbol 4`, mientras que `árbol 4` usa `árbol 3`, y así sucesivamente. Entonces tiene sentido preguntarse si podemos reemplazar todos estos bloques con un solo bloque `árbol`, usando una variable para el número que cambia.

{anchor}`vocab-3`

::::{vocab}
:size: full

\: **Recursividad**

Usar un bloque dentro de sí mismo se llama **recursividad** (*recursion*).

:::{endnote}
Aprendiste sobre la recursividad en [Unidad 3 Laboratorio 1 Página 3: Usar la abstracción para anidar triángulos](course:csp/lists/abstraction/fractal-art-recursive).
:::
::::

:::{for-you-to-do}
8. Esta es la idea general para la versión *recursiva* de `árbol`. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) ¿Cuáles son las diferencias entre este programa de árbol recursivo y el código para `árbol 2` y `árbol 3`, y por qué se necesitan estas diferencias?

   ```{image} ../../../../img/7-recursion/tree-nobase.es.png
   :alt: "árbol nivel:(nivel#) tamaño:(tamaño#){mover(tamaño) pasos; girar (25) grados; árbol nivel:(nivel-1) tamaño:(tamaño*0.65); girar (25) grados; girar(35) grados; árbol nivel:(nivel-1) tamaño:(tamaño*0.85); girar (35); mover(-1*tamaño) pasos}"
   :class: indent
   ```

9. Esto es lo que ocurre si ejecutas `árbol, nivel: 9 tamaño: 50`.

   ```{image} ../../../../img/7-recursion/treebug.gif
   :alt: "dibujo de árbol sin fin, estancado en una sola rama"
   :class: indent noshadow
   ```

   Aún no funciona. Intenta depurar el programa y ejecutarlo por ti mismo. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) ¿Qué está yendo mal?
:::
