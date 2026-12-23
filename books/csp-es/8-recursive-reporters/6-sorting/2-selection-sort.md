# Ordenar por selección

Otra clasificación de uso común se denomina **ordenamiento por selección**. Así es cómo funciona:

- :::{sidenote}
  El primer elemento de la lista podría ser el primer nombre en orden alfabético o el número más pequeño.
  :::

  **Paso 1.** En una lista desordenada, encuentra la forma de seleccionar el elemento que debería aparecer primero.

- **Paso 2.** Extrae el elemento seleccionado y colócalo en la primera posición.

- **Paso 3.** Para ordenar el resto de elementos, utiliza un ordenamiento por selección. Cuando no haya más elementos, habrás terminado.

:::{for-you-to-do}
1. Explore la ordenación por selección antes de escribir cualquier código. Con tu clase, ponte de pie y forma una fila. Luego, siga el proceso de ordenación por selección para ordenar a todos, de menor a mayor, por el número de su domicilio.
2. ¿Cómo es la ordenación por selección un ejemplo de recursividad? ¿Cuál es el caso base?
:::

Para escribir un bloque de `ordenar por selección` en Snap!, necesitarás código para un caso base y código que siga los pasos de la ordenación por selección.

::::{for-you-to-do}
3. Escribe el bloque `primer elemento de`. Para nombres, este bloque devuelve el primer nombre en orden alfabético de una lista:

   ```{image} ../../../../img/8-recursive-reporters/unsortednames.es.png
   :alt: "{Emma, Olivia, Sophia, Isabella, Ava, Mia, Emily, Abigail}"
   :class: indent
   ```

   ```{image} ../../../../img/8-recursive-reporters/earliestin.es.png
   :alt: "primer elemento de (lista{Emma, Olivia, Sophia, Isabella, Ava, Mia, Emily, Abigail}) reporta Abigail"
   :class: indent
   ```

4. Escribe el código que encuentre el *índice* del primer elemento. Este valor es 8 para la lista de nombres de arriba. (Puede que no necesites este paso, depende de tu algoritmo. Intenta pasar al siguiente paso sin hacer esto.)

5. :::{sidenote}
   Puede que encuentres útil algo de tu trabajo en [Unidad 5 Laboratorio 1 Página 2: Analizar y mejorar las búsquedas](course:csp/algorithms/searching-lists/old/improving-search).
   :::

   Escribe el código que cree una lista nueva con el primer elemento borrado. ¡Hay más de una forma de hacerlo!

6. Construye el bloque `ordenar por selección`.

   ```{image} ../../../../img/8-recursive-reporters/selectionresult.es.png
   :alt: "ordenar por selección(lista{Emma, Olivia, Sophia, Isabella, Ava, Mia, Emily, Abigail}) reporta {Abigail, Ava, Emily, Emma, Isabella, Mia, Olivia, Sophia}"
   :class: indent
   ```

7. ¿Cuántas veces se llama a sí mismo `ordenar por selección`?

:::{div}
:class: saveAs

<span class="text">"U8L2-OrdenarPorSelección"</span>![Guarda tu trabajo como U8L2-OrdenarPorSelección](../../../../img/icons/save-this-as.es.png)
:::
::::

:::{take-note}
Al igual que los comandos recursivos, puede que parezca que los reporteros recursivos hacen magia, debido a que parte del código dice al reportero recursivo que se llame a sí mismo. Los reportteros recursivos funcionan cada vez, la nueva llamada proporciona una entrada *más pequeña* al mismo reportero, hasta que, eventualmente, llega al caso base. Una vez se llega al caso base, el resultado final se construye por partes al reportar cada llamada un valor al elemento que la llama.
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Este archivo de datos [2014 Popularity of Baby Names](../../../../cur/programming/3-lists/old/5-big-data/yob2014.txt) contiene una larga lista de nombres de bebé del 2014. Importa los datos, luego construye un algoritmo que devuelva todos los nombres en orden alfabético con una letra dada:

   ```{image} ../../../../img/8-recursive-reporters/biglistnames.es.png
   :alt: "nombres que empiezan por(Z) reporta {....,Zacary, Zaccal, Zaccahaeus, Zaccheus, Zach, ...}"
   :class: indent
   ```
:::
::::
