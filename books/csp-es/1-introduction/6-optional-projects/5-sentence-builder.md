# Modelar el lenguaje

:::{learn}
**En este proyecto**, usarás reporteros y listas para crear un programa capaz de crear un lenguaje más complicado que el proyecto Chisme.
:::

::::{for-you-to-do}
:::{sidenote}
- **sustantivos** (cosas)
- **verbos** (acción)
- **adjetivos** (describen cosas)
- **adverbios** (describen la acción)
- **determinantes** (identifican—te dicen *qué* cosa)
- **preposiciones** (indican relaciones)
:::

1. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/1-introduction/U1-ModelingLanguage.es.xml)

   Contiene seis reporteros, cada uno de los cuales reporta una palabra aleatoria de una lista de palabras en esa categoría.

2. Prueba cada bloque para ver lo que hace. Luego cambia estas listas como quieras para incluir tus propios sustantivos, verbos, etc.

3. Crea un reportero llamado `oración simple` que reporte una oración simple usando los bloques `determinante aleatorio`, `sustantivo aleatorio` y `verbo aleatorio`

   ```{image} ../../../../img/1-introduction/simple-sentence-reporting.es.png
   :alt: "oración simple que reporta 'un niño salta'"
   :class: indent
   ```

4. Se pueden construir oraciones más complicadas a partir de varios sintagmas. Crea estos reporteros de sintagmas:

   1. ![bloque reportero verde de sintagma nominal verde](../../../../img/3-lists/noun_phrase.es.png) debe unir palabras de dos categorías para formar sintagmas como "el sándwich" o "una jirafa", o de tres categorías para crear sintagmas como "el niño pequeño", "una jirafa verde" o "nuestro viejo sándwich".

   2. ![bloque reportero verde de sintagma preposicional](../../../../img/3-lists/prep_phrase.es.png) debe combinar una preposición con un `sintagma nominal` para crear sintagmas como "cerca del niño pequeño" o "sobre una pizza sabia".

      :::{take-note}
      Usar `sintagma nominal` para definir `sintagma preposicional` es un buen ejemplo de abstracción. Si luego cambia `sintagma nominal` para incluir nombres de personas, `sintagma preposicional` seguirá funcionando.
      :::

   3. ![bloque reportero verde de sintagma verbal](../../../../img/3-lists/verb_phrase.es.png) debe reportar solo un verbo como "salta" o une un verbo y un adverbio para crear combinaciones como "salta tristemente", "duerme la siesta rápidamente" o "piensa con sueño".

   :::{endnote}
   Estos sintagmas serán correctos gramaticalmente, pero no necesariamente tendrán sentido. Por ejemplo, `sintagma nominal` podría generar "una pizza cansada".
   :::

5. Luego, haz una `oración complicada` de reportero que combine un sintagma nominal, un sintagma verbal y un sintagma preposicional.

   ```{image} ../../../../img/1-introduction/complicated-sentence-reporting.es.png
   :alt: "oración complicada que reporta 'mi elefante tonto frente a tu elefante cansado se sienta rápidamente'"
   :class: indent
   ```
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Ocasionalmente, incluye nombres de personas en lugar de un `sintagma nominal`. Entonces, en lugar de algo como "mi tonto elefante", el programa a veces podría usar "Jamie" u otros nombres.
2. Los sintagmas nominales no siempre tienen que tener un adjetivo. Pueden no tener ninguno, o tener dos o más. Añade algo de variedad.
:::
::::
