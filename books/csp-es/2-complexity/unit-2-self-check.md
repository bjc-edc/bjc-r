# Unidad 2 Preguntas de autocomprobacion

## Laboratorio 1: Juegos

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 1**](1-variables-games/1-number-guessing-game.md#self-check-1)
:::

¿Qué valor mostrará este código?

:::{sidenote}
Ejemplos como este son útiles para probar tu comprensión de la asignación a variables, aunque no usarías una secuencia de asignaciones como esta en un programa real.
:::

```text
a ← 3
b ← a
a ← 4
DISPLAY(b)
```

:::{choice} 3
:correct:

¡Correcto! A la variable {var}`b` se le asigna el **valor** de la variable {var}`a` (que es 3 cuando se hace `b ← a`).
:::

:::{choice} 4
La variable {var}`b` se le da el **valor** de la variable {var}`a` (que es 3 cuando `b ← a` está hecho); {var}`b` no recuerda que el 3 vino de {var}`a` es por eso que sigue igual cuando se cambia {var}`a`.
:::

:::{choice} a
La variable {var}`b` se ha establecido en el **valor** de la variable {var}`a`, no en la letra "a" en sí.
:::

:::{choice} b
El guion mostrará el **valor de la variable {var}`b`**, no la letra "b" en sí.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 1**](1-variables-games/1-number-guessing-game.md#self-check-2)
:::

¿Qué valor reportará este guion?

```{image} ../../../img/2-complexity/variable-assignment-quizlet.es.png
:alt: "asignar a m el valor de 9, asignar a k el valor de 5, asignar a m el valor de (m + 1), asignar a k el valor de (k - m), reportar k"
:class: indent
```

:::{choice} -5
:correct:

¡Correcto!
:::

:::{choice} 3
El valor de la variable {var}`m` siempre es mayor que el valor de la variable {var}`k` en este programa, entonces lo que se resta {var}`m` de {var}`k` dará un número negativo.
:::

:::{choice} -4
El valor de la variable {var}`m` es 9 al principio, pero ha cambiado cuando se resta de {var}`k`.
:::

:::{choice} 5
El último comando `conjunto` establece el valor de la variable {var}`k` en el valor {var}`k` – {var}`m`, no {var}`m` – {var}`k`.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 2**](1-variables-games/2-checking-player-guess.md#self-check-1)
:::

```{image} ../../../img/2-complexity/mystery-function.es.png
:alt: "función misteriosa (entrada): si (entrada < 5) (repetir hasta que (entrada = 5) ( decir (entrada) por (1) segs, asignar a (entrada) el valor (entrada + 1) ) reportar (terminado)"
:class: imageRight
```

¿Qué entradas a `función misteriosa` reportarán "terminado"?

:::{choice} Cualquier número entero
:correct:

¡Correcto! No importa cuál sea el número de entrada (siempre y cuando sea un número entero), el bloque de reporte finalmente se ejecutará. (Esto no sucede necesariamente en todos los procedimientos, pero aquí sucederá).
:::

:::{choice} Solo números enteros mayores o iguales a 5
Escribe algunos ejemplos de lo que sucede cuando la entrada es menor que 5. Por ejemplo, si la entrada es 3, el personaje dirá 3, la entrada cambiará a 4, el personaje dirá 4, la entrada cambiará a 5, el bucle `repetir hasta` se detendrá y la función reportará "terminado".
:::

:::{choice} Solo números enteros menores que 5
El comando `reportar` no está dentro de `si`.
:::

:::{choice} Solo 5
El bloque `repetir hasta` comprueba el valor de {var}`entrada` cada vez que pasa por el bucle, no solo su valor inicial.
:::
::::

:::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 2**](1-variables-games/2-checking-player-guess.md#self-check-2)
:::

:::{todo}
La retroalimentación no ha terminado porque me di cuenta de que BH podría oponerse a cambiar el valor de una variable de entrada... --MF, 3/1/19
:::

```{image} ../../../img/2-complexity/mystery-function.es.png
:alt: "función misteriosa (entrada): si (entrada < 5) (repetir hasta que (entrada = 5) ( decir (entrada) por (1) segs, asignar a (entrada) el valor (entrada + 1) ) reportar (terminado)"
:class: imageRight
```

**¿Qué dirá el personaje** si ejecutas la misma función con la entrada 1?

::::{choice}
:correct:

```{image} ../../../img/2-complexity/say4.png
:alt: "burbuja de texto con un '4'"
:class: noshadow
:height: 75px
```

:::{feedback}
Dice 4 al final, pero dice otras cosas antes de eso.
:::
::::

::::{choice}
```{image} ../../../img/2-complexity/say5.png
:alt: "burbuja de texto con un '5'"
:class: noshadow
:height: 75px
```

:::{feedback}
¿Cómo funciona `repetir hasta que`?
:::
::::

::::{choice}
```{image} ../../../img/2-complexity/say1234.png
:alt: "cuatro burbujas de texto con un '1', '2', '3' y '4'"
:class: noshadow
:height: 75px
```

:::{feedback}
¡Correcto! El bloque `repetir hasta` ejecuta el código en su ranura de programa **hasta** {var}`entrada` = 5, luego la computadora salta al siguiente comando, `reporte (`{var}`terminado``)`, sin que el personaje diga nunca 5.
:::
::::

::::{choice}
```{image} ../../../img/2-complexity/say12345.png
:alt: "cinco burbujas de texto con un '1', '2', '3', '4' y '5'"
:class: noshadow
:height: 75px
```

:::{feedback}
El bloque `repetir hasta` prueba el valor de {var}`entrada` **antes** de ejecutar el código en su ranura de programa.
:::
::::
:::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 2**](1-variables-games/2-checking-player-guess.md#self-check-3)
:::

:::{todo}
La retroalimentación no ha terminado porque me di cuenta de que BH podría oponerse a cambiar el valor de una variable de entrada... --MF, 3/1/19
:::

```{image} ../../../img/2-complexity/mystery-function.es.png
:alt: "función misteriosa (entrada): si (entrada < 5) (repetir hasta que (entrada = 5) ( decir (entrada) por (1) segs, asignar a (entrada) el valor (entrada + 1) ) reportar (terminado)"
:class: imageRight
```

**¿Qué sucederá** si ejecutas la misma función con la entrada 9?

:::{choice} El personaje dirá 9 y el bloque reportará "terminado".
¿Qué hace el bloque `si` cuando la {var}`entrada` es 9?
:::

:::{choice} El personaje dirá 9, 8, 7, 6 y el bloque reportará "terminado".
¿Qué hace la instrucción `conjunto` al valor de {var}`entrada`?
:::

:::{choice} El personaje dirá 9, 10, 11, 12, 13,... y seguirá contando, y el bloque nunca reportará "terminado".
Cuando la {var}`entrada` es 9, ¿se ejecutará el código dentro del comando `si`?
:::

:::{choice} El personaje no dirá nada y el bloque reportará "terminado".
:correct:

¡Correcto! El código dentro del comando `si` no se ejecutará.
:::
::::

::::{self-check}
:standard: "AAP-2.N parte b"

:::{div}
:class: additional-info

de [**laboratorio 1, página 5**](1-variables-games/5-choosing-avatar.md#self-check-1)
:::

¿Cuál de los siguientes bloques reportará **una lista de longitud 3**?

Elige **todos** los que correspondan.

:::{choice} ![lista (piña fresa kiwi)](../../../img/3-lists/check1length3c1.es.png)
No, esto hace una lista de un elemento, aunque tenga más de una sola palabra.
:::

:::{choice} ![elemento 3 de {piña, fresa, kiwi}](../../../img/3-lists/check1length3c4.es.png)
No, el elemento 3 de la lista es la palabra "kiwi", que no es una lista en absoluto.
:::

:::{choice} ![elemento 2 de {limón, {piña, fresa, kiwi}}](../../../img/3-lists/check1length3c5.es.png)
:correct:

Esta es una de las dos respuestas correctas.
:::

:::{choice} ![lista () (piña) ()](../../../img/3-lists/check1length3c7.es.png)
:correct:

Esta es una de las dos respuestas correctas.
:::
::::

## Laboratorio 2: Elaboración de listas

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 2, página 2**](2-data-structures-art/2-quizzes.md#self-check-1)
:::

Imagina que creas una variable {var}`mayúsculas` y usas `conjunto` para dar un nombre a esta lista de listas:

```{image} ../../../img/3-lists/check1capitals.es.png
:alt: "asignar a (capitales) el valor {{Augusta, Maine}, {Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}"
:class: indent
```

¿Cuáles de las siguientes afirmaciones son **verdaderas**?

Elige **todos** los que correspondan.

:::{choice} ![elemento (1) de (capitales)](../../../img/3-lists/check1capitalsc1.es.png) reporta una **lista** con dos elementos: "Augusta" y "Maine".
:correct:

Correcto.
:::

:::{choice} ![elemento (1) de (elemento (1) de (capitales))](../../../img/3-lists/check1capitalsc2.es.png) reporta la palabra "Augusta".
:correct:

Correcto.
:::

:::{choice} ![elemento (último) de (elemento (2) de (capitales))](../../../img/3-lists/check1capitalsc3.es.png) reporta la palabra "Iowa".
No. ¿Cuál es el ítem 2 de "capitales"?
:::

:::{choice} ![(longitud) de (capitales)](../../../img/3-lists/check1capitalsc4.es.png) reporta el número 8.
No. Cada una de las listas pequeñas es un solo elemento de la lista "capitales".
:::

:::{choice} ![todos menos el primero de (elemento (último) de (capitales))](../../../img/3-lists/check1capitalsc5.es.png) reporta la **lista** con un elemento:"Iowa".
:correct:

Correcto.
:::

:::{choice} ![elemento (3) de (capitales)](../../../img/3-lists/check1capitalsc6.es.png) reporta la cadena "Boise".
Los elementos de {var}`capitales` son listas.
:::

:::{choice} ![elemento (último) de (todos menos el primero de (capitales))](../../../img/3-lists/check1capitalsc7.es.png) reporta la cadena "Iowa".
Los elementos de `todos menos el primero de (capitales)` son listas.
:::

:::{choice} ![(longitud) de (elemento (1) de (capitales))](../../../img/3-lists/check1capitalsc8.es.png) reporta el número 2.
:correct:

Correcto.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 2, página 3**](2-data-structures-art/3-traversing-list.md#self-check-1)
:::

¿Cuál de las siguientes secuencias producirá el siguiente comportamiento de sprite?

```{image} ../../../img/3-lists/abelincoln.gif
:alt: "sprite saying Abraham then Lincoln"
:class: indent noshadow
```

(Sin embargo, cuando ejecutas la secuencia, en realidad dice Abraham Lincoln *solo una vez*.)

Elige **todos** los que correspondan.

:::{choice} ![para cada (elemento) de {Abraham, Lincoln} \[decir (elemento) por (1) segs\]](../../../img/3-lists/check1abec1.es.png)
:correct:

Correcto.
:::

:::{choice} ![decir {Abraham, Lincoln} por (2) segs](../../../img/3-lists/check1abec2.es.png)
No, cuando un objeto dice una lista, vemos una representación visual de la lista.
:::

:::{choice} ![decir (elemento (1) de {Abraham Lincoln, George Washington, Barack Obama}) por (2) segs](../../../img/3-lists/check1abec3.es.png)
No, esto dice "Abraham Lincoln" todo a la vez, no en dos globos de diálogo separados.
:::

:::{choice} ![decir (elemento (1) de {Abraham, George, Barack} por (1) segs, entonces decir (elemento (1) de {Lincoln, Washington, Obama} por (1) segs](../../../img/3-lists/check1abec4.es.png)
:correct:

Correcto.
:::
::::

::::{self-check}
:standard: "AAP-2.O part b"

:::{div}
:class: additional-info

de [**laboratorio 2, página 3**](2-data-structures-art/3-traversing-list.md#self-check-2)
:::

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

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 2, página 3**](2-data-structures-art/3-traversing-list.md#self-check-3)
:::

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

## Laboratorio 3: Tomar decisiones

::::{self-check}
:standard: "AAP-2.E.4B"

:::{div}
:class: additional-info

de [**laboratorio 3, página 1**](3-predicates/1-what-is-predicate.md#self-check-1)
:::

Considere el siguiente segmento de código.

```{image} ../../../img/2-complexity/2-3-1-password-es.png
:alt: "fijar (contraseña) a (secreta); preguntar (¿Cual es la contraseña?) y esperar; si (respuesta) ≠ (contraseña) {decir (¡Acceso denegado!)} sino {decir (¡Acceso concedido!)}"
:class: indent
```

Si un usuario ingresa "contraseña123", ¿cuál será el resultado?

:::{choice} ¡Acceso concedido!
"contraseña123" no coincide con "secreta."
:::

:::{choice} ¡Acceso denegado!
:correct:

¡Correcto! Como "contraseña123" no es igual a "secreta", la condición "si" es verdadera y se muestra "¡Acceso denegado!".
:::

:::{choice} No hay resultado; habrá un mensaje de error.
Este código se ejecutará sin errores y siempre producirá resultados.
:::

:::{choice} Sin resultado; el código no proporciona un resultado para esta situación.
El código maneja todas las entradas y siempre dice "¡Acceso concedido!" o "¡Acceso denegado!"
:::
::::

::::{self-check}
:standard: "AAP-2.L.1D"

:::{div}
:class: additional-info

de [**laboratorio 3, página 1**](3-predicates/1-what-is-predicate.md#self-check-2)
:::

¿Los siguientes segmentos de código producen el mismo resultado?

```{image} ../../../img/2-complexity/2-3-1-less-than-100-es.png
:alt: "si (posición x) < (100) {fijar color del lápiz a (azul)} sino {fijar color del lápiz a (amarillo)}"
:class: indent
```

```{image} ../../../img/2-complexity/2-3-1-greater-than-100-es.png
:alt: "si (posición x) > (100) {fijar color del lápiz a (amarillo)} sino {fijar color del lápiz a (azul)}"
:class: indent
```

:::{choice} No, dondequiera que un segmento de código establece el color del lápiz en azul, el otro establece el color del lápiz en amarillo (y viceversa).
En la mayoría de los casos, los dos segmentos de código establecerán el mismo color del lápiz. Observe que ambos segmentos de código tienen signos de desigualdad diferentes (uno es menor que, el otro es mayor que).
:::

:::{choice} No, tienen resultados diferentes cuando la posición x del sprite es 100.
:correct:

¡Correcto! Para "si la posición x es menor que 100", la condición "sino" se ejecutará cuando x = 100 (y el color del lápiz será amarillo). De forma similar, para "si la posición x es mayor que 100", la condición "sino" se ejecutará cuando x = 100 (y el color del lápiz será azul).
:::

:::{choice} Sí, el resultado para ambos segmentos no cambia: el color del lápiz nunca cambiará.
En ambos segmentos de código, el color del lápiz cambiará según la posición x del sprite.
:::

:::{choice} Sí, siempre que un segmento de código establece el color del lápiz en azul, el otro también lo hace (y lo mismo para el amarillo).
Esto es cierto excepto cuando la posición x del sprite es exactamente 100.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 3, página 2**](3-predicates/2-combining-predicates.md#self-check-1)
:::

No hay un bloque ≤ incorporado en Snap!. Supongamos que quisiéramos construir uno. ¿Cuáles ***dos*** de las siguientes expresiones booleanas son equivalentes a la expresión ![núm menor o igual a predicado 23](../../../img/2-complexity/num-le-23.es.png)?

:::{choice} ![(num < 23) y (num = 23)](../../../img/2-complexity/num-le-23-opt-1.es.png)
¿Puede {var}`num` ser menor que 23 e igual a 23 al mismo tiempo?
:::

:::{choice} ![(núm < 23) o (núm = 23)](../../../img/2-complexity/num-le-23-opt-2.es.png)
:correct:

¡Correcto! Esta imagen muestra una expresión que reportará `verdadero` si {var}`núm` es menor o igual a 23.
:::

:::{choice} ![no (núm > 23)](../../../img/2-complexity/num-le-23-opt-3.es.png)
:correct:

¡Correcto! Si {var}`núm` **no** es mayor que 23, entonces es menor que 23 o igual a 23.
:::

:::{choice} ![no (núm > 22)](../../../img/2-complexity/num-le-23-opt-4.es.png)
Imagina que el valor de {var}`núm` es 22.5. ¿Esta expresión y la expresión dada en la pregunta reportarán la misma respuesta?
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 3, página 2**](3-predicates/2-combining-predicates.md#self-check-2)
:::

¿Cuál de las siguientes expresiones reportará `verdadero`?

:::{div}
:class: list-upper-roman

1. ![(T y F) y (no (T y F))](../../../img/6-computers/boolean-quiz-a.es.png)
2. ![(no (T o F)) o (T o F)](../../../img/6-computers/boolean-quiz-b.es.png)
:::

:::{choice} Solamente I
:::

:::{choice} Solamente II
:correct:
:::

:::{choice} I y II
:::

:::{choice} Ni I ni II
:::
::::

::::{self-check}
:standard: "AAP-2.I.4.B"

:::{div}
:class: additional-info

de [**laboratorio 3, página 3**](3-predicates/3-combining-conditionals.md#self-check-1)
:::

Estás trabajando en una aplicación meteorológica que categoriza las condiciones exteriores según la temperatura (en grados Fahrenheit) y la humedad (como porcentaje). El siguiente código se utiliza para determinar si es "Caluroso y húmedo", "Caluroso y seco", "Frío y húmedo" o "Frío y seco".

```{image} ../../../img/2-complexity/2-3-3-temperature-es.png
:alt: "si (temperatura > 70) { si (humedad > 50) {fijar resultado a Caluroso y húmedo} sino {fijar resultado a Caluroso y seco}} sino { si (humedad > 50) {fijar resultado a Frío y húmedo} else {fijar resultado a Frío y seco}}"
:class: indent
```

Supongamos que los sensores de tu aplicación detectan una temperatura de 60°F y una humedad del 40%. ¿Cuál será el resultado del programa?

:::{choice} Caluroso y húmedo
La temperatura de 60°F no satisface la condición de temperatura > 70.
:::

:::{choice} Caluroso y seco
La temperatura de 60°F no satisface la condición de temperatura > 70.
:::

:::{choice} Frío y húmedo
La temperatura ≤ 70 pero la humedad es del 40%, lo que no satisface la condición de humedad > 50.
:::

:::{choice} Frío y seco
:correct:

¡Correcto! La temperatura es ≤ 70 y la humedad es ≤ 50.
:::
::::

:::::{self-check}
:standard: "AAP-2.E"

:::{div}
:class: additional-info

de [**laboratorio 3, página 5**](3-predicates/5-keeping-list-items.md#self-check-1)
:::

¿Qué pondrías en el anillo gris para encontrar todos los elementos de la lista que comienzan con la letra “a”?

```{image} ../../../img/2-complexity/2-3-5-keep-blank-fruits-es.png
:alt: "mantener los elementos ([anillo gris]) de (lista(manzana, banana, naranja, uva))"
:class: indent
```

::::{choice}
```{image} ../../../img/2-complexity/2-3-5-letter-1-of-a-es.png
:alt: "letter (1) of (a)"
:class: noshadow
```

:::{feedback}
Este código solo verifica la primera letra del carácter individual "a" (que es "a"), no los elementos de la lista.
:::
::::

::::{choice}
:correct:

```{image} ../../../img/2-complexity/2-3-5-letter-1-blank-a-es.png
:alt: "(letter (1) of ()) = a"
:class: noshadow
```

:::{feedback}
¡Correcto! Este código extrae correctamente la primera letra de cada elemento de la lista y comprueba si es "a".
:::
::::

::::{choice}
```{image} ../../../img/2-complexity/2-3-5-item-1-blank-a-es.png
:alt: "(item (1) of ()) = a"
:class: noshadow
```

:::{feedback}
Este código genera un error porque intenta calcular, por ejemplo, ELEMENTO 1 de (MANZANA), pero MANZANA no es una lista.
:::
::::

::::{choice}
```{image} ../../../img/2-complexity/2-3-5-letter-1-list-a-es.png
:alt: "(letter (1) of (list(empty)) = a"
:class: noshadow
```

:::{feedback}
Esta sintaxis no es válida para comprobar la primera letra de cada elemento de la lista. Este código busca la primera letra de una lista vacía.
:::
::::
:::::

::::{self-check}
:standard: "AAP-2.E"

:::{div}
:class: additional-info

de [**laboratorio 3, página 5**](3-predicates/5-keeping-list-items.md#self-check-2)
:::

¿Cuál de los siguientes elementos, si estuviera en la {var}`lista misteriosa`, estaría en la lista que informa este bloque? Seleccione todas las opciones que correspondan.

```{image} ../../../img/2-complexity/2-3-5-keep-notnumber-length10-mystery-es.png
:alt: "mantener los elementos donde (no(¿es () un número?) y (longitud del texto() > 10)) de (lista misteriosa)"
:class: indent
```

:::{choice} Un número con más de 10 dígitos.
El elemento no puede ser un número.
:::

:::{choice} Un número con menos de 10 dígitos.
El elemento no puede ser un número.
:::

:::{choice} Una mezcla de números y letras que tiene más de 10 caracteres de longitud.
:correct:

¡Correcto! Una combinación de letras no es un número y su longitud es mayor que 10. (¿Encontraste todas las respuestas correctas?)
:::

:::{choice} Una oración de cinco palabras formada por palabras de 2 o 3 letras cada una.
:correct:

¡Correcto! Esto no es un número y la longitud es > 10. (¿Encontraste todas las respuestas correctas?)
:::

:::{choice} Una frase que tiene menos de 10 caracteres.
El elemento no puede tener menos de 10 caracteres.
:::

:::{choice} Cualquier frase que no contenga ningún número.
La frase debe tener más de 10 caracteres.
:::

:::{choice} Una contraseña de 16 caracteres con números, letras y símbolos.
:correct:

¡Correcto! Esto no es un número y la longitud es > 10. (¿Encontraste todas las respuestas correctas?)
:::

:::{choice} Una palabra larga con más de 10 letras, como "comprensible".
:correct:

¡Correcto! Esto no es un número y la longitud es > 10. (¿Encontraste todas las respuestas correctas?)
:::
::::

## Laboratorio 4: Matemáticas con computadoras

::::{self-check}
:standard: "AAP-2.L.2"

:::{div}
:class: additional-info

de [**laboratorio 4, página 1**](4-making-computers-do-math/1-mod-operator.md#self-check-1)
:::

Los algoritmos que tienen el mismo aspecto pueden tener resultados diferentes. El siguiente fragmento de código incompleto fue diseñado para probar si `número` es impar:

```text
IF (MISSING CONDITION)
{
  DISPLAY "Es impar".
}
```

¿Cuál de los siguientes se puede usar en lugar de MISSING CONDITION?

:::{choice} `número MOD 1 = 0`
`MOD` devuelve el resto cuando la primera entrada se divide por la segunda. Si un número es par o impar depende de la divisibilidad por 2.
:::

:::{choice} `número MOD 1 = 1`
`MOD` devuelve el resto cuando la primera entrada se divide entre la segunda. Si un número es par o impar depende de si es divisible entre 2.
:::

:::{choice} `número MOD 2 = 0`
`número MOD 2` devuelve el resto cuando `número` se divide entre 2. Si el resto es cero, ¿el número es par o impar?
:::

:::{choice} `número MOD 2 = 1`
:correct:

¡Correcto! `número MOD 2` devuelve el resto cuando `numero` se divide por 2. Si `número MOD 2` es 1, entonces el numero es impar.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 4, página 1**](4-making-computers-do-math/1-mod-operator.md#self-check-2)
:::

¿Cuál es el valor de ![11 módulo (2 + 3)](../../../img/2-complexity/11mod2+3.es.png)?

:::{choice} 1
:correct:

¡Correcto!
:::

:::{choice} 0.2
El resto siempre solo puede ser números enteros.
:::

:::{choice} 2
`Módulo` te da el resto, no el cociente.
:::

:::{choice} 2.2
Es cierto que la división y el módulo tienen algunas similitudes, pero módulo te da solo el resto.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 4, página 3**](4-making-computers-do-math/3-other-math-reporters.md#self-check-1)
:::

¿Cuándo se mostrará 'Error. Entrada no válida'?

mayorOIgual

:::{div}
:class: pre-container indent

`PROCEDURE mayorOIgual(a, b) IF(a > b) { RETURN(verdadero) } ELSE { RETURN(a = b) } DISPLAY"Error. Entrada no válida.") }`
:::

:::{choice} Cuando `a > b` es verdadero.
Piensa en lo que hace `RETURN`. Como `reportar` en Snap!, `RETURN` finaliza el procedimiento. Cuando se ejecuta, no se ejecuta ningún otro código en ese procedimiento y el flujo de control vuelve al lugar donde se llamó al procedimiento.
:::

:::{choice} Cuando `a > b` es falso.
Piensa en lo que hace `RETURN`. Como `reportar` en Snap!, `RETURN` finaliza el procedimiento. Cuando se ejecuta, no se ejecuta ningún otro código en ese procedimiento y el flujo de control vuelve al lugar donde se llamó al procedimiento.
:::

:::{choice} Siempre
Se ve así porque esa es la última línea del código de procedimiento, pero piensa en lo que hace `RETURN`. Como `reportar` en Snap!, `RETURN` finaliza el procedimiento. Cuando se ejecuta, no se ejecuta ningún otro código en ese procedimiento y el flujo de control vuelve al lugar donde se llamó al procedimiento.
:::

:::{choice} Nunca
:correct:

¡Correcto!
:::
::::

## Laboratorio 5: Derechos de autor

::::{self-check}
:standard: "IOC-1.F.2"

:::{div}
:class: additional-info

de [**laboratorio 5, página 1**](5-copyrights/1-copyright.md#self-check-1)
:::

¿Cuál de las siguientes opciones describe mejor una situación en la que se violan las leyes de propiedad intelectual (PI)?

:::{choice} Descargar una aplicación gratuita desde el sitio web del desarrollador.
Descargar software legalmente desde el sitio web de un desarrollador no viola las leyes de propiedad intelectual.
:::

:::{choice} Compartir un archivo de película comprado a través de un servicio de intercambio de archivos.
:correct:

¡Correcto! Compartir contenido protegido por derechos de autor sin autorización infringe las leyes de propiedad intelectual.
:::

:::{choice} Comprar una canción en una tienda de música en línea.
La compra legal de contenido no viola las leyes de propiedad intelectual.
:::

:::{choice} Crear una copia de seguridad del software que legalmente le pertenece.
Realizar una copia de seguridad para uso personal generalmente es legal según los términos de uso justo o de licencia.
:::
::::

::::{self-check}
:standard: "IOC-1.F.5"

:::{div}
:class: additional-info

de [**laboratorio 5, página 2**](5-copyrights/2-fairuse.md#self-check-1)
:::

¿Qué afirmación contrasta *incorrectamente* el acceso abierto y el código abierto?

:::{choice} El acceso abierto se refiere a los resultados de investigación en línea que están libres de restricciones de acceso, mientras que el código abierto se refiere al software cuyo código puede inspeccionarse por parte de las personas.
Esta afirmación define con precisión ambos conceptos.
:::

:::{choice} El código abierto pone a disposición un código que puede permitir a los usuarios ver cómo se utilizan sus datos, mientras que el acceso abierto se refiere a publicaciones y datos de investigación disponibles gratuitamente.
Esta afirmación define con precisión ambos conceptos.
:::

:::{choice} El acceso abierto se aplica a las obras creativas, mientras que el código abierto se aplica a la investigación académica.
:correct:

Correcto: ¡Esta afirmación es incorrecta! El acceso abierto es para la investigación, y el código abierto se aplica al software, no a la investigación académica.
:::

:::{choice} El acceso abierto siempre es de libre lectura, mientras que el código abierto puede tener términos de licencia que permiten la redistribución pero restringen el uso comercial.
Esta afirmación define con precisión ambos conceptos.
:::
::::

::::{self-check}
:standard: "IOC-1.F.11"

:::{div}
:class: additional-info

de [**laboratorio 5, página 4**](5-copyrights/4-digital.md#self-check-1)
:::

Imaginemos que se ha desarrollado una nueva aplicación llamada "StreamShare", que permite a los usuarios descargar y compartir cualquier archivo multimedia digital, como películas, música y libros electrónicos. Si bien la aplicación es popular, los críticos han expresado su preocupación por su impacto en los creadores y editores de contenido. ¿Cuál de las siguientes es probablemente la razón de su preocupación con respecto a aplicaciones como "StreamShare"?

:::{choice} La aplicación puede aumentar el tráfico de Internet y la demanda de los proveedores de servicios de Internet.
Si bien esto podría suceder, no es la principal preocupación legal con el intercambio de archivos.
:::

:::{choice} El potencial de violación de derechos de autor.
:correct:

¡Correcto! Las aplicaciones para compartir archivos suelen generar inquietud sobre la distribución no autorizada de contenido protegido por derechos de autor.
:::

:::{choice} Esta popular aplicación puede competir con sus aplicaciones para compartir archivos.
La competencia no es la principal preocupación jurídica.
:::

:::{choice} Esta aplicación puede fomentar el intercambio de contenido multimedia inapropiado.
Esto podría ser una preocupación, pero no es la cuestión jurídica principal.
:::
::::
