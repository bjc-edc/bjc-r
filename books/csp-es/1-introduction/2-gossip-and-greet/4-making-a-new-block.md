# Crear un bloque personalizado

:::{learn}
**En esta página**, crearás un nuevo bloque![respuesta de chismes](../../../../img/1-introduction/gossip-response.es.png) para hacer que el programa presente una conversación más natural.

```{image} ../../../../img/1-introduction/gossip2-reporting.es.png
:alt: "chisme2 'Gabriel ayudó a la señora."
:class: indent
```
:::

:::::{for-you-to-do}
1. Si aún no has abierto tu proyecto U1L2-Chisme, ahora es el momento.
2. Crea un nuevo bloque llamado: ![respuesta de chismes](../../../../img/1-introduction/gossip-response.es.png)

::::{div}
:class: narrower

**Crear un nuevo bloque**

```{image} ../../../../img/1-introduction/make-a-block-labeled.es.png
:alt: "imagen de la pantalla 'Crea un bloque' con la paleta de los 10 menús (Movimiento, Apariencia, Sonido, Lápiz, Listas, Control, Sensores, Operadores, Variables, Otros) con los siguientes textos: 'Elige un color (una paleta)' y 'Escribe un título para tu bloque'; tres opciones en forma de bloque (en forma de rompecabezas/'Comando', óvalo/'Reportero', y hexagonal/'Predicado'), texto: 'Selecciona la forma'; dos botones de selección (para todos los objetos, que está seleccionado, y solo para este objeto, que no está seleccionado) sin etiqueta; y dos botones (Aceptar y Cancelar) con el texto 'Haz clic en Cancelar'"
:class: indent noshadow
```

:::{div}
:class: list-lower-alpha

1. Para crear un nuevo bloque tienes tres opciones: La primera es hacer clic en el botón <img src="../../../../img/1-introduction/make-a-block.es.png" alt="botón crear bloque" height="50"> que se encuentra al final de la paleta de funciones en el lado izquierdo de la pantalla. La segunda opción es hacer clic en el botón **+** en la esquina superior derecha de la paleta de funciones (como se muestra en la figura más abajo). La tercera opción es hacer clic con el botón derecho (o control-clic en Mac) en un espacio vacío en el área de trabajo y luego seleccionando la opción "crear bloque..." (ver toma de pantalla abajo).

   ```{image} ../../../../img/1-introduction/plus-sign.es.png
   :alt: "signo de suma encima de la paleta"
   :class: indent
   :height: 100px
   ```

   ```{image} ../../../../img/1-introduction/make-a-block.es.jpg
   :alt: "opción de crear un bloque"
   :class: indent
   :height: 100px
   ```

2. **Debes seleccionar un color** de acuerdo con la categoría de la funcionalidad.

3. **Debes escribir el título** del bloque: `respuesta de chisme`.

4. **Debes elegir la forma del bloque y hacer clic en "Aceptar".** Para este bloque, elige la forma de óvalo titulada *Reportero* ya que lo que se busca es *reportar* un valor (la respuesta seleccionada) hacia otro bloque.
:::

:::{endnote}
Luego de seleccionar el bloque reportero, el editor de bloques se abre con un bloque <img src="../../../../img/blocks/report.es.png" alt="reportar" class="nopadtb"> ya incorporado a un bloque tipo sombrero. Cualquier entrada que se coloque al nuevo bloque `reportar` será el valor a transmitir.
:::

**Codificar el nuevo bloque**

:::{div}
:class: list-lower-alpha

5. **En el área de trabajo se deben arrastrar los bloques necesarios.** Para el ejemplo, debes utilizar los bloques ![bloque lista](../../../../img/blocks/list-full-size.es.png) y ![elemento(1) de ()](../../../../img/1-introduction/item.es.png). Debes utilizar el valor reportado por `lista` como entrada para el bloque `elemento`.

6. **Une los bloques.** La *estructura* del código será igual al código dentro de los bloques `quien`, `hace` y `quien2`.

7. **Ingresa los valores correspondientes**.

   - Para este proyecto, haz clic en la flecha que apunta hacia abajo en el bloque `elemento` para cambiar "1" a "aleatorio".
   - Luego debes llenar el bloque `lista` con diferentes frases como: "¿Adivina qué?," "Yo escuché," o "¡A quién le importa!"

8. **Haz clic en "Aceptar"** cuando estes satisfecho con los valores ingresados.
:::
::::
:::::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Procedimientos**, **reporteros** y **comandos**

{ap-standard}`AAP-3.A.1, AAP-3.A.2`

Un **procedimiento** (*procedure*) es una secuencia de instrucciones que puede aceptar valores o acciones de entrada y puede reportar un valor como resultado. Los procedimientos pueden recibir un nombre para distinguirlos. Algunos lenguajes de programación los pueden llamar también *métodos* o *funciones*. A continuación se presentan dos tipos de procedimientos que ya has visto en Snap!:

- Los **reporteros** (*reporters*) tienen una forma ovalada. Este tipo de procedimientos *reportan un valor*.

  ```{image} ../../../../img/blocks/pick-random-empty-full-size.es.png
  :alt: "número al azar entre () y ()"
  :class: indent
  ```

  ```{image} ../../../../img/blocks/list-full-size.es.png
  :alt: "lista ()"
  :class: indent
  ```

  ```{image} ../../../../img/1-introduction/plus.png
  :alt: "() + ()"
  :class: indent
  ```

- Los **comandos** (*commands*) tienen forma de pieza de rompecabezas. Estos elementos *ordenan a la computadora realizar alguna acción* sin necesidad de reportar un valor.

  ```{image} ../../../../img/blocks/broadcast.es.png
  :alt: "enviar mensaje ()"
  :class: indent
  ```

  ```{image} ../../../../img/blocks/point-in-direction-blank.es.png
  :alt: "apuntar en dirección ()"
  :class: indent
  ```

  ```{image} ../../../../img/blocks/say-empty-full-size.es.png
  :alt: "decir ()"
  :class: indent
  ```
:::

{anchor}`exam-1`

::::{ap-exam}
:size: full

{ap-standard}`AAP-3.A.7, AAP-3.C.2`

- El procedimiento ![doble número { reportar (2 * x (número)) }](../../../../img/1-introduction/double-block-definition.es.png) estará escrito de la siguiente forma

  :::{div}
  :class: pre-container

  `PROCEDURE doble(x) { RETURN(2 * x) }`
  :::

  o ![PROCEDURE doble(x) { RETURN(2 * x) }](../../../../img/1-introduction/double-blocktran.es.png).

  Varios lenguajes de programación (y la notación del AP CS Principles Exam) usan la palabra `return` (devolver) en lugar de `report` (reportar) para representar el comando para retornar un valor al final de la llamada de una función.

- Se utiliza el término "valor de un procedimiento" para representar el valor de retorno cuando el mismo es llamado. Por ejemplo, "el valor de `doble(5)`" es 10.

  {ap-standard}`AAP-3.A.9`
::::

## Depuración (*debugging*)

:::::{for-you-to-do}
```{image} ../../../../img/icons/pair-programming-swap.es.png
:alt: "Intercambio de pareja de programación"
:class: imageRight
```

3. Prueba el nuevo bloque personalizado `respuesta de chisme` haciendo clic sobre él varias veces. Debe comportarse de la misma forma que lo hacen los bloques `quién`, `hace`, y `quién2`.

4. Depura cualquier problema antes de seguir adelante.

   :::{sidenote}
   Recuerda cómo editar un bloque en [Unidad 1 Laboratorio 2 Página 2: Personalizar y depuración errores (*debugging*)](3-customizing.md).
   :::

5. Usa el nuevo bloque: Edita el código de `chisme 2` e inserta el bloque `respuesta de chisme` en lugar del texto "Ahh, pero...."

   ```{image} ../../../../img/1-introduction/gossip2-definition.es.png
   :alt: "chisme 2 { reportar (unir (respuesta de chisme) ( ) (quién2) ( ) (hace) ( ) (quién) ) }"
   :class: indent
   ```

   ::::{endnote}
   :::{dropdown} ¿Por qué veo signos de suma alrededor de `chisme 2` en Snap! que no aparecen en esta imagen?
   Normalmente, cuando usas el editor de bloques, ves signos de suma porque tienes que hacer clic sobre ellos para añadir entradas a tus bloques. Sin embargo, para mostrar el código final aquí, resulta más limpio hacerlo sin los signos de sumar.
   :::
   ::::

6. Realiza pruebas y depura el código de `chisme 2`.

7. Luego prueba el programa completo haciendo clic en la secuencia D varias veces, y luego arregla cualquier incidencia detectada. ![Guarda tu trabajo](../../../../img/icons/save-now.es.png)
:::::
