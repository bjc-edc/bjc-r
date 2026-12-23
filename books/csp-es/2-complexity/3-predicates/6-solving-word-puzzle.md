# Resolver un crucigrama

:::{todo}
Nobody would have to ask a computer "Does spaghetti have 5 letters?" The block should be retitled WORD ( ) HAS ( ) LETTERS so that it looks more sensible. --bh

Then chase the change forward into 5.1 starting on page 2, editing started files, solutions, and TG in both units as needed. --MF, 7/14/20
:::

:::{learn}
**En esta página**, resolverás un crucigrama combinando predicados usando el bloque `y`. Luego usarás los predicados resultantes con `mantener` para encontrar las palabras con unas características específicas.

```{image} ../../../../img/2-complexity/radiux.es.png
:alt: "mantener los elementos donde {¿La palabra 'ranura de entrada vacía' tiene 6 letras? y {¿La letra '1' de la palabra 'ranura de entrada vacía' es la letra 'r'? y ¿La letra '3' de la palabra 'ranura de entrada vacía' es la letra 'd'?} lista de palabras} reporta 'reduce', redime', 'redada'"
:class: indent
```
:::

:::::{for-you-to-do}
1. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/2-complexity/U2L3-WordPuzzleSolver.es.xml)

2. Has usado el bloque de ![longitud del texto ()](../../../../img/blocks/length-of-blank-operator.es.png) en la paleta Operadores junto con `=` y `mantener` para encontrar palabras de cierta longitud en la lista de {var}`palabras`.

   1. Vuelve a armar ese guion para que puedas encontrar todas las palabras que tienen 8 letras.

   2. Encuentra todas las palabras que tienen 11 letras.

   3. Ahora tienes una *expresión* que puedes editar para comprobar cualquier palabra para cualquier número de letras. Esta es una herramienta útil para tener. Crea y prueba un *bloque* de predicado que tome una palabra y un número como entrada y funcione así:

      ```{image} ../../../../img/2-complexity/does-orange-6-letters-true.es.png
      :alt: "¿La palabra (naranja) tiene (6) letras? reporta falso"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/does-apple-7-letters-false.es.png
      :alt: "¿La palabra (manzana) tiene (7) letras? reporta verdadero"
      :class: indent
      ```

3. Crea una *expresión* usando el bloque ![letra () de ()](../../../../img/blocks/letter-blank-of-blank.es.png) con `=` y `mantener` para encontrar palabras que tienen ciertas letras en ciertos lugares.

   1. Úsalo para encontrar todas las palabras que comienzan con la letra i.

   2. Encuentra todas las palabras que tengan la letra r como su cuarta letra.

   3. :::{sidenote}
      El título de tu bloque puede ser diferente del que se muestra aquí, siempre y cuando haga el mismo trabajo.
      :::

      Si aún no has convertido tu expresión en un *bloque* de predicado, hazlo ahora. Tu bloque debería funcionar así:

      ```{image} ../../../../img/2-complexity/is-letter-4-of-carrot-o-reporting-false.es.png
      :alt: "¿La letra (4) de (zanahoria)es la letra (o)? reporta falso"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/is-letter-2-of-giraffe-i-reporting-true.es.png
      :alt: "¿La letra (2) de (jirafa) es la letra (i)? reporta verdadero"
      :class: indent
      ```

4. **Trabaja con otra pareja.** Usa tus predicados, junto con `y` y `mantener` para resolver [este crucigrama del Laboratorio 3 de la Unidad 2](https://drive.google.com/open?id=1x8ShDe58qUQJDK8n97xoQGY4J4rw9aDsJCmkY-6SQc0).

   ::::{endnote}
   :::{comment}
   ¿Podemos insinuar esto?
   :::

   Por ejemplo, esta expresión busca palabras de 6 letras que comiencen con {var}`r` y tengan la {var}`d` como su tercera letra:

   ```{image} ../../../../img/2-complexity/radiux.es.png
   :alt: "mantener los elementos donde {¿La palabra 'ranura de entrada vacía' tiene 6 letras? y {¿La letra '1' de la palabra 'ranura de entrada vacía' es la letra 'r'? y ¿La letra '3' de la palabra 'ranura de entrada vacía' es la letra 'd'?} lista de palabras} reporta 'reduce', redime', 'redada'"
   :class: indent
   ```
   ::::

   ::::{div}
   :class: AP-only

   :::{sidenote}
   Todas las palabras del acertijo están relacionadas con el curso de AP sobre los Principios de Ciencias de la computación.
   :::
   ::::

   [<img src="../../../../img/2-complexity/crossword.jpg" alt="Resolver un crucigrama" class="indent">](https://drive.google.com/open?id=1x8ShDe58qUQJDK8n97xoQGY4J4rw9aDsJCmkY-6SQc0)

```{image} ../../../../img/icons/save-now.es.png
:alt: "Guarda tu trabajo"
:class: imageRight
```
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Crea y prueba un bloque de predicado que verifique si una letra específica está en una palabra. Ejemplos a continuación. Tu bloque debe:

   - Aceptar dos entradas: una {var}`letra` para verificar y una {var}`palabra`, y
   - Reportar si la entrada {var}`palabra` tiene o no la {var}`letra` de la entrada.

   ```{image} ../../../../img/2-complexity/is-w-in-boston-reporting-false.es.png
   :alt: "¿hay una letra (w) en (Boston)? reporta falso"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/is-w-in-new-york-reporting-true.es.png
   :alt: "¿hay una letra (w) in (New York)? reporta verdadero"
   :class: indent
   ```

2. ![Material complicado](../../../../img/icons/tough-stuff-mini.png) Crea este bloque:

   ```{image} ../../../../img/2-complexity/pattern-matcher.es.png
   :alt: "palabras que tienen (-e-u--c--g) de (lista de palabras)"
   :class: indent
   ```

   La primera entrada es un *patrón,* que es una palabra en la que algunas de las letras han sido reemplazadas por guiones (signos de menos).
:::
::::
