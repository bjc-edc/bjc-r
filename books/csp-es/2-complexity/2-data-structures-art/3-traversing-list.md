# Comprobación de cada respuesta del cuestionario

:::{learn}
**En esta página,** completarás tu aplicación de prueba usando un nuevo bloque que recorre una lista:

```{image} ../../../../img/2-complexity/for-each-(item)-of().es.png
:alt: "para cada (elemento) de(){}"
:class: indent
```
:::

Si aún no está abierto, abre tu proyecto U2L2-Prueba.

::::{dialogue}
:::{div}
:class: stagedir

Los estudiantes están considerando cómo usar un tipo de datos abstractos mientras desarrollan el código para tu proyecto.
:::

<strong>Morgan:</strong> Podemos usar nuestros![pregunta de prueba: ()](../../../../img/2-complexity/question-selector.es.png) y ![pregunta de prueba: ()](../../../../img/2-complexity/answer-selector.es.png) selectores para obtener la pregunta y la respuesta del elemento de prueba de nuestra lista. Pero, ¿cómo obtenemos el elemento de prueba *fuera* de la lista en primer lugar?

<strong>Omar:</strong> Tal vez podamos usar `artículo de` dentro de un bucle `para` y usar el índice del bucle `para` como el primera entrada a `elemento de`, así:

```{image} ../../../../img/2-complexity/for-with-item-of.es.png
:alt: "para (i) = (1) hasta (4) { pregunta (pregunta de (elemento (i) de (prueba de informática))) y esperar }"
:class: indent
```

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Composición de funciones**

Utilizar el resultado de `elemento` como entrada para `dirección de contacto` se denomina **composición** (*composition*) de funciones.
:::

<strong>Jasmine:</strong> Sí, podríamos, pero eso es un poco difícil de leer con esa variable de índice, {var}`i`, y de seguirle el rastro. Y si agregamos más preguntas, tendremos que actualizar ese número 4 que nos dice cuándo terminar el ciclo. Apuesto a que podemos usar `para cada` para *recorrer* la lista.

:::{div}
:class: stagedir

Jasmine arrastra `para cada` al área de secuencias de comandos.

![para cada (elemento) de 'ranura de entrada' {}](<../../../../img/2-complexity/for-each-(item)-of().es.png>)
:::

<strong>Omar:</strong> Incluso podríamos renombrar {var}`elemento` a algo lógico como {var}`elemento de prueba`. Luego, el código interno se ejecutará una vez para cada elemento del cuestionario de nuestra lista.
::::

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Recorrer una lista**

{ap-standard}`AAP-2.O.2`

**Recorrer** (*traversing*) una lista significa mirar cada elemento de la lista. `Para cada` es iterativo. Es decir, es repetitivo, como `para`, que también puede atravesar una lista. Pero a diferencia de `para`, `para cada` recorre la lista *sin usar números de índice*.
:::

:::{for-you-to-do}
1. {ap-standard}`AAP-2.K parte a, AAP-2.O parte a`

   Usa `para cada` para *recorrer* tu lista, respondiendo a cada pregunta del cuestionario, verificando cada respuesta y dejando que el usuario sepa si acierta o no en cada elemento.

2. Realiza pruebas varias veces como lo haría un usuario y resuelve cualquier problema con el código. Luego, dale tu cuestionario a un amigo.
:::

:::{if-time}
3. Si el usuario está equivocado, además de decírselo, muéstrale también la respuesta correcta.
4. Usa una variable de secuencia de comandos para realizar un seguimiento de la puntuación del jugador e informarla al final de la prueba.
:::

:::::{for-you-to-do}
5. {ap-standard}`AAP-2.K parte b`

   {anchor}`self-check-1`

   ::::{self-check}
   ¿Cuál de las siguientes secuencias producirá el siguiente comportamiento de sprite?

   ```{image} ../../../../img/3-lists/abelincoln.gif
   :alt: "sprite saying Abraham then Lincoln"
   :class: indent noshadow
   ```

   (Sin embargo, cuando ejecutas la secuencia, en realidad dice Abraham Lincoln *solo una vez*.)

   Elige **todos** los que correspondan.

   :::{choice} ![para cada (elemento) de {Abraham, Lincoln} \[decir (elemento) por (1) segs\]](../../../../img/3-lists/check1abec1.es.png)
   :correct:

   Correcto.
   :::

   :::{choice} ![decir {Abraham, Lincoln} por (2) segs](../../../../img/3-lists/check1abec2.es.png)
   No, cuando un objeto dice una lista, vemos una representación visual de la lista.
   :::

   :::{choice} ![decir (elemento (1) de {Abraham Lincoln, George Washington, Barack Obama}) por (2) segs](../../../../img/3-lists/check1abec3.es.png)
   No, esto dice "Abraham Lincoln" todo a la vez, no en dos globos de diálogo separados.
   :::

   :::{choice} ![decir (elemento (1) de {Abraham, George, Barack} por (1) segs, entonces decir (elemento (1) de {Lincoln, Washington, Obama} por (1) segs](../../../../img/3-lists/check1abec4.es.png)
   :correct:

   Correcto.
   :::
   ::::
:::::

{anchor}`exam-1`

:::::{ap-exam}
:size: full

{ap-standard}`AAP-2.O.3`

::::{div}
:class: pseudop

:::{sidenote}
El procedimiento `irA()` no está integrado en el lenguaje del AP, por eso está escrito en minúsculas como otros procedimientos definidos por el programador.
:::

La secuencia de comandos ![para cada (punto) de (mi dibujo) (ir a (punto))](../../../../img/2-complexity/example-for-each-point.es.png) se escribiría como

:::{div}
:class: pre-container

`FOR EACH punto IN miDibujo { irA(punto) }`
:::

or ![FOR EACH punto IN miDibujo { irA (punto) }](../../../../img/2-complexity/for-each-blocktran.es.png).
::::
:::::

:::::{for-you-to-do}
Estas preguntas son similares a las que verás en el examen AP CSP.

6. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-2.O part b"

   ```text
   listaEntradas ← [3, -1, 2, 10, -5]

   FOR EACH elemento IN listaEntradas
   {
     IF(elemento > 0  AND  elemento * elemento > 4)
     {
       DISPLAY(elemento)
     }
   }
   ```

   ¿Qué se mostrará como resultado de ejecutar el segmento de código dado?

   :::{choice} 9, 1, 4, 100, 25
   ¿Qué prueba la instrucción `IF`? ¿Qué muestra la instrucción `DISPLAY` en este código?
   :::

   :::{choice} 9, 100
   ¿Qué muestra la instrucción `DISPLAY` en este código?
   :::

   :::{choice} 3, 2, 10
   ¿Es esto cierto 2 \* 2 > 4 ?
   :::

   :::{choice} 3, 10
   :correct:

   Correcto!
   :::
   ::::

7. {anchor}`self-check-3`

   ::::{self-check}
   ```text
   PROCEDURE Misterio(listaNúmeros, númeroObjetivo)
   {
     contador ← 0
     FOR EACH número IN listaNúmeros
     {
       IF(número > númeroObjetivo)
       {
         contador ← contador + 1
       }
     }
     RETURN(contador)
   }
   misNotasMatemáticas ← [100, 80, 90, 80, 60, 100, 50, 100]
   Misterio(misNotasMatemáticas, 60)
   ```

   ¿Qué se devolverá si se ejecuta el código anterior?

   :::{choice} \[100, 80, 90, 80, 100, 100\]
   ¿Qué *tipo* de valor devuelve el procedimiento?
   :::

   :::{choice} 7
   ¿Es esto cierto 60 > 60 ?
   :::

   :::{choice} 6
   :correct:

   ¡Correcto!
   :::

   :::{choice} 60
   ¿Qué está haciendo el procedimiento?
   :::
   ::::
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Antes de decirle al usuario la respuesta correcta, dale tres intentos para hacerlo bien.
2. Los usuarios pueden dar respuestas lo suficientemente cercanas, pero no exactamente la respuesta que esperabas. Por ejemplo, a la pregunta "¿Qué tipo de variable está disponible solo en la parte del programa donde está definida?" alguien podría responder con "una variable local", "variable local" o simplemente "local", o las mismas posibilidades para "variable de programa". Entonces, tu `respuesta a la pregunta` ADT podría tomar una *lista* de palabras clave en el segundo espacio y aceptar cualquier respuesta que incluya cualquiera de las palabras clave (entonces, en este caso, la lista sería { local, script} y aceptaría "uno local"). Use !['lista de espacios de entrada' contiene ()](../../../../img/blocks/contains-empty.es.png) para adaptar tu código.
:::
::::
