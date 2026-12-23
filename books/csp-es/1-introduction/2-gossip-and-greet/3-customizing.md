# Personalizar y depurar errores *(debugging)*

:::{learn}
**En esta página**, editarás las listas de palabras usadas por los personajes y luego identificarás posibles problemas.
:::

::::::{for-you-to-do}
1. Abre el proyecto U1L2-Chisme. Edita los siguientes tres bloques reporteros para cambiar las frases que usa el programa. (Sigue las instrucciones en el recuadro a continuación.) Sé creativo y divertido, pero serio.

   ```{image} ../../../../img/1-introduction/who.es.png
   :alt: "bloque quién"
   :class: indent
   ```

   ![bloque hace](../../../../img/1-introduction/does-what.es.png) ![bloque quién2](../../../../img/1-introduction/who2.es.png)

   :::::{div}
   :class: narrower

   <strong>¿Cómo editar un bloque?</strong>

   :::{div}
   :class: list-lower-alpha

   1. **Encuentra el bloque** en el área de trabajo o en la paleta de comandos a la derecha.
   2. **Haz clic con el botón derecho** (o control-clic) en el bloque y selecciona la opción "editar..."
   3. **Realiza los cambios** al código interno del bloque. (Las instrucciones ya se encuentran dentro de los bloques.)
   4. **Presiona "Aceptar"** cuando estés seguro de tus cambios. (O bien haz clic en "Cancelar" si no deseas hacer los cambios.)
   :::

   ::::{endnote}
   :::{dropdown} Haz clic para reproducir una animación con los pasos a seguir para editar un bloque.
   ![Animación con los pasos a seguir para editar un bloque](../../../../img/1-introduction/U1ImageVideoAddendum_img/U1L2P2-EditABlock.es.gif)
   :::
   ::::
   :::::
::::::

::::{endnote}
:::{dropdown} ¿Por qué estos bloques usan <img src="../../../../img/blocks/report.es.png" alt="reportar" class="nopadtb">? ¿Por qué no usar solamente ![decir](../../../../img/blocks/say-empty-full-size.es.png)?
Los bloques `reportar` y `decir` tienen diferentes funciones. `Reportar` traslada un valor a la computadora, y este valor puede llevar una entrada a otro bloque, por ejemplo al bloque `unir` dentro del bloque `chisme`. `Decir` únicamente presenta el valor el pantalla mediante una burbuja de texto.
:::
::::

{anchor}`vocab-1`

:::::{vocab}
:size: full

\: **Listas**, **cadenas** y **concatenación**

- {ap-standard}`AAP-1.C.1 first sentence`

  ::::{sidenote}
  :size: big

  :::{dropdown} ¿Qué significa "ordenado?"
  No quiere decir que los elementos tienen que aparecer en orden alfabético o numérico. Solo significa que ![(lista a b)](../../../../img/1-introduction/list-a-b.es.png) es una lista diferente a ![(lista b a)](../../../../img/1-introduction/list-b-a.es.png).
  :::
  ::::

  Una **lista** (*list*) es un conjunto ordenado de elementos. Ya has visto una en el siguiente ejemplo:

  ```{image} ../../../../img/1-introduction/list-from-who-result.es.png
  :alt: "lista{Señora, Sra. C, mi gato, Hannah, Jake}"
  :class: indent
  ```

- {ap-standard}`AAP-2.D.1, AAP-2.D.2`

  Los elementos en esta lista son *cadenas*. Una **cadena** (*string*) es una secuencia de caracteres (letras, dígitos, signos de puntuación, etc.). Una **sub-cadena** (*substring*) es sub-conjunto de una cadena existente. Por ejemplo: "Hanna," "anna", y "nnah" son cada una de ellas sub-cadenas de la cadena madre "Hannah." (Ten en cuenta que la cadena vacía, y la cadena original, son también sub-cadenas de la cadena madre.)

- **Concatenar** (*concatenate*) cadenas significa hacer más grande una cadena mediante la conexión de dos o más cadenas. En Snap!, el bloque <img src="../../../../img/blocks/join()().es.png" alt="unir () ()" class="nopadtb"> es utilizado para concatenar cadenas.
:::::

::::{for-you-to-do}
{anchor}`vocab-2`

:::{vocab}
:size: big

\: **Depuración**

El proceso de probar, buscar problemas y arreglarlos se llama **depuración** (*debugging*). Utilizaremos también el término en inglés, *debugging*, que viene de la palabra "bug" o "error" y representa la acción de buscar errores en nuestro programa.
:::

2. Debes asegurarte que tu programa funciona. Prueba cada bloque de forma individual y también el programa completo en su conjunto. En el caso que algo no funcione, no debes seguir adelante hasta resolverlo.

   ![Guarda tu trabajo](../../../../img/icons/save-now.es.png)
::::

:::::{at-work}
:size: full

::::{div}
:class: imageRight

```{image} ../../../../img/atwork/Edith_Windsor.jpeg
:alt: "foto de Edith Windsor"
:class: noshadow
:height: 175px
```

:::{endnote}
<span class="small">Autor de la imagen: Rex Block</span>
:::
::::

Edith Windsor (1929-2017) fue una activista estadounidense de derechos LGBT (lesbianas, gays, bisexuales y transgénero) y una gerente de tecnología en IBM, donde fue contratada después de obtener una maestría en matemáticas en 1957 de la Universidad de Nueva York. En IBM, Windsor se centró en sistemas operativos y en el avance de la tecnología de lenguaje natural (lenguaje humano). Windsor era conocida en IBM por sus habilidades de depuración de primera categoría y fue ascendida a puestos técnicos y de gestión superiores. Fue la demandante principal en el caso *Estados Unidos contra Windsor* (en inglés, *United States v. Windsor*) de 2013, que anuló la Sección 3 de la Ley de Defensa del Matrimonio y se consideró una victoria legal histórica para el movimiento de matrimonio entre personas del mismo sexo en Estados Unidos.

[Aprender más](https://www-americasquarterly-org.translate.goog/article/duolingos-luis-von-ahn-i-just-want-to-have-an-impact/?_x_tr_sl=en&_x_tr_tl=es&_x_tr_hl=en&_x_tr_pto=wapp)
:::::

:::::{for-you-to-do}
3. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.D"

   ¿Cuál o cuáles de las siguientes cadenas representa un posible resultado de ejecutar el código `chisme`?

   ```{image} ../../../../img/1-introduction/gossip-definition.es.png
   :alt: "chisme: (reportar (unir (quién) ( ) (hace) ( ) (quién)))"
   :class: indent
   ```

   :::{endnote}
   Toma como referencia las siguientes definiciones:

   ```{image} ../../../../img/1-introduction/who-block-definition.es.png
   :alt: "quién definición del bloque reportar: reportar (elemento (aleatorio) de lista (Señora) (Sra. C) (mi gato) (Hannah) (Jake)))"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/does-what-block-definition.es.png
   :alt: "hace definición del bloque reportar: reportar (elemento (aleatorio) de lista (lista (escuchó) (ama) (escapó) (ayudó) (está en una banda con)))"
   :class: indent
   ```
   :::

   :::{choice} Señora y Sra. C ayudaron.
   Es correcto que existen dos personas (dos "quién") y únicamente una acción (un "qué hace"), pero no se encuentran en el orden correcto. Ten en cuenta también que la palabra "y" no aparece en ningún lugar en el programa.
   :::

   :::{choice} Señora se alejó de mi gato.
   :correct:

   ¡Respuesta correcta! La respuesta sigue el patrón: "quién" "qué hace" "quién".
   :::

   :::{choice} Hannah escuchó a Hannah.
   :correct:

   ¡Respuesta correcta! La respuesta sigue el patrón: "quién "qué hace" "quién".
   :::

   :::{choice} Jake ayudó.
   La cadena no contiene la segunda sub-cadena generada por "quién".
   :::
   ::::

4. Cambia el disfraz o avatar de los personajes (objetos) a tu gusto.

   ::::{div}
   :class: narrower

   **Agregar un disfraz**

   :::{div}
   :class: list-lower-alpha

   1. En el área de objetos, selecciona el objeto al que deseas cambiar su difraz.
   2. Selecciona la opción "Disfraces..." que se encuentra en el menú Archivo (<img src="../../../../img/1-introduction/file_button.png" alt="Botón del menú Archivo" height="1.5em">).
   3. Selecciona uno de los disfraces.
   4. Haz clic en "Importar."
   5. Haz clic en "Cancelar" para cerrar la ventana.
   :::
   ::::

   :::{endnote}
   Es posible utilizar una fotografía o imagen digital al arrastrar la imagen a la ventana del editor Snap!.
   :::

5. Arregla cualquier inconveniente con el disfraz de los objetos.

   :::{div}
   :class: narrower

   **Ajustar los disfraces**

   - Para cambiar el tamaño del objeto se utiliza el bloque <img src="../../../../img/blocks/set-size-empty.es.png" alt="fijar tamaño a ( ) %" class="nopadtb">.

   - Para cambiar la ubicación del objeto se utiliza el bloque <img src="../../../../img/blocks/go-to-x-y-full-size.es.png" alt="ir a x: () y: ()" class="nopadtb">.

   - Para cambiar la dirección a la que apunta el objeto se utiliza el bloque:

     ```{image} ../../../../img/1-introduction/point-in-direction-menu-showing.es.png
     :alt: "apuntar en dirección (270) con el menú abierto con las opciones de derecha, izquierda, arriba, abajo y aleatorio"
     :class: indent
     ```
   :::
:::::

:::::{if-time}
6. Cambia el fondo del escenario.

   ::::{div}
   :class: narrowblue

   **Agregar un fondo al escenario**

   :::{endnote}
   Cambiar el fondo del escenario es similar a las acciones necesarias para cambiar el disfraz de un objeto.
   :::

   :::{div}
   :class: list-lower-alpha

   1. En el área de objetos, selecciona el elemento **escenario**.
   2. Procede a seleccionar la opción "Fondos de escenario..." en el menú Archivo (<img src="../../../../img/1-introduction/file_button.png" alt="botón de Archivo" height="1.5em">)
   3. Selecciona una imagen de fondo disponible.
   4. Haz clic en "Importar."
   5. Haz clic en "Cancelar" para cerrar la ventana.
   :::
   ::::
:::::
