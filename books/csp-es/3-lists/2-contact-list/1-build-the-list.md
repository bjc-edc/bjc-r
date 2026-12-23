# Crear el tipo de dato abstracto “contacto”

:::{learn}
**En este laboratorio**, desarrollarás una aplicación de base de datos de lista de contactos como la de tu teléfono.

**En esta página**, desarrollarás un **tipo de dato abstracto** (TDA) para almacenar y acceder a *datos de contacto* (nombre, dirección, número de teléfono, etc.).
:::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Tipo de datos abstracto (ADT)**

Un **tipo de datos abstracto** (*abstract data type*, ADT por sus siglas en inglés) es un tipo de dato personalizado que tiene un significado específico para tu programa. Aprendiste sobre los tipos de datos y los TDA en[Unidad 2 Laboratorio 2 Página 2: Planificación de una aplicación de cuestionario](course:csp/complexity/data-structures-art/quizzes).
:::

## Configuración de la lista de contactos

:::{for-you-to-do}
1. [![Haz clic para cargar un proyecto nuevo. Entonces guárdalo.](../../../../img/icons/load-save.es.png)](snap:prog/3-lists/U3L2-ContactList.es.xml)
2. Crea una variable global de {var}`lista de contactos`.
3. Inicializa la {var}`lista de contactos` como una lista vacía.
:::

:::{take-note}
<strong>¿Por qué mundial?</strong>

**Varias secuencias de comandos** en todo el proyecto **utilizarán esta variable**, por lo que no debe adjuntarse a una sola secuencia de comandos como una variable de secuencia de comandos local.
:::

## Crear el tipo de dato abstracto (ADT)

::::{dialogue}
:::{div}
:class: stagedir

Jasmine y Omar planean crear una lista de contactos en Snap!.
:::

<strong>Jasmine:</strong> Necesitamos una forma de agregar un contacto a nuestra {var}`lista de contactos`.

<strong>Omar:</strong> Cada contacto será una lista que con el nombre de una persona, número de teléfono, dirección, correo electrónico, o lo que sea que escribamos.

<strong>Jasmine:</strong> [En la Unidad 2, creamos un `elemento de prueba` tipo de dato abstracto](../../2-complexity/2-data-structures-art/2-quizzes.md) para almacenar las preguntas y respuestas en una lista de elementos de prueba. Aquí, podemos crear un tipo de dato abstracto `contacto` para almacenar los datos de cada contacto en nuestra lista de contactos.

<strong>Omar:</strong> Sí. En este proyecto, necesitaremos un constructor `contacto` y luego selectores para acceder al `nombre`, `dirección` y `número de teléfono` para cualquier contacto dado.
::::

:::{take-note}
**Preservar la privacidad**

Los proyectos de Snap! no son seguros. No utilices tu información personal ni la de tus compañeros.
:::

:::::{for-you-to-do}
4. :::{sidenote}
   :size: big

   **Atajo:** puedes pegar el siguiente texto en la ventana "Crear un bloque" para construir el bloque más rápido.

   `contacto con nombre: %nombre dirección: %dirección teléfono: %teléfono`

   Los signos de porcentaje (%) hacen que esas palabras se conviertan en variables de entrada.
   :::

   Crea un `contacto` *constructor* que acepte tres datos como entrada: el {var}`nombre` del contacto, el {var}`número de teléfono` y la {var}`dirección`.

   ```{image} ../../../../img/3-lists/contact-constructor-untyped.es.png
   :alt: "contacto con nombre: () dirección: () teléfono: ()"
   :class: indent
   ```

   Debe reportar un contacto completo (una lista de los tres elementos):

   ```{image} ../../../../img/3-lists/contact-constructor-reporting.es.png
   :alt: "contacto con nombre: (Jasmine) dirección: (123 Main St. #4, Nueva York, NY 10001) teléfono: (212-555-1234) reporta {Betsy Anderson; 123 Main St. #4, Nueva York, NY 10001; 212-555-1234}"
   :class: indent
   ```

5. Escribe los bloques *selector* para recuperar el `nombre del contacto`, `dirección del contacto` o `teléfono del contacto`.

   ```{image} ../../../../img/3-lists/contact-constructor-in-name-selector.es.png
   :alt: "reporta nombre de contacto (bloque de contacto con entradas)"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/contact-constructor-in-address-selector.es.png
   :alt: "reporta dirección de contacto (bloque de contacto con entradas)"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/contact-constructor-in-phone-selector.es.png
   :alt: "reporta teléfono de contacto (bloque de contacto con entradas)"
   :class: indent
   ```

   ::::{take-note}
   :::{sidenote}
   Aprendiste sobre tipos de entrada y tipos de salida (dominio y rango) en [Unidad 2 Laboratorio 3, Página 1: ¿Qué es un predicado?](../../2-complexity/3-predicates/1-what-is-predicate.md)
   :::

   Es importante asegurarse de que tus entradas a una función coincidan con el tipo de entrada esperado. Por ejemplo, el tipo de entrada de `dirección de contacto` coincide con el tipo de salida de `contacto`; ambos son del tipo "contacto".

   Si llamas a `dirección de contacto` con una entrada que no coincide, como una *lista* de contactos (por ejemplo, la variable {var}`lista de contactos` o el resultado de ejecutar `mantener` y tener un subconjunto de esa lista), no funcionará. Eso puede sonar obvio, pero de hecho, los programadores principiantes cometen errores como ese todo el tiempo; tienes que aprender a pensar en los tipos de entrada y salida de tus funciones cada vez que escribes o usas una.

   Eso también ocurre con las entradas al constructor `contacto`; no puedes poner algo que no sea un nombre en la entrada de nombre para `contacto`.
   ::::

   :::{endnote}
   Resulta un tanto artificial usar el constructor como entrada para un selector; estas imágenes son solo ejemplos para mostrar lo que los selectores deberían poder hacer cuando se les da un contacto como entrada. En *tu* programa, los selectores tomarán un elemento de la lista de contactos como entrada y generarán la parte correcta de ese contacto, así:

   ```{image} ../../../../img/3-lists/address-from-contact-item-1-of-contact-list-reporting.es.png
   :alt: "dirección del contacto (elemento (1) de (lista de contactos)) que reporta '123 Main St. #4, Nueva York, NY 10001'"
   :class: indent
   ```
   :::

6. Declara tipos de entrada para cada selector para que sea evidente que esperan una lista (un contacto completo) como entrada.

   ```{image} ../../../../img/3-lists/name-selector.es.png
   :alt: "nombre del contacto: ()"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/address-selector.es.png
   :alt: "dirección de contacto: ()"
   :class: indent
   ```

   ```{image} ../../../../img/3-lists/phone-selector.es.png
   :alt: "teléfono de contacto: ()"
   :class: indent
   ```

   :::{endnote}
   Aprendiste a especificar un tipo de entrada en [Unidad 2 Laboratorio 2, Página 2: Planificación de una aplicación de cuestionario](../../2-complexity/2-data-structures-art/2-quizzes.md#input-type).
   :::

7. Prueba tus bloques juntos y depura cualquier problema.

   1. Primero, coloca el constructor (con valores de entrada) dentro de cada selector (como se muestra arriba) para probar que cada uno de ellos reporte la información correcta.

   2. Luego, usa el constructor `contacto` para `agregar` algunos contactos a tu lista de contactos.

      ::::{endnote}
      Puedes usar estos ejemplos o crear los tuyos propios:

      :::{div}
      :class: bjc-table bordered

      | nombre | dirección | teléfono |
      | --- | --- | --- |
      | Jasmine Anderson | 123 Main St. #4, Nueva York, NY 10001 | 212-555-1234 |
      | Morgan Preston | 149 E. 16th Ave., Sunnyvale, CA 94089 | 408-555-6789 |
      | Omar Hernandez | 369 Center St., Boston, MA 02130 | 617-555-1098 |
      :::
      ::::

   3. Observa cómo aparecen tus contactos en la lista.

      :::{endnote}
      Si no recuerdas la vista de tabla y la vista de lista, vuelve a visitar [Unidad 2 Laboratorio 2, Página 2](../../2-complexity/2-data-structures-art/2-quizzes.md).
      :::

   4. Prueba a seleccionar el `nombre`, `dirección` o `teléfono` de un contacto de tu lista.

      ```{image} ../../../../img/3-lists/name-from-contact-random-reporting.es.png
      :alt: "nombre del contacto: (elemento (aleatorio) de (lista de contactos)) reporta Morgan Preston"
      :class: indent
      ```

   5. ```{image} ../../../../img/icons/save-mini.png
      :alt: "Guarda tu trabajo"
      :class: imageRight
      ```

      **Depura** cualquier problema.

8. {ap-standard}`AAP-1.D parte b`

   ![Escribe tus pensamientos](../../../../img/icons/write-out-thoughts.es.png) Escribe cómo el uso de un tipo de datos abstracto ayuda a gestionar la complejidad de tu programa.

9. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-1.D.3.C"

   ¿Por qué se utilizan tipos de datos abstractos (TDA) en programación? Seleccione todas las opciones que correspondan.

   :::{choice} Para hacer que el código se ejecute más rápido.
   Los tipos de datos abstractos mejoran la organización y la abstracción, no la velocidad.
   :::

   :::{choice} Ocultar la complejidad y proporcionar una interfaz personalizada para gestionar datos.
   :correct:

   ¡Correcto! Los tipos de datos abstractos simplifican el manejo de datos y pueden ayudar a ocultar detalles de implementación.
   :::

   :::{choice} Para eliminar la necesidad de declaraciones condicionales.
   Los tipos de datos abstractos no eliminan la necesidad de condicionales.
   :::

   :::{choice} Para eliminar la necesidad de depuración.
   Los tipos de datos abstractos no evitan todos los errores.
   :::
   ::::
:::::
