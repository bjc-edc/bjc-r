# Recorrer una lista

:::{learn}
**En este laboratorio**, utilizarás tu habilidad con la recursividad para construir algunas funciones avanzadas.

**En esta página**, investigarás acerca de un patrón de código común.
:::

:::{sidenote}
Decir que agregar "s" a una palabra siempre forma el plural es una simplificación excesiva. Si hiciste el proyecto opcional de Plurales y te apetece, puedes usar tu trabajo del bloque `plural` que hiciste en la [Unidad 2](https://bjc.edc.org/bjc-r/cur/programming/2-complexity/optional-projects/5-plurals2.es.html).
:::

Aquí tienes el bloque `plurals` del laboratorio 1. Toma una *lista de palabras* como entrada y reporta una lista de los plurales de esas palabras. Aunque hay una manera de construir este bloque usando `mapear`, ten paciencia con nosotros: hay una buena razón para investigar esta versión recursiva.

```{image} ../../../../img/8-recursive-reporters/plurals.es.png
:alt: "plurales (palabras){si(¿vacío?(palabras)){reportar(lista{})}sino{reportar(unir(elemento(1) de (palabras) (s) delante de (plurales(todas menos la primera (palabras))))}}"
:class: indent
```

:::{take-note}
La idea principal es poder dividir una lista en su primer elemento y el resto de los elementos, formar el plural del primero y hacer una llamada recursiva para el resto. El bloque `delante de` puede parecer extraño al principio, con sus entradas asimétricas (un elemento, una lista), pero junta el plural de la primera palabra y los plurales del resto de las palabras.

Este patrón de código se puede usar para crear muchos reporteros recursivos útiles que tienen un caso base simple y una llamada recursiva simple.
:::

::::{for-you-to-do}
**Haz los siguientes ejercicios usando recursividad, no funciones de orden superior.**

1. :::{sidenote}
   Intenta modificar el código de `plurales`.
   :::

   Haz un bloque `raíz cuadrada` que tome una lista de números como entrada y reporte una lista de las raíces cuadradas de los números.

   ```{image} ../../../../img/8-recursive-reporters/squares-ex.es.png
   :alt: "raíz cuadrada(lista{7,8,1}) reporta {49,64,1}"
   :class: indent
   ```

2. Crea un bloque `exagerar` que tome una oración como entrada y reporte una oración en la que cada número en la entrada se duplique, "bueno" se reemplace por "excelente", "malo" por "terrible", "me gusta" por "me encanta" y "no me gusta" por "lo odio".

   ```{image} ../../../../img/8-recursive-reporters/ex-ex.es.png
   :alt: "exagerar(Me comí 6 tacos muy buenos), reporta que comí 12 tacos muy buenos"
   :class: indent
   ```

   Para hacer esto, importa la biblioteca de "palabras, oraciones". Luego, usa una función "envolvente" que transforme la oración en una lista de palabras y viceversa de nuevo:

   ```{image} ../../../../img/8-recursive-reporters/exaggerate.es.png
   :alt: "exagerar(oración){reportar(lista->oración(exagerar lista de palabras(oración->lista(oración))))}"
   :class: indent
   ```

   :::{sidenote}
   ¿Qué debe hacer la función auxiliar con las otras palabras?
   :::

   El bloque `exagerar lista de palabras` será recursivo.

   También necesitarás una función de ayuda `exagerar palabra` que funcione en una sola palabra, buscando para palabras y tipos específicos para exagerar.

3. :::{div}
   :class: saveAs

   <span class="text">"U8L4-Construir-FOS"</span>![Guarda tu trabajo como U8L4-Construir-FOS](../../../../img/icons/save-this-as.es.png)
   :::
::::
