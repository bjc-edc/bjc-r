# Transformar cada elemento de la lista

:::{learn}
**En esta página**, utilizarás el bloque `mapear` para crear un bloque `iniciales del nombre` y luego usarás `mapear` junto con `iniciales del nombre` para encontrar las iniciales de todos tus contactos.
:::

:::::{dialogue}
:::{div}
:class: stagedir

Morgan, Jasmine y Omar están creando un bloque `iniciales del nombre` que acepta un contacto como entrada y reporta las iniciales de esa persona.

```{image} ../../../../img/3-lists/initials-reporting.es.png
:alt: "iniciales del nombre (nombre del contacto ((elemento (1) de (lista de contactos)) reporta 'BA'"
:class: indent
```
:::

<strong>Jasmine:</strong> usé el bloque ![dividir () por ('punto rosa que indica un carácter de espacio')](../../../../img/blocks/split-by.es.png) para dividir el nombre completo del contacto en una lista de sus nombres, y luego uní la primera letra de cada nombre:

```{image} ../../../../img/3-lists/initials-definition.es.png
:alt: "iniciales del contacto: (contacto) { variables de programa (lista de nombres) establecer (lista de nombres) en (dividir (nombre de contacto (contacto)) por (palabra)) reporta (unir (letra (1) de (elemento(1) de (lista de nombres))) (letra (1) de (elemento(2) de (lista de nombres)))) }"
:class: indent
```

::::{endnote}
:::{dropdown} ¿Cuál es la diferencia entre dividir por espacios y dividir por palabras?
¡Inténtalo! (Cada punto rosa representa un espacio).

```{image} ../../../../img/3-lists/split-space.es.png
:alt: "separar \"hola␠␠␠␠␠␠␠mundo\" por (␠)"
:class: indent
```

```{image} ../../../../img/3-lists/split-word.es.png
:alt: "separar \"hola␠␠␠␠␠␠␠mundo\" por palabra"
:class: indent
```

En un caso, `dividir` se centra en los caracteres exactos de la cadena. En el otro caso, te está dando lo que realmente quieres: las palabras en el nombre del contacto. En un nivel inferior de abstracción, el texto está hecho de caracteres y miras a través de cada uno de los caracteres. Pero en un nivel superior de abstracción (como cuando estás leyendo), el texto se compone de palabras. Snap! te permite pensar en este nivel superior de abstracción.
:::
::::

<strong>Morgan:</strong> Pero, ¿qué pasa con alguien que tiene tres nombres como Martin Luther King? Solo reportaría "ML" para él.

<strong>Omar:</strong> Ah, eso es porque el bloque solo toma la primera letra de los elementos 1 y 2. Tenemos que agregar `letra (1) de (elemento (3) de (lista de nombres))`.

<strong>Jasmine:</strong> Pero, ¿y si alguien tiene aún más nombres? En la familia de mi tía cada uno tiene cinco o seis nombres...

<strong>Omar:</strong> Bueno, entonces necesitamos tomar `letra (1) de` *cada* elemento en la {var}`lista de nombres`. Eso suena como si lo que necesitáramos fuera una *función de orden superior*. Las funciones de orden superior son buenas para hacer cosas con elementos individuales de una lista.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Función de orden superior**

Una **función de orden superior** (*higher-order function*) es una función que toma una función como entrada (o reporta una función como salida).
:::
:::::

:::{for-you-to-do}
1. Crea y experimenta con estos ejemplos de la función `mapear`.

   ```{image} ../../../../img/3-lists/map-join-s.es.png
   :alt: "mapear (unir( )(s)) sobre (lista{bloque, programa, Booleana})"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/map-3x.es.png
   :alt: "mapear ((3) * ( )) sobre (lista{7, 8, 1})"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/map-letter-1.es.png
   :alt: "mapear (letra (1) de ( )) sobre (lista{rebotar, unir, limpiar})"
   :class: indent
   ```

2. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Discute y luego explica por escrito qué significan estas expresiones.
:::

El bloque ![asignar 'ranura de entrada de reportero' sobre 'ranura de entrada de lista'](../../../../img/blocks/map.es.png) toma dos entradas: una función (un reportero con un espacio de entrada en blanco) y una lista, y reporta una nueva lista en la que cada elemento es el resultado de llamar a la función con un elemento de la lista original como entrada. Por ejemplo:

```{image} ../../../../img/3-lists/map-example-2.es.png
:alt: "mapear(unir( )(s)) sobre (enumerar {gato, perro, pájaro}) reportar {gatos, perros, pájaros}"
:class: indent
```

```{image} ../../../../img/3-lists/map-example-3.es.png
:alt: "mapear(redondeado ( )) sobre (lista{3.14159, 87, 5.4}) reportar {3, 87, 5}"
:class: indent
```

:::::{take-note}
**Tú eliges la función que describe el resultado de un elemento de entrada y `mapear` aplica esa función a cada elemento en la lista de entrada y luego reporta la lista de valores de resultado.** Si tu función tiene `elemento 1 de` o `elemento 2 de` en ella, probablemente esté tratando de hacer la parte del trabajo de `mapear`.{anchor}`hofreview`

`mapear` es una función de orden superior al igual que `mantener` y `combinar`. La función mapeada sobre la lista siempre tiene una ranura de entrada en blanco. Aquí es donde va el elemento de la lista cada vez que se realiza la función.

::::{endnote}
Esta imagen muestra cómo se podrían usar las tres funciones de orden superior:

```{image} ../../../../img/3-lists/hof-chart.png
:alt: "imagen del mapear transformando cada elemento, mantener bloqueando algunos elementos de entrada para que no aparezcan en el resultado y combinar superponiéndolos en un icono"
:class: indent
:height: 157px
```

:::{dropdown} Observa las expresiones de funciones de orden superior con estos procedimientos de formas (imaginarias).
```{image} ../../../../img/3-lists/map-list-figures.es.png
:alt: "mapear (sombrear figura ()) sobre (lista de figuras)"
:class: indent
```

```{image} ../../../../img/3-lists/keep-list-figures.es.png
:alt: "mantener elementos (¿es () un polígono?) sobre (lista de figuras)"
:class: indent
```

```{image} ../../../../img/3-lists/combine-list-figures.es.png
:alt: "combinar (lista de figuras) usando (superposición ())"
:class: indent
```
:::

:::{dropdown} Aquí hay una revisión rápida de las funciones de orden superior `mapear`, `mantener` y `combinar`.
- `Mapear` realiza una función en cada elemento de una lista y reporta la lista de elementos modificados.

  ```{image} ../../../../img/3-lists/map-example-1.es.png
  :alt: "mapear(( )-(1)) sobre (lista (96) (-100) (4.7)) reporta 95, -101, 3.7"
  :class: indent
  ```

- `Mantener` usa una función de predicado (una pregunta de verdadero/falso) para verificar cada elemento en una lista y reporta los elementos que hacen que el predicado sea verdadero. (Aprendiste sobre `mantener` en [Unidad 2 Laboratorio 3, Página 5: `Mantener` elementos de una lista](../../2-complexity/3-predicates/5-keeping-list-items.md)).

  ```{image} ../../../../img/3-lists/keep-items-(last-letter-h)-reporting.es.png
  :alt: "mantener (elementos (letra última de () igual a h) de lista (día, jefe, polilla, caja, mariposa, cepillo, camello, mosca, mito, cerrojo))"
  :class: indent
  ```

- `Combinar` usa una función de combinación (una función con dos entradas) para reportar los resultados de combinar todos los elementos en una lista que usen esa función. (Aprendiste sobre `combinar` en [Unidad 2 Laboratorio 4, Página 3: Más reporteros matemáticos](../../2-complexity/4-making-computers-do-math/3-other-math-reporters.md).)

  ```{image} ../../../../img/3-lists/combine-simple-example.es.png
  :alt: "combinar (lista {0, 1, 2}) con(()+()) reportar 3"
  :class: indent
  ```
:::
::::
:::::

::::::{for-you-to-do}
3. Si aún no está abierto, abre tu proyecto U3L2-ListaDeContactos.

4. Usa `mapear` y `combinar` juntos para crear un reportero de `iniciales del nombre` que toma un nombre como entrada y reporte las iniciales de esa persona.

   ```{image} ../../../../img/3-lists/initials-reporting.es.png
   :alt: "iniciales del nombre (nombre del contacto ((elemento (1) de (lista de contactos)) reporta 'BA'"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/initials-reporting-mlk.es.png
   :alt: "iniciales del nombre (Martin Luther King) reporta 'MLK'"
   :class: indent
   ```

5. Prueba y depura tu bloque `iniciales del nombre`.

6. Crea una expresión para reportar una lista de las iniciales de todos tus contactos.

   ::::{endnote}
   :::{dropdown} ¿Necesitas una pista sobre cómo reportar las iniciales de todas las personas de tu lista de contactos?
   Primero, crea una expresión para reportar una lista de los nombres de todos tus contactos.

   ```{image} ../../../../img/3-lists/contact-list-list-view.es.png
   :alt: "observador de la lista de contactos en la vista de lista"
   :class: indent
   ```

   <span style="padding-right: 1em; padding-left: 1em; font-size: 36px;">→</span> ![lista en vista de lista que contiene tres elementos: Betsy Anderson, Morgan Preston, Omar Hernandez](../../../../img/3-lists/names.png)
   :::
   ::::

   ```{image} ../../../../img/3-lists/contact-list-list-view.es.png
   :alt: "observador de la lista de contactos en la vista de lista"
   :class: indent
   ```

   <span style="padding-right: 1em; padding-left: 1em; font-size: 36px;">→</span> ![lista en la vista de lista que contiene tres elementos: BA, AP, GA](../../../../img/3-lists/initials.png)

7. {anchor}`self-check-1`

   ::::{self-check}
   ¿Cuáles de las siguientes afirmaciones son verdaderas acerca de esta lista?

   ```{image} ../../../../img/3-lists/words_numbers.es.png
   :alt: "asignar a (números y palabras) el valor {conejo, 5, beneficio, es, 34, papalote, 2, 305, el, 61}"
   :class: indent
   ```

   :::{choice} ![mapear (letra (1) de ()) sobre (números y palabras)](../../../../img/3-lists/check2mapc1.es.png) reporta la lista {r, 5, b, i, 3, k, 2, 3, t, 6}.
   :correct:

   Correcto.
   :::

   :::{choice} ![mapear (elemento (1) de ()) sobre (palabras y números)](../../../../img/3-lists/check2mapc2.es.png) reporta la lista {conejo}.
   El espacio en blanco en `elemento de` espera una lista como entrada, pero `mapear` coloca un único elemento de {var}`palabras y números,` en ese espacio.
   :::

   :::{choice} Las dos anteriores.
   La lista de entrada ({var}`palabras y números`) contiene cadenas de texto (no listas), por lo que el espacio en blanco en la función de entrada debe esperar una cadena de texto (no una lista).
   :::

   :::{choice} Ninguna de las anteriores.
   `Mapear` realiza la función de entrada sobre cada elemento en la lista de entrada.
   :::
   ::::

8. {anchor}`self-check-2`

   :::::{self-check}
   ¿Cuáles de las siguientes afirmaciones son verdaderas acerca de esta lista?

   ```{image} ../../../../img/3-lists/check1capitals.es.png
   :alt: "asignar a (capitales) el valor {{Augusta, Maine}, {Boise, Idaho}, {Columbia, Carolina del Sur}, {Des Moines, Iowa}}"
   :class: indent
   ```

   Elige **todos** los que correspondan.

   ::::{endnote}
   :::{dropdown} ¿Por qué no usar un tipo de datos abstractos?
   La lista dentro de una lista que se muestra arriba deja más claro ahora que responde a este elemento de autocomprobación cuál es la estructura, pero tienes razón, en un programa real sería mejor usar un tipo de dato abstracto:

   ```{image} ../../../../img/3-lists/capitals-adt-reporting.es.png
   :alt: "estado: (Augusta) capital: (Maine)"
   :class: indent
   ```
   :::
   ::::

   :::{choice} ![mapear (elemento (1) de ()) sobre (capitales)](../../../../img/3-lists/check2mapc3.es.png) reporta la lista {Augusta, Boise, Columbia, Des Moines}.
   :correct:

   Correcto.
   :::

   :::{choice} ![mapear (elemento (1) de ()) sobre (capitales)](../../../../img/3-lists/check2mapc3.es.png) reporta la lista {Augusta, Maine}.
   No. `Mapear` realiza la función de entrada en *cada elemento de la lista*, no en toda la lista. La expresión `elemento (1) de (capitales)` (sin usar `mapear` en absoluto) reportaría la lista {Augusta, Maine}.
   :::

   :::{choice} ![mapear (letra (1) de ()) sobre (capitales)](../../../../img/3-lists/check2mapc4.es.png) reporta la lista {A, B, C, D}.
   No. Puede encontrar la primera letra de una palabra, pero no la primera letra de una lista. La expresión `mapear (letra (1) de (elemento (1) de ( ))) sobre (capitales)` reportaría la lista {A, B, C, D}.
   :::

   :::{choice} ![mapear (todos menos el primero de ()) sobre (capitales)](../../../../img/3-lists/check2mapc5.es.png) reporta la lista {Maine, Idaho, Carolina del Sur, Iowa}.
   No. Esta es complicada. Lo que se reporta es en realidad una lista de listas de un elemento: {{Maine}, {Idaho}, {Carolina del Sur}, {Iowa}}. Es posible que desees probarlo en Snap!. La expresión`mapear (elemento (2) de ()) sobre (capitales)` reportaría la lista {Maine, Idaho, Carolina del Sur, Iowa}.
   :::

   :::{choice} ![mapear (todos menos el primero de ()) sobre (capitales)](../../../../img/3-lists/check2mapc5.es.png) reporta la lista {{Boise, Idaho}, {Columbia, Carolina del Sur}, {Des Moines, Iowa}}.
   No. `Mapear` realiza la función de entrada en *cada elemento de la lista*, no en toda la lista. La expresión `todas menos la primera de (capitales)` (sin usar `mapear` en absoluto) reportaría la lista de listas {{Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}.
   :::
   :::::

9. Lee los dos guiones a continuación; ambos realizan la misma función. ![Escribe tus pensamientos](../../../../img/icons/write-out-thoughts.es.png) Da dos razones por las que se prefiere el uso de la abstracción en el segundo ejemplo.

   ```{image} ../../../../img/3-lists/abstraction-example-for-each.es.png
   :alt: "variables de programa (nombres de contactos) asignar a (nombres de contactos) el valor de (lista) para cada (contacto) de (lista de contactos) { añadir (nombre de contacto: (contacto)) a (nombres de contactos) } reporta (nombres de contactos)"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/abstraction-example-map.es.png
   :alt: "mapear (nombre del contacto: ()) sobre (lista de contactos)"
   :class: indent
   ```

10. :::{todo}
    This new multiple-choice quizlet misbehaves if you only select some of the correct responses. Need to fix. --MF, 1/13/21
    :::

    {anchor}`self-check-3`

    ::::{self-check}
    Considera esta lista de cuadrados:

    ```{image} ../../../../img/3-lists/squares.es.png
    :alt: "asignar a (cuadrados) el valor {1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225}"
    :class: indent
    ```

    ¿Cuál de las siguientes expresiones reportará una lista? Elige todas las que correspondan.

    :::{choice} ![mapear (raíz cuadrada de ()) sobre (cuadrados)](../../../../img/3-lists/check2squares1c1.es.png)
    :correct:

    Correcto.
    :::

    :::{choice} ![mantener los elementos donde (() módulo (2) = 0) de (cuadrados)](../../../../img/3-lists/check2squares1c2.es.png)
    :correct:

    Correcto.
    :::

    :::{choice} ![combinar los elementos de (cuadrados) con (()+())](../../../../img/3-lists/check2squares1c3.es.png)
    No, + reporta un número, entonces en este caso `combinar` reportará un número.
    :::

    :::{choice} ![mantener elementos donde (letra (longitud de ()) de () = 1) de (cuadrados)](../../../../img/3-lists/check2squares1c4.es.png)
    :correct:

    Correcto.
    :::

    :::{choice} ![combinar los elementos de (cuadrados) con (unir ()())](../../../../img/3-lists/check2squares1c6.es.png)
    No.Unir (1,4) reportará 14.
    :::

    :::{choice} ![mapear ((0)-()) sobre (cuadrados)](../../../../img/3-lists/check2squares1c7.es.png)
    :correct:

    Correcto.
    :::
    ::::
::::::

:::::{take-it-further}
::::{div}
:class: list-upper-alpha

1. Haz clic en la imagen para cargar este proyecto de base de datos:

   :::{sidenote}
   Datos obtenidos de *Estructura e interpretación de programas informáticos* de Abelson y Sussman. Licencia Creative Commons.
   :::

   [<img src="../../../../img/3-lists/microshaft-database.es.png" alt="bloque de lista que contiene nueve instancias del constructor &#x27;empleado, nombre: () puesto: () salario: ()&#x27; cada uno con varias entradas" class="indent">](snap:prog/3-lists/U3L2-Employee-Database.es.xml)\
   Esta es la lista de empleados de una pequeña empresa. Cada una de las listas más pequeñas contiene el nombre de una persona, el puesto y el salario anual.

   "Esta empresa gasta más dinero en los grandes jefes que en las personas que hacen el trabajo", dice Alyssa. ¿Tiene razón? Escribe una expresión para calcular los salarios totales de todos los que cobran menos de 100,000 dólares al año. Luego encuentra el total de todos los que cobraron más de 100,000 dólares al año.

2. Ben sugiere que los resultados serán más convincentes en forma de una lista que contenga ese total y todos los nombres de las personas en esa categoría (que cobren menos de 100,000 dólares, por ejemplo). Entonces, si hay cinco personas en esa categoría, tu lista tendrá seis elementos: primero el total de los salarios y luego los nombres de las personas. Prueba esto tanto para los que cobran menos de 100,000 dólares como para más de 100,000 dólares.

3. Encuentra el salario *promedio* de las personas que cobran menos de 100,000 dólares al año.
::::
:::::
