# Planificación de una aplicación de cuestionario

:::{learn}
**En esta página**, comenzarás a desarrollar una aplicación de cuestionario (quiz) mediante la creación de un *tipo de datos abstracto* para emparejar las preguntas con sus respuestas.
:::

:::{for-you-to-do}
1. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)Decide qué tipo de cuestionario te gustaría crear y escribe de tres a cinco preguntas y sus respuestas correctas.
2. ![Conversen en turnos](../../../../img/icons/take-turns-speaking-mini.gif)Lee la siguiente sección. (¡No los crees en Snap!. Crearás tu propio cuestionario más adelante en la página).
:::

{anchor}`vocab-1`

:::{vocab}
\: **Sublista**

Una **sublista** (*sublist*) es una lista que se utiliza como elemento de otra lista.

(La palabra sublista también se usa para referirse a algún subconjunto de una lista).
:::

Utilizarás una lista para almacenar los elementos de tu prueba en una variable global y una *sublista* para cada par de preguntas/respuestas. Luego puedes elegir trabajar solo con un par.

```{image} ../../../../img/2-complexity/quiz-questions-list-of-lists.es.png
:alt: "asignar (prueba de informática) el valor (lista (lista (¿Cuál es el término informático para bucle o repetición?) (iteración)) (lista (¿Cuál es el nombre de la abstracción en un programa que puede contener un valor?) (variable)) (lista (¿Qué tipo de variable está disponible solo en la parte del programa donde se define?) (variable local)))"
:class: indent
```

```{image} ../../../../img/2-complexity/item-of-item-of-script.es.png
:alt: "preguntar (elemento(1) de (elemento (3) de (prueba de informática))) y esperar si (elemento (2) de (elemento (3) de (prueba de informática)) = respuesta) { decir (¡Correcto!) por (2) segs }"
:class: indent
```

{ap-standard}`AAP.1.D.2, AAP.1.D.3, AAP.1.D.4`

Pero un código como ![elemento (1) de (elemento (3) de (prueba de informática))](../../../../img/2-complexity/item-1-of-item-3-of.es.png) es difícil de leer y entender. Una mejor manera es *usar abstracción* para organizar los elementos del cuestionario. La abstracción simplemente oculta los bloques `lista` y `elemento de`, por lo que no es complicado de construir, pero puede hacer que su código sea mucho más fácil de escribir, leer y depurar.

```{image} ../../../../img/2-complexity/quiz-questions-list-of-adts.es.png
:alt: "asignar a (prueba de informática) el valor (lista (pregunta: (¿Cuál es el término informático para bucle o repetición?) respuesta: (iteración)) (pregunta: (¿Cuál es el nombre de la abstracción en un programa que puede contener un valor?) respuesta: (variable)) (pregunta: (¿Qué tipo de variable está disponible solo en la parte del programa donde se define?) respuesta: (variable local)))"
:class: indent
```

```{image} ../../../../img/2-complexity/abstracted-quiz-script.es.png
:alt: "preguntar (pregunta de prueba (elemento (3) de (prueba de informática))) y esperar si (respuesta = respuesta de pregunta (elemento (3) de (prueba de informática))) { decir (¡Correcto!) por (2) segs }"
:class: indent
```

{anchor}`vocab-2`

::::{vocab}
:size: full

\: **Tipos de datos**

- Un **tipo de datos** (*data type*) es la variedad de dato a la que algo pertenece (número, cadena de texto, lista, etc.). Por ejemplo, *número* es el tipo de datos para la primera entrada a ![elemento (1) de ()](../../../../img/blocks/item.es.png) y *lista* es el tipo de dato para su segunda entrada.

- {ap-standard}`AAP-1.A.3 segunda oración`

  Cada lenguaje de programación proporciona algunos **tipos de datos primitivos** (*primitive data types*) (tipos de datos integrados). Por ejemplo, Snap! proporciona números, texto (palabras y oraciones), booleanos (verdadero o falso), listas y algunos que aún no has utilizado como datos (como objetos y disfraces). Este menú muestra todos los tipos primitivos de Snap!.

  :::{dropdown} Este menú muestra todos los tipos primitivos de Snap!.
  ```{image} ../../../../img/2-complexity/isa-menu.png
  :alt: "tipos primitivos: número, texto, booleano, lista, objeto, comando, reportero, predicado"
  :class: indent
  ```
  :::
::::

{anchor}`vocab-3`

::::{vocab}
:size: full

\: **Tipos de datos abstractos (ADT)** y **abstracción de datos**

- {ap-standard}`AAP.1.D.1`

  :::{sidenote}
  :size: big

  La palabra "abstracto" se usa, con frecuencia y de manera casual, para referirse a algo *más difícil* de entender o más complejo, pero en informática, su significado es casi el opuesto. Los ADT son cosas que tú, como programador, creas para que tu programa sea *más fácil* para que tanto tú como otros puedan leer, depurar y mejorar.
  :::

  Un **tipo de datos abstractos (ADT)** (*abstract data type*) es un tipo de datos personalizado que es significativo para tu programa. No está integrado en el lenguaje; lo desarrollas mientras codificas. Esta es una abstracción porque oculta los detalles dentro del constructor y los selectores para que el programador que usa un `elemento de prueba` tenga que pensar solo en preguntas y respuestas, no en índices de lista.

- El bloque de ![elemento de prueba, pregunta: () respuesta: ()](../../../../img/2-complexity/quiz-item-constructor.es.png) es el **constructor**; *construye* un ejemplo de la estructura de datos. Al nombrar las piezas de la estructura, el constructor se asegura de que cada vez que lo use, construya la estructura en el orden correcto.

- Los bloques ![pregunta de prueba: ()](../../../../img/2-complexity/question-selector.es.png) y ![pregunta de prueba: ()](../../../../img/2-complexity/answer-selector.es.png) son los **selectores**; cada uno *selecciona* una parte de la estructura de datos.

El constructor y el selector juntos implementan el `elemento de prueba` *tipo de datos abstracto*.

- {ap-standard}`DAT-1.A.5`

  **Abstracción de datos** (*data abstraction*) es la creación y el uso de tipos de datos abstractos en un programa.
::::

::::{at-work}
:size: full

:::{div}
:class: imageRight

```{image} ../../../../img/atwork/Reshma Saujani.jpeg
:alt: "foto de Reshma Saujani"
:class: noshadow
:height: 200px
```
:::

Reshma Saujani (nacida en el 1975) fundó la organizacion sin fines de lucro Girls Who Code en respuesta al declive histórico del número de mujeres empleadas en los campos relacionados con las Ciencias de la Computación. Según su sitio web, en 1995 el 37% de los científicos de la computación eran mujeres. En el 2023, solo es el 24%. Reshma y Girls Who Code tienen como objetivo solucionar este desequilibrio mediante la creación de clubes que enseñan ciencias de la computación a niñas. Además de ser activista, Reshma fue la primera mujer indoamericana en postularse para el Congreso y ha servido como Subdefensora Pública de la Ciudad de Nueva York, donde creó asociaciones innovadoras para apoyar a los DREAMers y promover la reforma del financiamiento de campañas, entre otras iniciativas.

[Video: Enseña a las niñas a ser valientes, no perfectas](https://www.ted.com/talks/reshma_saujani_teach_girls_bravery_not_perfection?language=en)
::::

::::::{for-you-to-do}
3. :::{div}
   :class: newProject

   <span class="text">"U2L2-Cuestionario"</span>![Empieza un nuevo proyecto y llámalo U2L2-Cuestionario](../../../../img/icons/new-project-called.es.png){anchor}`input-type`
   :::

4. {ap-standard}`AAP-1.D`

   Cree el tipo de datos abstracto `elemento de prueba` personalizado (tanto el constructor como los dos selectores).

   ::::{div}
   :class: narrower

   **Especificación de un tipo de entrada**

   Sus selectores esperan un elemento de prueba, es decir, una lista, como entrada. Puede hacer que sus bloques *muestren* qué tipo de datos esperan. No es necesario en Snap! pero, como asignar un color a un bloque, puede ser un recordatorio útil de lo que hace el bloque y qué tipo de entrada espera. Ya conoces las ranuras de entrada de varias formas, que indican diferentes tipos de datos esperados.

   En el Editor de bloques, mientras creas un selector, haz clic en el signo más para ingresar un nombre de entrada. Después...

   :::{div}
   :class: list-lower-alpha

   1. Haz clic en la flecha a la derecha del nombre de entrada:

      ```{image} ../../../../img/2-complexity/create-input-name-right_arrow.es.png
      :alt: "crear nombre de entrada con la flecha a la derecha"
      :class: indent
      :height: 125px
      ```

   2. Elige el tipo de datos que deseas para esa entrada. (Para este proyecto, utilizarás los tipos de entrada "texto" y "lista").

   3. Haz clic en "Aceptar."
   :::
   ::::

5. Crea una variable global para almacenar los elementos de tu prueba e inicialízalo como una lista de elementos, utilizando su constructor cuando corresponda.

   :::::{div}
   :class: narrower

   Snap! tiene dos vistas diferentes para listas dentro de listas. Puedes cambiar la vista que ves haciendo clic con el botón derecho (o control-clic) en el observador {var}`cuestionario` (o el nombre que le hayas dado a la variable) en el escenario.

   :::{endnote}
   Si no ves al observador en el escenario, asegúrese de que la casilla de verificación junto a la variable {var}`cuestionario` en la paleta Variables esté marcada. <img src="../../../../img/2-complexity/quiz-watcher.es.png" alt="casilla del visualizador del cuestionario seleccionada" height="55">
   :::

   - **Vista de tabla** para el visualizador del {var}`cuestionario de ciencias de la computación` (tu cuestionario será diferente):

     ```{image} ../../../../img/2-complexity/csquiz-big.es.png
     :alt: "visualizador del cuestionario de ciencias de la computación con la primera columna expandida"
     :class: indent
     :height: 200px
     ```

     ::::{endnote}
     :::{dropdown} Mi visualizador es demasiado estrecho.
     Al principio el observador se verá así:

     ```{image} ../../../../img/2-complexity/csquiz-small.es.png
     :alt: "visualizador del cuestionario de ciencias de la computación en el tamaño inicial"
     :class: indent
     :height: 200px
     ```

     Arrastre el controlador de cambio de tamaño en la parte inferior derecha para obtener esto:

     ```{image} ../../../../img/2-complexity/csquiz-med.es.png
     :alt: "visualizador del cuestionario de ciencias de la computación con tamaño cambiado"
     :class: indent
     :height: 200px
     ```

     Luego pasa el ratón sobre la letra A cerca de la parte superior. Se convertirá en un dígito 1. Cógelo y arrástralo hacia la derecha:

     ```{image} ../../../../img/2-complexity/csquiz-big.es.png
     :alt: "visualizador del cuestionario de ciencias de la computación con la primera columna expandida"
     :class: indent
     :height: 200px
     ```
     :::
     ::::

   - **Vista de la lista** para el observador de la {var}`prueba de informática`:

     ```{image} ../../../../img/2-complexity/csquiz-list.es.png
     :alt: "visualizador del cuestionario de ciencias de la computación, vista de tabla"
     :class: indent
     :height: 400px
     ```
   :::::

   {anchor}`vocab-4`

   :::{vocab}
   :size: full

   \: **Tabla**

   Una **tabla** (*table*) es una estructura de datos bidimensional con filas y columnas. Si conoces un programa de *hojas de cálculo*, lo que este muestra es una tabla.

   En Snap!, una tabla se implementa como una lista de listas, en la que cada sublista es una fila de la tabla.
   :::

6. ```{image} ../../../../img/icons/save-now.es.png
   :alt: "Guarda tu trabajo"
   :class: imageRight
   ```

   Prueba ambos selectores para diferentes elementos de tu lista de elementos de prueba y corrige cualquier problema.

7. {anchor}`self-check-1`

   ::::{self-check}
   Imagina que creas una variable {var}`mayúsculas` y usas `conjunto` para dar un nombre a esta lista de listas:

   ```{image} ../../../../img/3-lists/check1capitals.es.png
   :alt: "asignar a (capitales) el valor {{Augusta, Maine}, {Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}"
   :class: indent
   ```

   ¿Cuáles de las siguientes afirmaciones son **verdaderas**?

   Elige **todos** los que correspondan.

   :::{choice} ![elemento (1) de (capitales)](../../../../img/3-lists/check1capitalsc1.es.png) reporta una **lista** con dos elementos: "Augusta" y "Maine".
   :correct:

   Correcto.
   :::

   :::{choice} ![elemento (1) de (elemento (1) de (capitales))](../../../../img/3-lists/check1capitalsc2.es.png) reporta la palabra "Augusta".
   :correct:

   Correcto.
   :::

   :::{choice} ![elemento (último) de (elemento (2) de (capitales))](../../../../img/3-lists/check1capitalsc3.es.png) reporta la palabra "Iowa".
   No. ¿Cuál es el ítem 2 de "capitales"?
   :::

   :::{choice} ![(longitud) de (capitales)](../../../../img/3-lists/check1capitalsc4.es.png) reporta el número 8.
   No. Cada una de las listas pequeñas es un solo elemento de la lista "capitales".
   :::

   :::{choice} ![todos menos el primero de (elemento (último) de (capitales))](../../../../img/3-lists/check1capitalsc5.es.png) reporta la **lista** con un elemento:"Iowa".
   :correct:

   Correcto.
   :::

   :::{choice} ![elemento (3) de (capitales)](../../../../img/3-lists/check1capitalsc6.es.png) reporta la cadena "Boise".
   Los elementos de {var}`capitales` son listas.
   :::

   :::{choice} ![elemento (último) de (todos menos el primero de (capitales))](../../../../img/3-lists/check1capitalsc7.es.png) reporta la cadena "Iowa".
   Los elementos de `todos menos el primero de (capitales)` son listas.
   :::

   :::{choice} ![(longitud) de (elemento (1) de (capitales))](../../../../img/3-lists/check1capitalsc8.es.png) reporta el número 2.
   :correct:

   Correcto.
   :::
   ::::
::::::
