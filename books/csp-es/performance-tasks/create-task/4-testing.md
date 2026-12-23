# Probar tu proyecto

:::{learn}
**En esta página**, reflexionarás sobre tus especificaciones para diseñar un plan de pruebas y, a continuación, ejecutarás las pruebas y corregirás cualquier error.
:::

:::{comment}
CRD-2.J.1, CRD-2.J.2, CRD-2.J.3
:::

Después de desarrollar un prototipo, deberás probarlo y revisarlo en función de los resultados. Pero probar es más que "simplemente jugar con el programa como usuario". La mejor forma de probar es hacerlo de manera sistemática y requiere consultar los requisitos del programa para identificar una variedad de entradas para probar diferentes posibilidades de comportamiento del usuario (incluidos casos extremos, como palabras muy largas, números muy pequeños, clics muy rápidos, etc.) e identificar los resultados esperados para estas entradas.

::::{for-you-to-do}
1. :::{comment}
   CRD-2.J
   :::

   Volviendo a tus especificaciones, identifica: los tipos de entradas que toma tu programa, una variedad de casos diferentes y extremos para estas entradas, y los resultados esperados para cada caso. Registra estas entradas de prueba y sus resultados esperados.
::::

Lo que tendrás que hacer para corregir errores en tu programa depende del tipo de error que se produzca:

::::{vocab}
:size: full

:::{comment}
CRD-2.I.1, CRD-2.I.2, CRD-2.I.3, CRD-2.I.4
:::

- Un **error de lógica** hace que el programa produzca la salida incorrecta. (¡Este es el error más común en Snap!)

- Un **error de sintaxis** significa que no se siguieron las reglas del lenguaje de programación. (Estos son más comunes en los lenguajes basados en texto porque puedes escribir fácilmente mal algo u olvidar un punto y coma o comillas necesarios. En comparación, Snap! no te permite colocar un bloque donde no funciona).

- Un **error en tiempo de ejecución** es un error que ocurre mientras se ejecuta el programa. Lo que cuenta como un error en tiempo de ejecución depende del programa que estés utilizando; en Snap! estos son los errores que detienen tu programa con un halo rojo que rodea el bloque que causó el error. Por ejemplo:

  ```{image} ../../../../img/ap-support/run-time-error.es.png
  :alt: "elemento (1) de (1 + 1) reporta 'Mmm... espera una lista pero recibe un número"
  :class: indent
  ```

- Un **error de desbordamiento** ocurre cuando un número es demasiado extremo para que la computadora lo maneje (demasiado grande o demasiado pequeño).
::::

:::{comment}
CRD-2.I.5
:::

Hay muchas maneras de encontrar y corregir errores. Aquí están algunas de las más comunes:

- Casos de prueba: identificación de casos de entrada extremos para probar e identificar sus resultados esperados (este es el método principal que utilizarás).

- Rastreo manual: leer el código *a mano* y probar varios casos como si fueras la computadora

- Visualizaciones: crear una forma visual de ver lo que está haciendo tu programa (como un observador variable o un gráfico de entradas, resultados esperados y resultados reales)

  :::{sidenote}
  Aprendiste sobre Pasos visibles en [Unidad 1 Laboratorio 3 Página 1: Explorar el movimiento](../../1-introduction/3-drawing/1-exploring-motion.md).
  :::

- Depuradores: algunos lenguajes de programación incluyen una función de depuración que te ayudará a localizar y comprender errores (como Pasos visibles en Snap!)

- Agregar salida(s): puedes agregar bloques `decir` a tu código o agregar observadores de variables temporales para ayudarte a comprender qué valores contiene tu programa en diferentes momentos (¡esta es otra gran estrategia en Snap!)

:::{endnote}
Aprendiste otras técnicas de depuración (*debugging*) en [Unidad 3 Laboratorio 1 Página 6: Depuración en resumen](../../3-lists/1-abstraction/6-debugging-recap.md).
:::

:::{for-you-to-do}
2. {ap-standard}`CRD-2.I parts a and b`

   Comprueba si hay errores en tu programa. Prueba las entradas que has seleccionado y registra sus resultados. ¿Hubo alguna discrepancia entre lo que esperabas y lo que sucedió? Resuelve cualquier problema y vuelve a probar.
:::
