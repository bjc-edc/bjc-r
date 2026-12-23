# Conversión base

:::{learn}
**En esta página**, generalizarás desde la conversión base con binario a la conversión con *cualquier* base.
:::

Aquí hay una solución para la conversión binaria de enteros no negativos:

```{image} ../../../../img/8-recursive-reporters/tobinary.es.png
:alt: "decimal->binario(número){si(número<2){reportar(número)}sino{reportar(unir(decimal->binario(piso(número/2)))(número módulo 2))}}"
:class: indent
```

Si un número se puede representar con un solo dígito, lo usamos como caso base. Para el binario, los únicos números que se pueden representar con un solo dígito son el 0 y el 1, por lo que probamos para ver si el número es menor que 2. Si es así, lo reportamos.

:::{sidenote}
Puede sorprender que no usemos un combinador aritmético, pero el resultado deseado es un *numeral*, una cadena de texto. Es por eso que el combinador es una operación de cadena.
:::

En el caso recursivo, el dígito binario más a la derecha es el resto al dividir el número entre 2. Los otros dígitos provienen de una llamada recursiva al cociente al dividir entre 2. El combinador es `unir` porque queremos unir los dígitos.

::::{for-you-to-do}
1. Escribe el bloque `base 7`, que muestra un número en base 7.

   ```{image} ../../../../img/8-recursive-reporters/base7example.es.png
   :alt: "base7( 9827), reporta 40436"
   :class: indent
   ```

2. Generaliza el patrón con un bloque `base` que toma la base como una segunda entrada:

   ```{image} ../../../../img/8-recursive-reporters/base2.es.png
   :alt: "(9827)base(2), reporta 10011001100011"
   :class: indent
   ```

   ```{image} ../../../../img/8-recursive-reporters/base7.es.png
   :alt: "(9827)base(7), reporta 40436"
   :class: indent
   ```

   ```{image} ../../../../img/8-recursive-reporters/base8.es.png
   :alt: "(9827)base(8), reporta 23143"
   :class: indent
   ```

   ```{image} ../../../../img/8-recursive-reporters/base10.es.png
   :alt: "(9827)base(10), reporta 9827"
   :class: indent
   ```

3. :::{sidenote}
   Snap! mostrará este número en decimal, pero lo estás convirtiendo a un *número*, no a una cadena de dígitos.
   :::

   Escribe la función inversa `desde la base` que toma una cadena (de texto) de dígitos y una base como entradas, y reporta el número correspondiente.

   ```{image} ../../../../img/8-recursive-reporters/frombase.es.png
   :alt: "(23143)desde la base(8) reportia 9827"
   :class: indent
   ```
::::

:::{if-time}
4. Mejora el bloque `base` para que pueda subir a la base 36 usando las letras `a`‒`z` como dígitos con valores 10‒35.

   ```{image} ../../../../img/8-recursive-reporters/common.png
   :alt: "(32562)base(15), reporta 99ac"
   :class: indent
   ```

   ```{image} ../../../../img/8-recursive-reporters/w00zy.png
   :alt: "(53749006)base(36) reporta w00zy"
   :class: indent
   ```

5. Mejora el bloque `desde la base` para admitir bases hasta 36 de la misma manera.
:::
