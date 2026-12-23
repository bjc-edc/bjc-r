# ¿Está deletreado correctamente "seperar"?

:::{learn}
**En esta página**, utilizarás un algoritmo de *búsqueda binaria* para buscar eficientemente en una lista *ordenada*.
:::

Responder esta pregunta es fácil en Snap!, porque puedes solo preguntar <img src="../../../../img/5-algorithms/100000-words-contains-seperate.es.png" alt="(100,000 palabras) contiene (seperar)" class="nopadtb">. Pero *"fácil" no significa rápido*. El bloque `contiene` todavía tiene que buscar cada elemento de la lista hasta que encuentre el que está buscando (y decir `verdadero`) o alcanzar el final de la lista (y decir `falso`).

Cuando estás buscando *una* sola cosa en una lista (por ejemplo, revisando si una palabra en particular está escrita correctamente) en vez de encontrar *todas* las palabras con algunas características (por ejemplo, buscar todas las palabras de cinco letras), puedes utilizar la estrategia de [Página 1: Adivina mi número](1-sorted-lists.md) para hacer tu algoritmo más rápido. La mejor estrategia para ese problema es un algoritmo de *búsqueda binaria*: siempre&nbsp;adivina el valor *medio*. De esa manera, eliminas la mitad de las posibilidades con cada adivinanza. Podemos utilizar una estrategia similar para buscar una palabra en una lista de palabras.

:::{endnote}
Podrías haber escrito un programa de adivinanza de números más sencillo: la computadora podría adivinar el número 1, luego el 2, luego el 3, y así sucesivamente hasta encontrar el número. Eso sería un algoritmo de *búsqueda lineal*; es más fácil de codificar, pero tarda más en ejecutarse porque cada vez que hace una adivinanza errónea, elimina solo esa adivinanza. Con la búsqueda binaria, cada adivinanza incorrecta elimina la *mitad* de posibilidades a la vez.
:::

{anchor}`vocab-1`

::::{vocab}
:size: full

\: **Búsqueda binaria**

{ap-standard}`AAP-2.P.1, AAP-2.P.2`

Un algoritmo de **búsqueda binaria** (*binary search*) comienza en medio de una lista *ordenada* y elimina repetidamente la mitad de la lista hasta que se encuentra el valor deseado o se han eliminado todos los elementos.

{ap-standard}`AAP-2.O.1`

:::{sidenote}
:size: big

Aprendiste acerca de lista transpuesta en&nbsp;[Unidad 2 Laboratorio 2 Página 3: Comprobación de cada respuesta del cuestionario](../../2-complexity/2-data-structures-art/3-traversing-list.md).
:::

La búsqueda lineal hace un recorrido *completo* de la lista. La búsqueda binaria ahorra tiempo al hacer un recorrido *parcial* de la lista.
::::

:::{endnote}
Lo único que casi todo el mundo sabe de las computadoras es que utilizan binarios: unos y ceros. La búsqueda binaria no tiene nada que ver con eso. La palabra "binario" solo significa "dos", ya sean dos dígitos o dos mitades.
:::

::::{for-you-to-do}
1. ![Escribe tus ideas](../../../../img/icons/write-out-thoughts.es.png) Compara&nbsp; el bloque de `búsqueda binaria` con tu código de [Página 1: Adivina mi número](1-sorted-lists.md). ¿Qué partes son iguales? ¿Qué partes son diferentes?

   ```{image} ../../../../img/5-algorithms/binary-search-block-definition.es.png
   :alt: "búsqueda binaria para (valor) en (datos) { variables locales (bajo) (alto) (índice actual) (elemento actual) unificar fijar (bajo) a (1) fijar (alto) a (longitud de (datos)) repetir hasta que ((bajo) > (alto)) { fijar (índice actual) a (promedio de (bajo) y (alto)) #comentario: Encuentra la palabra de en medio fijar (elemento actual) a (elemento (índice actual) de (datos)) si ((elemento actual) = (valor)) { reportar (verdadero) } si no { si ((elemento actual) > (valor)) #comentario: Elimina la mitad de la lista { fijar (alto) a ((índice actual) – (1)) } sino { fijar (bajo) a ((índice actual) + (1)) } } } reportar (falso) }"
   :class: indent
   ```

   :::{endnote}
   &nbsp; El bloque `>`&nbsp; (así como los bloques `<` y `=` ) compara las palabras alfabéticamente:

   ```{image} ../../../../img/5-algorithms/carrot-gt-banana-reporting.es.png
   :alt: "(zanahoria) > (plátano) reporta verdadero"
   :class: indent
   ```

   ```{image} ../../../../img/5-algorithms/apple-gt-banana-reporting.es.png
   :alt: "(manzana) > (plátano) reporta falso"
   :class: indent
   ```
   :::

2. Comprueba si ¿"seperar" está escrito correctamente utilizando la&nbsp; `búsqueda binaria` para buscar la palabra en la lista de&nbsp; {var}`100,000 palabras (ordenadas)`.

3. Prueba la `búsqueda binaria` con algunas palabras que sabes que están escritas correctamente y otras que sabes que están incorrectas.

4. Ahora utiliza la `búsqueda binaria`&nbsp; para buscar las mismas palabras en las {var}`100,000 palabras`desordenadas.

5. {ap-standard}`AAP-2.P.2`

   ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)¿Por qué funciona en una lista pero no en la otra?
::::

El bloque `contiene` no puede hacer ninguna suposición sobre la lista en la que estás buscando, pero si solo estás buscando una cosa en una lista ordenada puedes utilizar la búsqueda binaria.

::::{take-note}
{ap-standard}`AAP-2.P.2`

Dos cosas afectan&nbsp; la posibilidad que utilices un algoritmo de búsqueda binario:

- ¿Qué pregunta estás intentando responder? ¿Estás buscando *una* cosa en una lista o estás encontrando *todas* las cosas de la lista con algunas características?
- ¿Cuáles son las condiciones de tus datos? ¿Están ordenados o desordenados?

:::{div}
:class: bjc-table bordered center standard

<table>
<tr><td></td><th scope="col">encuentra un valor</th><th scope="col">encuentra muchos valores</th></tr>
<tr><th scope="row">Datos ordenados</th><td>puedes usar búsqueda binaria</td><td>debes usar búsqueda lineal</td></tr>
<tr><th scope="row">Datos desordenados</th><td>debes usar búsqueda lineal</td><td>debes usar búsqueda lineal</td></tr>
</table>
:::
::::

:::{endnote}
Si estás trabajando con listas cortas, no es tan importante el algoritmo que utilices. Es cuando se trata de muchos datos que tienes que pensar cuidadosamente sobre el algoritmo.
:::

:::::{for-you-to-do}
6. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.P part b, AAP-2.P.2"

   Para utilizar una búsqueda binaria, los datos deben ser...

   :::{choice} binarios
   Todos los datos de una computadora se representan mediante binarios (unos y ceros), pero eso no tiene nada que ver con las búsquedas binarias, que se comparan con el valor medio para elegir cuál de las dos mitades eliminar.
   :::

   :::{choice} ordenados
   :correct:

   ¡Correcto! Si los datos están ordenados, la comparación con el valor medio te dará una buena información sobre qué mitad de los datos debes guardar.
   :::

   :::{choice} desordenados
   Si los datos no están ordenados, no puedes estar seguro de que se pueda eliminar todo lo que está antes o después del valor medio.
   :::

   :::{choice} lineales
   "Lineal" es el nombre de otro algoritmo de búsqueda, no una propiedad de los datos.
   :::
   ::::

   {anchor}`self-check-2`

   ::::{self-check}
   ¿Cuál de las siguientes preguntas se puede responder con una búsqueda binaria, suponiendo que los datos estén ordenados? Marca todas las que apliquen:

   :::{choice} ¿Cuál es el número de teléfono de mi amigo Rasheed?
   :correct:

   ¡Correcto! Estás buscando por **un** número de teléfono en la lista.
   :::

   :::{choice} Dame una lista de todas las canciones de Beyoncé.
   Tenemos que contrar **todas** las canciones de Beyoncé, no solo una.
   :::

   :::{choice} Dime si el pan está en la lista de compras.
   :correct:

   ¡Correcto! Estás buscando **un** artículo en la lista.
   :::

   :::{choice} ¿Quién de mi lista de contactos vive en la Gran Avenida?
   La lista de tus contactos está probablemente **ordenado por nombre**, no por dirección. También, puede haber **más de una** persona que viva en la Gran Avenida.
   :::
   ::::
:::::

::::{if-time}
7. Construye un corrector ortográfico.

   :::{endnote}
   Utiliza <img src="../../../../img/blocks/split-by-whitespace.es.png" alt="split () by (whitespace)" width="190"> para convertir el texto de entrada en una lista.
   :::

8. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)¿Debe tu corrector ortográfico buscar en el diccionario cada palabra del texto o buscar en el texto cada palabra del diccionario?
::::
