# Laboratorio 1: Árboles

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 3**](1-trees/3-tree-input-self-check.md#self-check-1)
:::

```{image} ../../../img/7-recursion/tree-level5.jpg
:alt: "Un árbol con tronco y cuatro niveles de ramas"
:class: imageRight
```

Si se dibuja esta imagen, ¿qué número debe estar en la ranura de entrada {var}`nivel`?

En otras palabras, ¿qué va en el espacio en blanco del código anterior para hacer esta imagen?

:::{choice} **6**
¿Cuántos tamaños diferentes de segmento de línea hay en la imagen?
:::

:::{choice} **1**
¿Cuántos tamaños diferentes de segmento de línea hay en la imagen?
:::

:::{choice} **5**
:correct:

¡Bien! De hecho, hay cinco niveles diferentes presentes en el árbol.
:::

:::{choice} **4**
¿Cuántos tamaños diferentes de segmento de línea hay en la imagen?
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 3**](1-trees/3-tree-input-self-check.md#self-check-2)
:::

¿Qué sucedería si cambiara el {var}`tamaño` de entrada a -100?

:::{choice} **El programa nunca dejará de ejecutarse y se dibujarán muchas ramas diferentes.**
El programa se detendrá. Intente ejecutar la función paso a paso utilizando las entradas proporcionadas.
:::

:::{choice} **Nunca dejará de funcionar y solo se dibujará una sola rama.**
El programa se detendrá. Intente ejecutar la función paso a paso utilizando las entradas dadas.
:::

:::{choice} **Funcionará como si el {var}`tamaño` fuera +100.**
No exactamente. ¿Qué sucede cuando conectamos un valor negativo al bloque `mover`?
:::

:::{choice} **La imagen se volteará al revés, pero por lo demás tendrá el mismo aspecto.**
:correct:

¡Bien! Ingresar valores negativos en el bloque de movimiento hará que el objeto se mueva *hacia atrás*.
:::

:::{choice} **No se dibujará nada.**
Algo se dibujará. Intente ejecutar la función paso a paso utilizando las entradas proporcionadas.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 3**](1-trees/3-tree-input-self-check.md#self-check-3)
:::

¿Qué sucedería si cambiara el {var}`nivel` de entrada a -4?

:::{choice} **El programa nunca dejará de ejecutarse, pero dibujará un árbol que parece un árbol con ramas cada vez más pequeñas.**
Es cierto que el programa nunca dejará de funcionar. Intente recorrer el código paso a paso para ver exactamente lo que dibuja.
:::

:::{choice} **Nunca dejará de correr y la imagen será una espiral hacia la izquierda con el objeto dando vueltas en el aire.**
:correct:

¡Correcto! La función nunca llegará al caso `nivel = 1`, y solo realizará la llamada de la rama izquierda a sí misma.
:::

:::{choice} **Funcionará como si el {var}`nivel` fuera +4.**
¿Llegará alguna vez la recursividad al nivel 1?
:::

:::{choice} **La imagen se volteará al revés, pero por lo demás tendrá el mismo aspecto.**
¿La entrada {var}`nivel` afecta los bloques `mover`?
:::

:::{choice} **No se dibujará nada.**
Algo se dibujará.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 4**](1-trees/4-tree-variations-self-check.md#self-check-1)
:::

```{image} ../../../img/7-recursion/tree-variation-slanted.jpg
:alt: "Árbol con tronco y cuatro niveles de ramas inclinadas hacia la izquierda"
:class: imageRight noshadow
```

¿Qué ha cambiado en el código?

:::{choice} **La cantidad de giro entre ramas.**
:correct:

¡Magnífico!
:::

:::{choice} **El factor de escala (cuánto disminuye la longitud cada vez).**
Observa cómo las ramas ahora están inclinadas de manera diferente a las de la imagen original.
:::

:::{choice} **Se añadieron llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
Todavía hay el mismo número de ramas en cada etapa.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 4**](1-trees/4-tree-variations-self-check.md#self-check-2)
:::

```{image} ../../../img/7-recursion/tree-variation-extra-branches.jpg
:alt: "Árbol con cuatro ramas en lugar de dos que se dividan en cada nivel"
:class: imageRight noshadow
```

¿Qué ha cambiado en el código?

:::{choice} **La cantidad de giro entre ramas.**
Cambiamos los ángulos aquí, pero esos no son los únicos cambios que hicimos. ¿De dónde vienen esas ramas adicionales?
:::

:::{choice} **El factor de escala (cuánto disminuye la longitud cada vez).**
Las longitudes de las ramas se ven bastante similares a las originales.
:::

:::{choice} **Agregamos llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
:correct:

¡Correcto! Ahora hay cinco llamadas recursivas (ramas).
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 4**](1-trees/4-tree-variations-self-check.md#self-check-3)
:::

```{image} ../../../img/7-recursion/tree-variation-longer-and-longer-branches.jpg
:alt: "Árbol con ramas cada vez más alargadas"
:class: imageRight noshadow
```

¿Qué ha cambiado en el código?

:::{choice} **La cantidad de giro entre ramas.**
Las longitudes de las ramas se ven bastante similares a las originales.
:::

:::{choice} **Cambiamos el factor de escala (cuánto disminuye la longitud cada vez).**
:correct:

¡Correcto! En cada etapa, las ramas se alargan.
:::

:::{choice} **Se añadieron llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
Hay el mismo número de ramas y los ángulos no han cambiado.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 4**](1-trees/4-tree-variations-self-check.md#self-check-4)
:::

```{image} ../../../img/7-recursion/tree-variation-same-size-branches.jpg
:alt: "Árbol con ramas del mismo tamaño"
:class: imageRight noshadow
```

¿Qué ha cambiado en el código?

:::{choice} **La cantidad de giro entre sucursales.**
Los ángulos se ven bastante similares a los originales.
:::

:::{choice} **El factor de escala (cuánto disminuye la longitud cada vez).**
:correct:

¡Correcto! En cada etapa, las ramas se mantienen del mismo largo, en lugar de encogerse.
:::

:::{choice} **Se añadieron llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
Hay el mismo número de ramas y los ángulos no han cambiado.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 4**](1-trees/4-tree-variations-self-check.md#self-check-5)
:::

```{image} ../../../img/7-recursion/tree-variation-right-angle-branches.jpg
:alt: "Árbol con ramas con el ángulo correcto"
:class: imageRight noshadow
```

¿Qué ha cambiado en el código?

:::{choice} **La cantidad de giro entre cada sucursal.**
:correct:

¡Correcto! Los ángulos de giro son de 90 grados en este caso.
:::

:::{choice} **El factor de escala (cuánto disminuye la longitud cada vez).**
Es un poco difícil saberlo, pero el factor de escala es el mismo que el original.
:::

:::{choice} **Se añadieron llamadas recursivas adicionales a la función y otras cosas de ángulo para que todo funcione.**
Hay el mismo número de ramas en este árbol.
:::
::::
