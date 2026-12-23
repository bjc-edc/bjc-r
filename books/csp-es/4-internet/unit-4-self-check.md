# Laboratorio 1: Redes informáticas

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 1**](1-reliable-communication/1-what-is-internet.md#self-check-1)
:::

¿Cuál de las siguientes ***no*** es una ventaja de almacenar datos usando la *computación en la nube?*?

:::{choice} Previene la pérdida de datos debido al mal funcionamiento de la computadora personal del usuario.
Es una de las principales ventajas de la computación en la nube.
:::

:::{choice} Fácil de escalar desde el uso individual hasta la implementación por parte de grandes empresas.
Es una de las principales ventajas de la computación en la nube.
:::

:::{choice} Tiene potencial para ser amigable con el medio ambiente debido a que muchos usuarios comparten eficientemente grandes sistemas y recursos.
Es una de las principales ventajas potenciales de la computación en la nube.
:::

:::{choice} Seguridad y privacidad mejoradas con respecto al almacenamiento de datos en una computadora personal.
:correct:

Correcto. Con la computación en la nube, está confiando tus a otra persona.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 2**](1-reliable-communication/2-network-redundancy.md#self-check-1)
:::

```{image} ../../../img/4-internet/redundant-2.jpg
:alt: "Gráfico de una red con un emisor y un receptor en cada extremo, y múltiples conexiones entre varios nodos entre ellos"
:class: imageRight
:height: 250px
```

En este modelo de red, ¿cuál es el número *mínimo* de nodos (puntos de conexión) que pueden dejar de funcionar antes de que el emisor y el receptor no puedan comunicarse? (Aparte del remitente o el receptor, por supuesto).

:::{choice} 1
No hay nodos que sean vitales para el sistema. Elige cualquier nodo para que deje de funcionar, pero pueda encontrar otro camino.
:::

:::{choice} 2
:correct:

¡Correcto! Si el nodo con seis conexiones cae y también cualquiera de los dos a su izquierda, el emisor y el receptor no pueden comunicarse.
:::

:::{choice} 3
Intenta encontrar una cantidad menor de nodos que al dejar de funcionar interrumpan la comunicación.
:::

:::{choice} 4
Intenta encontrar una cantidad menor de nodos que al dejar de funcionar interrumpan la comunicación.
:::

:::{choice} 5
Intenta encontrar una cantidad menor de nodos que al dejar de funcionar interrumpan la comunicación.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 2**](1-reliable-communication/2-network-redundancy.md#self-check-2)
:::

```{image} ../../../img/4-internet/redundant-2.jpg
:alt: "Gráfico de una red con un emisor y un receptor en cada extremo, y múltiples conexiones entre varios nodos entre ellos"
:class: imageRight
:height: 250px
```

En el mismo modelo de red, ¿cuál es el número *máximo* de nodos que pueden fallar y aun así permitir que el remitente y el receptor se comuniquen?

:::{choice} 10
Dibuja un camino del remitente al receptor que aún funcione.
:::

:::{choice} 9
Dibuja un camino del remitente al receptor que aún funcione.
:::

:::{choice} 8
:correct:

¡Correcto! Si los cuatro nodos de la derecha y *también* los cuatro nodos de la izquierda fallan, los dos nodos restantes en el medio aún permitirán que el remitente y el receptor se comuniquen.
:::

:::{choice} 7
Intenta encontrar una mayor cantidad de nodos que puedan dejar de funcionar sin impedir la comunicación.
:::

:::{choice} 6
Intenta encontrar una mayor cantidad de nodos que puedan dejar de funcionar sin interrumpir la comunicación.
:::
::::

## Laboratorio 2: Ciberseguridad

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 2, página 5**](2-cybersecurity/5-security-risks.md#self-check-1)
:::

¿Cuáles de las siguientes son vulnerabilidades existentes de Internet, según los expertos?

:::{choice} Un ataque físico que consiste en cortar cables de fibra óptica.
:correct:

¡Sí, pero puede haber más!
:::

:::{choice} Atacar los sistemas eléctricos que controlan la red de energía.
:correct:

¡Sí, pero puede haber más!
:::

:::{choice} Erosionar la confianza que el público en general tiene en tu privacidad en línea y transacciones seguras en línea.
:correct:

¡Sí, pero puede haber más!
:::
::::

## Laboratorio 4: Representación y compresión de datos

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 4, página 1**](4-representation-compression/1-bits.md#self-check-1)
:::

¿Cuál de los siguientes NO se puede expresar usando un bit?

:::{choice} El estado de un interruptor ON/OFF
Esto tiene dos estados posibles, por lo que un solo bit es suficiente.
:::

:::{choice} El valor de una variable booleana
Esto tiene dos valores posibles TRUE/FALSE (verdadero/falso), por lo que un solo bit es suficiente.
:::

:::{choice} El resto al dividir un entero positivo por 2
Hay dos restos posibles 0 o 1, por lo que un solo bit es suficiente.
:::

:::{choice} La posición de la manecilla de la hora de un reloj
:correct:

Correcto. La manecilla de horas abarca un rango de valores entre 1 y 12, por lo que un bit no es suficiente. En realidad requerirá 4 bits.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 4, página 2**](4-representation-compression/2-sequences.md#self-check-1)
:::

Una empresa minorista en línea en particular utiliza secuencias binarias de 9 bits para identificar cada producto único para la venta. Con la esperanza de aumentar el número de productos que vende, la compañía planea cambiar a secuencias binarias de 10 bits. ¿Cuál de las siguientes afirmaciones describe mejor la consecuencia de usar secuencias de 10 bits en lugar de secuencias de 9 bits?

:::{choice} Dos productos más se pueden identificar de forma única.
Calcula cuántos productos se pueden identificar antes y después del cambio.
:::

:::{choice} Diez productos más se pueden identificar de forma única.
Calcula cuántos productos se pueden identificar antes y después del cambio.
:::

:::{choice} El doble de productos se pueden identificar de forma única.
:correct:

Correcto. Antes 2{sup}`9`=512 productos se pudieron identificar y ahora 2{sup}`10`=1024 los productos pueden ser identificados.
:::

:::{choice} Diez veces más productos se pueden identificar de forma única.
Calcula cuántos productos se pueden identificar antes y después del cambio.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 4, página 5**](4-representation-compression/5-binary.md#self-check-1)
:::

Un programa en particular utiliza 4 bits para representar números enteros. Cuando ese programa suma los números 9 y 7, el resultado se da como 0. Identifica la mejor explicación del resultado.

:::{choice} Los datos se corrompieron durante la operación debido a una falla técnica.
Si bien la corrupción de datos es posible, no es una explicación probable para la recurrencia del resultado, como se puede demostrar con repetidos intentos de agregar 9 y 7.
:::

:::{choice} El resultado se debió a un error de redondeo
No hay redondeo hecho aquí.
:::

:::{choice} El resultado se debió a un error de desbordamiento.
:correct:

Correcto. 9 + 7 = 16, que está más allá de la capacidad de 4 bits para expresar. 0=(0000){sub}`2` es el primero y 15=(1111){sub}`2` es el último entero expresable en un sistema de 4 bits. 16=(10000){sub}`2` conduce a un desbordamiento.
:::

:::{choice} Se utilizó una representación de punto flotante para aproximar el resultado.
0 no es una aproximación de 16.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 4, página 6**](4-representation-compression/6-compression.md#self-check-1)
:::

Un estudiante de cine graba una película en su teléfono inteligente y luego guarda una copia en su computadora. Se da cuenta de que la copia guardada es de una calidad de imagen mucho menor que la original. ¿Cuál de los siguientes podría **NO** ser una posible explicación para la menor calidad de imagen?

:::{choice} La película se guardó usando menos bits por segundo (una velocidad de bits más baja) que la película original.
Esto es probablemente lo que sucedió. ¿Cuál NO podría ser una posible explicación?
:::

:::{choice} La copia del archivo de película se corrompió de alguna manera en el proceso de guardado.
Esto es posible; sin embargo, si el archivo está dañado, es poco probable que tenga un impacto negativo constante en la calidad de la imagen.
:::

:::{choice} La película se guardó utilizando una técnica de compresión con pérdida.
Esto es muy probable. ¿Cuál NO podría ser una posible explicación?
:::

:::{choice} Cada vez que se guarda un archivo de una computadora a otra, siempre se pierde cierta información.
:correct:

Correcto. Es posible hacer duplicados exactos de información digital sin ninguna pérdida.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 4, página 6**](4-representation-compression/6-compression.md#self-check-2)
:::

Un artista visual está procesando una imagen digital. ¿Cuál de las siguientes opciones describe una transformación **sin perdida** de la que se puede recuperar la imagen original? *Elige dos respuestas.*

:::{choice} Crear el negativo de una imagen, donde los colores se invierten (las áreas oscuras aparecen claras).
:correct:

Correcto. Esta transformación es reversible y es un ejemplo de una transformación sin pérdida.
:::

:::{choice} Desenfocar los bordes de una imagen.
El desenfoque mezcla los colores en los bordes de la imagen y una vez que los colores se han mezclado, es imposible recuperar los valores RGB originales de los píxeles involucrados.
:::

:::{choice} Crear una copia en escala de grises de una imagen.
La escala de grises de una imagen reemplaza cada valor RGB con su promedio y una vez que las cantidades de rojo, verde y azul se han promediado juntas, es imposible recuperar los valores RGB originales de los píxeles.
:::

:::{choice} Creación de una copia de la imagen volteada verticalmente.
:correct:

Correcto. Esta transformación es reversible y es un ejemplo de una transformación sin pérdida.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 4, página 6**](4-representation-compression/6-compression.md#self-check-3)
:::

¿Para cuál de los siguientes tipos datos podría usarse la compresión de datos *con pérdida*? Marca todas las respuestas que apliquen.

:::{choice} El código HTML de esta página web.
¿Te alegrarías si algunas de las palabras de la página desaparecieran?
:::

:::{choice} Imagen del escritorio del equipo.
:correct:

Correcto. La imagen podría tener algunos píxeles incorrectos y aún se vería bien.
:::

:::{choice} Una película de acción en vivo en Netflix.
:correct:

Correcto. La película podría tener algunos fotogramas corruptos y aún se vería bien.
:::

:::{choice} Una caricatura en Netflix.
En realidad, los marcos dañados son más notables en una caricatura, que tiene áreas sólidas separadas por bordes afilados. (Afortunadamente, utilizando técnicas como la codificación de longitud de ejecución, es relativamente fácil obtener una versión sin pérdidas y altamente comprimida de una caricatura).
:::

:::{choice} Un libro digital, para ser leído en una computadora.
Los libros digitales no se almacenan como imágenes, sino como texto. Cualquier error será notable, como caracteres sin sentido en la página.
:::
::::
