# `Mantener` elementos de una lista

:::{learn}
**En esta página**, usarás predicados con el bloque `mantener` para mantener elementos en una lista que tienen características específicas.
:::

Como ya sabes, los predicados se pueden usar con condicionales para decidir *cuándo* *hacer* algo; también se pueden usar con `mantener` para decidir *cuáles* elementos deben quedarse en la lista. Los bloques ![mantener los elementos de 'ranura de entrada de predicado' de 'ranura de entrada de lista'](../../../../img/blocks/keep.es.png) toman una lista y un predicado como entrada, y reportan una nueva lista manteniendo solo los elementos de la lista de entrada que hacen que la condición del predicado sea verdadera.

Por ejemplo, la siguiente expresión encontrará palabras de la {var}`lista de palabras` que tienen v como su primera letra. El *espacio de entrada en blanco* es donde se coloca cada elemento de la lista para decidir si mantenerlo.

```{image} ../../../../img/2-complexity/keep-example-6.es.png
:alt: "mantener los elementos donde ((letra(1) de ( )) = (v)) de (lista de palabras)"
:class: indent
```

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Cadena** e **índice**

- {ap-standard}`AAP-1.C.4`

  Una **cadena** (*string*) es una secuencia ordenada de caracteres.

- {ap-standard}`AAP-1.C.3 (strings)`

  [Ya aprendiste](../2-data-structures-art/2-quizzes.md) la palabra **índice** (*index*) para la posición de un elemento en una lista. La misma palabra se utiliza para la posición de un carácter en una cadena (por ejemplo, una letra en una palabra). Entonces, la primera entrada de `letra` es el índice.
:::

::::{take-note}
**Tú escribes el predicado que realiza la verificación; `mantener` aplica el predicado a cada elemento de la lista de entradas y luego reporta la lista de elementos que hacen que el predicado sea `verdadero`**.

Ten en cuenta que el espacio de entrada en blanco en el predicado es *requerido*; aquí es donde va cada elemento de la lista cuando el predicado lo comprueba.

:::{endnote}
El bloque `letra` en la paleta se parece a ![letra (1) de (mundo)](../../../../img/blocks/letter-1-of-world.es.png). Tienes que eliminar el "mundo" para hacer que haya un espacio en blanco donde lo necesites.
:::
::::

::::{for-you-to-do}
1. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/2-complexity/U2L3-KeepingData.xml)

   :::{endnote}
   Este proyecto contiene dos ejemplos de expresiones `mantener` y un procedimiento `inicializar lista` (puedes mirar adentro para ver lo que hace).
   :::

2. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Experimenta con estos ejemplos de `mantener`. Discute y luego explica *por escrito* qué significan estas expresiones.

   ```{image} ../../../../img/2-complexity/keep-example-4.es.png
   :alt: "mantener los elementos ((longitud de ()) = (5)) de {manzana, plátano, naranja, uva, kiwi, mango, sandía} reporta {mango}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/keep-example-7.es.png
   :alt: "mantener los elementos (no(es () un (número)?)) de {5, :), seis, 7, elefante, 3} reporta {5,7,3}"
   :class: indent
   ```
::::

El primer ejemplo mantiene entradas de cierta *longitud*; por cada palabra de la lista se le pregunta si su longitud es 5, y solo se mantienen las que tienen cinco letras. El segundo ejemplo mantiene entradas que *no son números*; a cada elemento de esta lista se le pregunta "¿Este elemento *no* es un número?" y solo se mantienen los elementos que no son números.

Hay dos bloques de `longitud` en Snap!. Una (![longitud ()](../../../../img/blocks/length-of-blank-operator.es.png)) está diseñada para cadenas y la otra(![longitud ()](../../../../img/blocks/length-list.es.png)) para listas.

::::::{for-you-to-do}
3. Si no ves una lista de palabras en el escenario, ejecuta `inicializar lista`. Luego usa `mantener` para responder estas preguntas:

   1. ¿Cuántas palabras de 12 letras hay en la {var}`lista de palabras`?
   2. ¿Cuántas palabras de 15 letras hay en la {var}`lista de palabras`?
   3. ¿Cuántas palabras de 17 letras hay en la {var}`lista de palabras`?

4. {anchor}`self-check-1`

   :::::{self-check}
   :standard: "AAP-2.E"

   ¿Qué pondrías en el anillo gris para encontrar todos los elementos de la lista que comienzan con la letra “a”?

   ```{image} ../../../../img/2-complexity/2-3-5-keep-blank-fruits-es.png
   :alt: "mantener los elementos ([anillo gris]) de (lista(manzana, banana, naranja, uva))"
   :class: indent
   ```

   ::::{choice}
   ```{image} ../../../../img/2-complexity/2-3-5-letter-1-of-a-es.png
   :alt: "letter (1) of (a)"
   :class: noshadow
   ```

   :::{feedback}
   Este código solo verifica la primera letra del carácter individual "a" (que es "a"), no los elementos de la lista.
   :::
   ::::

   ::::{choice}
   :correct:

   ```{image} ../../../../img/2-complexity/2-3-5-letter-1-blank-a-es.png
   :alt: "(letter (1) of ()) = a"
   :class: noshadow
   ```

   :::{feedback}
   ¡Correcto! Este código extrae correctamente la primera letra de cada elemento de la lista y comprueba si es "a".
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/2-complexity/2-3-5-item-1-blank-a-es.png
   :alt: "(item (1) of ()) = a"
   :class: noshadow
   ```

   :::{feedback}
   Este código genera un error porque intenta calcular, por ejemplo, ELEMENTO 1 de (MANZANA), pero MANZANA no es una lista.
   :::
   ::::

   ::::{choice}
   ```{image} ../../../../img/2-complexity/2-3-5-letter-1-list-a-es.png
   :alt: "(letter (1) of (list(empty)) = a"
   :class: noshadow
   ```

   :::{feedback}
   Esta sintaxis no es válida para comprobar la primera letra de cada elemento de la lista. Este código busca la primera letra de una lista vacía.
   :::
   ::::
   :::::

5. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "AAP-2.E"

   ¿Cuál de los siguientes elementos, si estuviera en la {var}`lista misteriosa`, estaría en la lista que informa este bloque? Seleccione todas las opciones que correspondan.

   ```{image} ../../../../img/2-complexity/2-3-5-keep-notnumber-length10-mystery-es.png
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
::::::
