# Lenguaje de modelado: Plurales, Parte 1

:::{learn}
Siri y otros robots están programados para generar lenguaje. Siri habla; algunos robots escriben. Has desarrollado un programa, `chisme`, que escribe. **En este proyecto**, ampliarás las habilidades de la computadora con el lenguaje mediante el desarrollo de un bloque reportero, `plural`, que toma un sustantivo como entrada, deletrea correctamente y genera el plural.

```{image} ../../../../img/2-complexity/plural-day-with-result.es.png
:alt: "plural (día) reporta (días)"
:class: indent
```

![plural (jefe) reporta (jefes)](../../../../img/2-complexity/plural-boss-with-result.es.png)

Deletrear un plural puede parecer casi automático para una persona, pero no es simple: una computadora necesita un algoritmo para hacer esa tarea.
:::

::::{for-you-to-do}
:::{sidenote}
Este proyecto utiliza bloques ya cargados de la biblioteca "Palabras, frases" de Snap! Puedes cargar una biblioteca desde el menú Archivo Snap!<img src="../../../../img/1-introduction/file_button.png" alt="Botón de menú de archivo" height="1.6em"> en "Bibliotecas...".
:::

1. Para hacer este proyecto, necesitarás usar los nuevos bloques![última letra de ()](../../../../img/2-complexity/last-letter-of-169x27.es.png), y <img src="../../../../img/2-complexity/all-but-last-letter-of-231x27 pixels.es.png" alt="todas menos la última letra de ()">. También necesitarás![(lista () () () ()) contiene()](<../../../../img/2-complexity/(list-of-items)-contains-(some-item)-predicate.es.png>) y![unir () ()](../../../../img/2-complexity/join-117x27.es.png), que ya has usado en la Unidad 1 Laboratorio 2 Chisme.\
   [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](https://bjc.edc.org/bjc-r/prog/2-complexity/U2-plural.es.xml)\
   Prueba todas las expresiones (los nueve guiones de una línea) y experimenta con sus entradas hasta que estés seguro de que entiendes lo que hacen. Para cada expresión, di lo que hace ese guion *en general*, no solo lo que hace con esta entrada en particular. (Ejemplo:![última letra de (mariposa) reporta 'y'](../../../../img/2-complexity/last-letter-of-butterfly-with-result-y.es.png) reporta "y", pero necesitas decir qué reportará `última letra de` si, por ejemplo, "2017" fuera su entrada).

   :::{endnote}
   No necesitarás ![unir (t) (todas menos la primera letra de (cuando))](../../../../img/2-complexity/join-t-all-but-first-letter-of-when-343x33.es.png) para el proyecto, pero puede que te parezca interesante intentarlo no solo con "cuándo" como una entrada sino también con "dónde", "qué" y "por tanto". Los lingüistas utilizan evidencias como esta para entender la historia del lenguaje.
   :::

2. :::{sidenote}
   Elige el botón *reportero* cuando hagas `plural`.

   ![Imagen del cuadro de diálogo 'Crear un bloque' con la paleta 'Operadores' seleccionada y la forma de bloque 'Reportero' seleccionada. La paleta tiene 10 menús (Movimiento, Apariencia, Sonido, Lápiz, Listas, Control, Sensores, Operadores, Variables, Otro); un cuadro de texto; tres opciones de forma de bloque (en forma de rompecabezas/'Comando', ovalada/'Reportero' y hexagonal/'Predicado') etiquetadas como 'Seleccionar una forma'; dos casillas de radio ('para todos los objetos', que está marcada, y 'solo para este objeto', que no está marcada); y dos botones (Aceptar y Cancelar).](../../../../img/building-blocks/make-a-reporter.es.png)
   :::

   Aquí hay una forma de comenzar a construir el bloque `plural`. Construye esto y pruébalo al menos en "día", "jefe" y "medicina", para asegurarte de que funciona correctamente con esas palabras. Si no es así, edítalo y arréglalo.

   ```{image} ../../../../img/2-complexity/plural-(script).es.png
   :alt: "plural (palabra) { si (s = última letra de (palabra)) { reportar (unir (palabra) ('dos letras: es')) } reportar (unir (palabra) ('una letra: s')) }"
   :class: indent
   ```

3. **Depuración:** intenta encontrar palabras para las que esta versión de `plural` *no* funcione correctamente. Haz una lista de las palabras que encuentres. *Organiza esa lista*, clasificando las palabras en categorías según su última letra. Por ejemplo, se equivocará en algunas palabras que terminen con la letra "h". Intenta encontrar muchas palabras con las que se equivoque.

4. ***Guarda tu lista.***

   1. Crea una lista Snap! como esta ![lista: día, jefe, polilla, caja, mariposa, pincel... (el final de la imagen está recortado)](../../../../img/2-complexity/noun-list-for-testing-plural2.es.png) que contenga *todas* tus palabras de prueba (con las que se equivoque y con las que no).

   2. :::{div}
      :class: saveAs

      Guarda tu trabajo como <span class="text">"U2-Plural"</span>![Guarda tu trabajo como U2-Plural](../../../../img/icons/save-this-as.es.png) *Guarda tu archivo*. Necesitarás esta lista.
      :::

5. Tu bloque `plural` ahora debería funcionar correctamente para "día", "jefe" y "polilla", pero probablemente aún no funcione correctamente para la palabra "caja":

   ```{image} ../../../../img/2-complexity/plural-box-with-(wrong)-result.es.png
   :alt: "cuadro de sufijo s (con resultado incorrecto)"
   :class: indent
   ```

   Edita tu bloque `plural` para que funcione con palabras que terminan con "x". *Pruébalo* para asegurarte que funciona correctamente.![Guarda tu trabajo](../../../../img/icons/save-mini.png)
::::

Puedes hacer lo mismo para conjugar verbos en español o en algún otro idioma que elijas. Consulta la sección "Llevándolo más allá" en la parte inferior.

Vale la pena aprender los siguientes dos pasos, muy útiles para *probar* `plural` y en trabajos más avanzados más adelante, pero no esenciales para *construir* `plural`.

:::{for-you-to-do}
6. Utiliza `mapear` para probar *todas* las palabras de tu lista. Deja el espacio en `plural` *vacío*, como se ve aquí. El bloque `mapear` inserta cada elemento de la lista en ese espacio y reporta una lista de los resultados.

   ```{image} ../../../../img/2-complexity/map-plural-over-list-of-nouns.es.png
   :alt: "mapear (plural ( )) sobre 'lista: día, jefe, polilla, caja, mariposa, pincel...' (el final de la imagen está cortado)"
   :class: indent
   ```

   Por ahora, no te preocupes por las palabras con las que todavía se equivoca, siempre y cuando funcione para "día", "jefe", "polilla" y "caja".

7. En su secuencia de comandos `mapear`, reemplaza `plural` con![unir () (y)](<../../../../img/2-complexity/join-()-y.es.png>). Inténtalo. Ahora explica qué hace el bloque `mapear`, *en general*.

8. Experimenta con

   ```{image} ../../../../img/2-complexity/keep-items-such-that-(last-letter-of-(input)-equals-h)-from-test-list.es.png
   :alt: "mantener elementos (última letra de 'ranura de entrada vacía' = d) de 'lista: día, ciudad, jefe, red, caja, pared, camello, bruja, unidad, amigo, verdad...' (el final de la imagen está cortado)"
   :class: indent
   ```

   y

   ```{image} ../../../../img/2-complexity/keep-items-such-that-(last-letter-of-(input)-equals-y)-from-test-list.es.png
   :alt: "mantener elementos (última letra de 'ranura de entrada vacía' = o) de 'lista: día, ciudad, jefe, red, caja, pared, camello, bruja, unidad, amigo, verdad...' (el final de la imagen está cortado)"
   :class: indent
   ```

   para ver qué hacen. De nuevo, deja el espacio en `última letra de` *vacío*, como ves aquí. Ese es el marcador de posición para `mantener` para probar cada palabra de la lista. Explica qué hace el bloque `mantener`.
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Si conoces otro idioma, crea un bloque que tome un pronombre y un verbo como entrada y genere la forma correcta de ese verbo. Por ejemplo:

   ```{image} ../../../../img/2-complexity/conjugate-verb-(spanish)-for-nosotros-comer.es.png
   :alt: "verbo conjugado (español), pronombre: (nosotros) verbo: (comer) reporta 'comemos'"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/conjugate-verb-(spanish)-for-yo-tocar.es.png
   :alt: "verbo conjugado (español), pronombre: (yo) verbo: (tocar) reporta 'toco'"
   :class: indent
   ```
:::
::::
