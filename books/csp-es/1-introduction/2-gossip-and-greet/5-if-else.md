# Agregar variedad a `chisme`

:::{learn}
**En esta página**, mejorarás tu programa ya que algunas veces las frases son un poco más largas y más complejas.
:::

Te hemos preparado el bloque titulado ![más complicado quién](../../../../img/1-introduction/more-complicated-who.es.png). Este bloque elige entre 1, 2, 3 o 4, y si el número es 3, entonces despliega una frase más compleja que `quién`. De lo contrario, despliega el resultado del bloque `quién`.

:::::{for-you-to-do}
1. Si aún no has abierto tu proyecto U1L2-Chisme, ahora es el momento.

2. Busca el bloque ![más complicado quién](../../../../img/1-introduction/more-complicated-who.es.png) en la paleta de bloques, arrástralo al área de trabajo y haz clic en el bloque varias veces para darte cuenta de las diferencias con el bloque `quién`.

3. A continuación se encuentra el código para el bloque `más complicado quién`. Se pueden encontrar dos nuevas funcionalidades: `número al azar entre` y `si / sino`.

   ```{image} ../../../../img/1-introduction/more-complicated-who-script.es.png
   :alt: "más complicado quién { si (número al azar entre (1) y (4)) = (3) { reportar (unir (quién) (', quien') (hace) ( ) (quién) (,)) } sino { reportar (quién) } }"
   :class: indent
   ```

   1. Busca el bloque ![número al azar entre (1) y (10)](../../../../img/blocks/pick-random-1-to-10-full-size.es.png) en la categoría de bloques Operadores, a continuación haz clic sobre él varias veces. ¿Qué hace el bloque `número al azar entre`?
   2. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) En el bloque `más complicado quién`, ¿Qué sucede cuando el bloque `número al azar entre` elige el número 3? ¿Qué sucede si elige el 4?

4. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-3.E"

   ```{image} ../../../../img/1-introduction/more-complicated-who-script.es.png
   :alt: "más complicado quién { si (número al azar entre (1) y (4)) = (3) { reportar (unir (quién) (', quién') (hacer) ( ) (quién) (,)) } sino { reportar (quién) } }"
   :class: imageRight
   ```

   Aproximadamente, ¿con qué frecuencia el código `más complicado quién` elegirá la respuesta más complicada?

   :::{choice} La mitad de las veces
   En el caso que un número sea elegido al azar entre 1, 2, 3, y 4, ¿Con qué frecuencia elegirá el número 3?
   :::

   :::{choice} Una tercera parte de las veces
   En el caso que un número sea elegido al azar entre 1, 2, 3, y 4, ¿Con qué frecuencia elegirá el número 3?
   :::

   :::{choice} Una cuarta parte de las veces
   :correct:

   ¡Correcto!
   :::

   :::{choice} Tres cuartas partes de las veces
   En el caso que un número sea elegido al azar entre 1, 2, 3, y 4, ¿Con qué frecuencia elegirá el número 3?
   :::
   ::::

   {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-3.E"

   ```{image} ../../../../img/1-introduction/more-complicated-who-script.es.png
   :alt: "más complicado quién { si (número al azar entre (1) y (4)) = (3) { reportar (unir (quién) (', quién') (hacer) ( ) (quién) (,)) } sino { reportar (quién) } }"
   :class: imageRight
   ```

   Aquí se presenta la secuencia de comandos dentro de `más complicado quién`. ¿Qué cambio a esta secuencia puede hacer que la frase más complicada aparezca más a menudo?

   :::{choice} Cambiar el 4 a 5.
   En este caso la tercera opción será elegida de forma aleatoria una de cada cinco veces en lugar de cuatro y la frase complicada aparecerá con menor frecuencia.
   :::

   :::{choice} Cambiar el 4 a 3.
   :correct:

   ¡Correcto! En este caso la tercera opción se eligirá una de cada tres veces y la frase complicada aparecerá con mayor frecuencia.
   :::

   :::{choice} Cambiar el 3 a 1.
   1 es una opción tan aleatoria como 3, uno de cada cuatro veces y la frase complicada aparecerá con la misma frecuencia que antes.
   :::

   :::{choice} Cambiar el 3 a 5.
   El número elegido nunca podría ser 5, por lo que nunca aparecerá una frase complicada.
   :::
   ::::
:::::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Expresiones** y **valores**

{ap-standard}`AAP-2.B.3, AAP-2.B.4`

- Una **expresión** (*expression*) es un valor constante (por ejemplo "4" o "invierno") o bien una llamada a un bloque reportero con cualquier campo de entrada con datos ingresados (por ejemplo: ![número](../../../../img/2-complexity/number.es.png), <img src="../../../../img/1-introduction/5+(4x3).png" alt="5 + (4 * 3)" class="nopadtb">, o ![unir (quién) ( ) (hace) ( ) (quién)](../../../../img/2-complexity/join-who-doeswhat-who.es.png)).
- Las expresiones son evaluadas para producir un **valor** (*value*) *singular* (un valor puede ser un número, una cadena, un objeto, un disfraz, un código, una lista—cualquier entidad). Por ejemplo, <img src="../../../../img/1-introduction/5+(4x3).png" alt="5 + (4 * 3)" class="nopadtb"> será evaluado para generar como resultado 17.
:::

{anchor}`exam-1`

::::{ap-exam}
:size: full

{ap-standard}`AAP-3.E.1`

{ap-standard}`AAP-3.E.2`

:::{div}
:class: pseudop

La expresión ![número al azar entre (1) y (10)](../../../../img/blocks/pick-random-1-to-10-full-size.es.png) será presentada con la notación en inglés `RANDOM(1, 10)` or ![RANDOM(1, 10)](../../../../img/1-introduction/random-blocktran.png). Cada vez que se ejecuta este código, vas a obtener un número aleatorio entre 1 y 10.
:::
::::

::::::{for-you-to-do}
5. {anchor}`self-check-3`

   :::::{self-check}
   :standard: "AAP-3.E"

   ::::{sidenote}
   :::{dropdown} Haz clic para refrescar los conceptos de números pares e impares.
   Un número **par** es un entero que es divisible entre 2 (tales como 2, 14, 0, -4, -6, -28, y -176).

   En contraste, un número **impar** es un número que *no* es divisible entre 2 (tales como 1, 3, 9, 17, -5, -33, y -221).
   :::
   ::::

   ¿Qué expresión va a devolver un número aleatorio *par* entre 1 y 10?

   :::{choice} `RANDOM(2, 10)`
   La expresión `RANDOM(2, 10)` devuelve 2, 3, 4, 5, 6, 7, 8, 9 o 10.
   :::

   :::{choice} `2 * RANDOM(1, 5)`
   :correct:

   ¡Correcto! `RANDOM(1, 5)` devuelve 1, 2, 3, 4 o 5, y por lo tanto `2 * RANDOM(1, 5)` devuelve los valores 2, 4, 6, 8 o 10.
   :::

   :::{choice} `RANDOM(1, 10) / 2`
   `RANDOM(1, 10)` devuelve 1, 2, 3, 4, 5, 6, 7, 8, 9 o 10, y por lo tanto `RANDOM(1, 10) / 2` devuelve ½, 1, 1&nbsp;½, 2, 2&nbsp;½, 3, 3&nbsp;½, 4, 4&nbsp;½, 5.
   :::

   :::{choice} `RANDOM(1, 5)`
   `RANDOM(1, 5)` devuelve 1, 2, 3, 4 o 5.
   :::
   :::::

   {anchor}`self-check-4`

   ::::{self-check}
   :standard: "AAP-3.E"

   ¿Cuál de las siguientes expresiones simula el resultado de lanzar dos dados?

   :::{choice} `RANDOM(1, 6) + RANDOM(1, 6)`
   :correct:

   ¡Correcto! `RANDOM(1, 6)` devuelve un número entre 1, 2, 3, 4, 5 o 6 con una probabilidad similar, simulando el lanzamiento de un dado. La suma de las dos expresiones representa claramente el lanzamiento de dos dados. `RANDOM(1, 6) + RANDOM(1, 6)` devuelve 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 o 12 con la misma probabilidad de dos datos.
   :::

   :::{choice} `2 * RANDOM(1, 6)`
   Vas por el buen camino usando `RANDOM(1, 6)` tendremos el resultado equivalente al lanzamiento de un dado. Sin embargo, esta expresión no lanza dos dados, representa el equivalente a lanzar un dado y duplicar el resultado. Por lo tanto `2 * RANDOM(1, 6)` devuelve únicamente los valores 2, 4, 6, 8, 10 o 12.
   :::

   :::{choice} `RANDOM(2, 12)`
   `RANDOM(2, 12)` devuelve 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, o 12 con la misma probabilidad por lo que no genera el resultado deseado.
   :::

   :::{choice} `RANDOM(1, 12)`
   ¿Es posible obtener el resultado 1, lanzando dos dados?
   :::
   ::::

6. Crea un nuevo bloque llamado <img src="../../../../img/1-introduction/complicated-gossip.es.png" alt="chisme complicado" class="nopadtb"> que sea similar a `chisme` pero que use el bloque `más complicado quién` en lugar de `quién`. (Puedes elegir para sustituir cualquiera de los dos bloques `quién`, o bien reemplazar ambos)

7. Cambia el guion para que el objeto use `chisme complicado` en lugar de `chisme`. Ejecuta el código y arregla cualquier posible problema. ![Ahora es un buen momento de guardar tu trabajo](../../../../img/icons/save-now.es.png)
::::::

## Haciendo que un bloque se llame a sí mismo

:::{for-you-to-do}
8. Edita el código del bloque `más complicado quién`. Reemplaza *uno* de los bloques `quién` con una copia nueva del bloque `más complicado quién` luego de tomarla de la paleta de bloques. Haz clic en el bloque `más complicado quién` varias veces para ver qué ha cambiado.

9. ![Anota tus pensamientos](../../../../img/icons/write-out-thoughts.es.png) Describe los nuevos resultados al realizar el cambio y explica cuál es la razón por la que suceden.

   {ap-standard}`CRD-2.B`
:::

:::{if-time}
10. Haz que el Sprite(2)/Objeto(2) devuelva una respuesta más complicada en algunas ocasiones.
:::

:::{endnote}
Los recuadros de color violeta titulados "Llévandolo más allá..." presentan actividades más retadoras, pero no son *obligatorias*. En el caso que hayas finalizado la actividad y cuentes con más tiempo, prueba estos retos en lugar de seguir a la siguiente página.
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Realiza los cambios necesarios para que el bloque `más complicado quién` devuelva las respuetas más complicadas tres de cada cuatro veces, en lugar de una de cuatro veces.
2. ¿Qué sucede al probar los cambios? ¿Se presenta el comportamiento esperado? Explica por qué se han dado esos resultados.
:::
::::
