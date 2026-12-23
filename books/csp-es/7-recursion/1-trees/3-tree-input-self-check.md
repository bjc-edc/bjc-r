# Autoevaluación: Entradas de `árbol`

:::{learn}
**En esta página**, considerarás cómo impactan los cambios a los argumentos de las entradas de `árbol` en el dibujo resultante.
:::

:::{todo}
PG: The rest of this feels like forced extension rather than expansion through new examples. Expansion allows kids to abstract out the general principles.
:::

Cada una de estas preguntas se refiere a esta versión del bloque `árbol` y este programa que lo llama. Observe el espacio en blanco en la ranura de entrada `árbol` {var}`nivel` en el programa de llamada. Dentro del programa `árbol`, hemos cambiado los ángulos de giro y los factores de escala de tamaño para que las ramas izquierda y derecha sean iguales, para que las imágenes de los árboles sean más fáciles de entender.

```{image} ../../../../img/7-recursion/quiztree.es.png
:alt: "nivel de árbol:(nivel#) tamaño:(tamaño#){si(nivel=1){mover(tamaño) pasos; mover(-1*tamaño) pasos}sino{mover(tamaño) pasos; girar (15) grados; nivel de árbol:(nivel-1) tamaño:(tamaño*0.75); girar(15) grados; girar(15) grados; nivel de árbol:(nivel-1) tamaño:(tamaño*0.75); girar (15); mover(-1*tamaño) pasos}}"
:class: indent
```

```{image} ../../../../img/7-recursion/tree-size-100-call.es.png
:alt: "ir a x:(0) y:(-140); borrar; apuntar en dirección(0); bajar lápiz; nivel de árbol:( ) tamaño:(100)"
:class: indent
```

:::::{for-you-to-do}
1. {anchor}`self-check-1`

   ::::{self-check}
   ```{image} ../../../../img/7-recursion/tree-level5.jpg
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

2. {anchor}`self-check-2`

   ::::{self-check}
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

3. {anchor}`self-check-3`

   ::::{self-check}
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

4. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)¿Cómo cambiarías la definición de `árbol` para que no se quede estancado en un bucle infinito incluso con una entrada negativa para {var}`nivel`?
:::::
