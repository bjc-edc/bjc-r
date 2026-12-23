# Conversión binaria

:::{learn}
**En este laboratorio**, extenderás tu trabajo con la [representación binaria de la Unidad 4](course:csp/internet/representation-compression/binary) a programar la conversión base en Snap!.

**En esta página**, explorarás un enfoque, más elegante, a la conversión base.
:::

En la [Unidad 4](../../4-internet/4-representation-compression/5-binary.md) aprendiste sobre la representación binaria de un número. En este proyecto, escribe un reportero `decimal->binario` que tome un *número* (que Snap! representa en decimal) como entrada y que reporte una *cadena de ceros y unos* que representen el mismo número en binario:

```{image} ../../../../img/8-recursive-reporters/9827.es.png
:alt: "decimal->binario (9827) reporting 10011001100011"
:class: indent
```

Para resolver este problema, deberás trabajar con la división de enteros en cociente y resto. Por ejemplo, 17 ÷ 5 es **3** con un **resto de 2**. Aquí se explica cómo encontrar el cociente y el resto en Snap! :

```{image} ../../../../img/8-recursive-reporters/quotient.es.png
:alt: "(piso) of (17/5), reporta 3"
:class: indent
```

```{image} ../../../../img/8-recursive-reporters/mod.es.png
:alt: "(17)módulo(5), reporta 2"
:class: indent
```

:::{endnote}
El `piso` (o *suelo*) es el entero más grande menor o igual a ese número. Por ejemplo, el suelo de 3.87 es 3. La función de suelo está en un bloque con otras funciones matemáticas. En la paleta, se ve así: <img src="../../../../img/blocks/sqrt-of-10.es.png" alt="raíz cuadrada" class="nopadtb"> Necesitarás cambiar la operación en el menú desplegable.

El bloque `módulo` reporta el *resto* cuando la primera entrada se divide entra la segunda. Aprendiste acerca de `módulo` en [Unidad 2 Laboratorio 4 Página 1: El operador `módulo`](course:csp/complexity/making-computers-do-math/mod-operator).
:::

:::::::{for-you-to-do}
1. Escribe el bloque `decimal->binario`.

   ::::::{endnote}
   :::::{dropdown} ¿Necesitas una pista?
   La sugerencia más importante es que la construcción de la cadena binaria debería funcionar de **derecha a izquierda**, porque el bit más a la derecha es siempre la columna de las unidades, mientras que el valor del bit más a la izquierda cambia según la cantidad de dígitos que tenga el número.

   ::::{dropdown} ¿Necesitas más pistas?
   Recuerda, la **entrada** de tu bloque es un **número**, por lo que haces aritmética con él; el valor **reportado** por su bloque es una **cadena de texto**, por lo que necesita operadores de cadena (`unir`) para crearlo.

   :::{dropdown} ¿Necesitas un poco más de apoyo?
   Intenta hacer estos cálculos a mano y busca conexiones. Las conexiones pueden ayudarte a comprender cómo escribir tu código.

   ```{image} ../../../../img/icons/talk-with-your-partner.es.png
   :alt: "Habla con tu compañero"
   :class: imageRight
   ```

   - Explica por qué 13 es 1101 en binario.
   - Escribe 26 en binario. Escribe 27 en binario. ¿Cómo se relaciona cada uno con escribir 13 en binario?
   - ¿Cuáles son el cociente y el resto cuando divides 27 entre 2?
   :::
   ::::
   :::::
   ::::::

2. :::{div}
   :class: saveAs

   <span class="text">"U8L2-Base-Conversion"</span>![Guarda tu trabajo como U8L2-Conversión-Base](../../../../img/icons/save-this-as.es.png)
   :::
:::::::
