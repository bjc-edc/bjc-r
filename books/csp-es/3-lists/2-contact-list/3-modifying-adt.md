# Agregar cumpleaños

:::{todo}
**Purpose (do/learn; why this/here):** Extend the ADT by adding a `date` ADT, adapting the `contact` ADT to accept it, and adding more helper blocks.

Can we cut all the commented out text on this page? --MF, 22/7/19

MARY: change the DATE ADT to use the correct ADT format. --MF, 5/23/20

BRIAN: as a low priority (that is, after ALL the solutions for all units and all optional projects are done), you want to add a "parse a date" TIF. --MF, 5/23/20
:::

:::{learn}
**En esta página,** desarrollarás un tipo de dato abstracto (TDA) para almacenar y acceder a *fechas*, y adaptarás tu tipo de dato abstracto de contacto para usarlo para almacenar el cumpleaños de cada contacto.

```{image} ../../../../img/3-lists/contact-constructor-with-birthdate.es.png
:alt: "contacto con nombre: ... cumpleaños: (fecha (julio) (9) (2005))"
:class: indent
```
:::

:::{take-note}
A medida que agregamos más complejidad a los contactos (cumpleaños, dirección del trabajo, etc.), la ubicación de cada dato (como el número de teléfono) dentro de un contacto puede cambiar. Aquí es donde ayuda un tipo de dato abstracto. Si tuvieras que mover el número de teléfono a medida que refinas tu tipo de dato abstracto de contacto, *podrías* arreglar cada bloque que usa el número de teléfono, o si tienes un tipo de dato abstracto, podrías simplemente arreglar el único *selector* que elige el número de teléfono de la lista. Con ese único cambio, todos los demás bloques que usen ese selector obtendrán los datos que necesitan automáticamente.
:::

{ap-standard}`AAP-1.D.5`

Observa que el nombre, la dirección y el texto son cadenas, pero la fecha de nacimiento es una lista. Puedes combinar elementos de diferentes tipos de una lista.

::::{for-you-to-do}
1. Crea un tipo de dato abstracto para administrar tres datos para cada fecha: {var}`mes`, {var}`día` y {var}`año`.

   1. Crea un *constructor* `fecha` que acepte estos datos como entrada y luego reporte una fecha como una lista de tres elementos.

      ```{image} ../../../../img/3-lists/date-constructor-reporting.es.png
      :alt: "fecha (julio) (9) (2005) reporta {Julio, 9, 2005}"
      :class: indent
      ```

   2. Escribe tres bloques *selector* para recuperar los datos específicos (mes, día o año) de la fecha ingresada.

      ```{image} ../../../../img/3-lists/date-constructor-in-month-selector-reporting.es.png
      :alt: "mes de la fecha: () reporta Julio"
      :class: indent
      ```

      ```{image} ../../../../img/3-lists/date-constructor-in-day-selector-reporting.es.png
      :alt: "día de la fecha: () reporta 9"
      :class: indent
      ```

      ```{image} ../../../../img/3-lists/date-constructor-in-year-selector-reporting.es.png
      :alt: "año de la fecha: () reporta 2005"
      :class: indent
      ```

   3. **Depura** cualquier problema con el constructor o los selectores.

2. Integra tu tipo de dato abstracto de `fecha` en el tipo de dato abstracto de `contacto`.

   - Edita la definición del bloque del constructor `contacto` para aceptar una fecha de nacimiento como una lista usando el constructor `fecha`.

     ```{image} ../../../../img/3-lists/contact-constructor-with-date-reporting.es.png
     :alt: "contacto con nombre: (Betsy) dirección: (123 Main St., Nueva York NY 10001) teléfono: (212-555-1234) fecha de nacimiento: (fecha (julio) (9) (2005)) reporta {Betsy, 123 Main St ., Nueva York NY 10001, 212-555-1234, {9 de julio de 2005}}"
     :class: indent
     ```

   - Crea un *selector* `fecha de nacimiento del contacto` para recuperar la fecha de nacimiento del contacto ingresado.

     ```{image} ../../../../img/3-lists/birthdate-from-contact-reporting.es.png
     :alt: "fecha de nacimiento del contacto: (contacto con nombre: (Betsy) dirección: (123 Main St., Nueva York NY 10001) teléfono: (212-555-1234) fecha de nacimiento: (fecha (julio) (9) (2005))) reporta {9 de julio de 2005}"
     :class: indent
     ```

   - Adapta tu botón "Agregar contacto" para ingresar este nuevo tipo de contacto en tu lista.

     :::{div}
     :class: narrower

     **Añadir contactos con cumpleaños**

     Puedes usar varios bloques de preguntas y respuestas junto con variables de programa.

     Otra forma es usar *abstracción* y crear otro ayudante,![preguntar fecha de nacimiento](../../../../img/3-lists/ask-birthdate.es.png) que reporta una lista de las respuestas del usuario a estas indicaciones:

     - ¿Cuál es el mes de nacimiento del contacto?
     - ¿Cuál es el día de nacimiento del contacto?
     - ¿Cuál es el año de nacimiento del contacto?

     ```{image} ../../../../img/3-lists/contact-constructor-with-date-with-helpers.es.png
     :alt: "contacto con nombre: (pedir nombre) dirección: (pedir dirección) teléfono: (pedir teléfono) fecha de nacimiento: (pedir fecha de nacimiento)"
     :class: indent
     ```
     :::

3. ```{image} ../../../../img/icons/save-mini.png
   :alt: "Guarda tu trabajo"
   :class: imageRight
   ```

   **Depura.** Borra tu `lista de contactos` y agrega algunos contactos nuevos con cumpleaños. Soluciona cualquier problema.
::::
