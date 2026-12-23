# Representación binaria

Hemos visto cómo el número de bits utilizados para representar un entero afecta lo grande que puede ser. Ahora pasamos a la forma específica en que un entero de una sola palabra se codifica como bits.

{anchor}`vocab-1`

:::{vocab}
\: **Bit**

{ap-standard}`DAT-1.A.3`

La palabra "bit" es una abreviatura de la expresión en inglés ***bi**nary digi**t** (dígito binario).*
:::

{ap-standard}`DAT-1.C.1`

Las personas generalmente usan dígitos de base diez (decimales) para escribir números. Las computadoras usan la base dos (binaria).

{ap-standard}`DAT-1.C.3`

Ena notación de **base 10**, hay diez dígitos (0-9), y cada lugar vale *diez* veces el lugar a su derecha.

```{image} ../../../../img/4-internet/decimal-places.jpg
:alt: "lugares de los valores en decimal 3761: 3 en las unidades de mil, 7 en las centenas, 6 en las decenas, 1 en la unidad"
:class: indent noshadow
```

{ap-standard}`DAT-1.C.2`

En **binario, base 2**, solo hay dos dígitos (0 y 1), y cada lugar vale la pena *dos* veces el lugar a su derecha.

```{image} ../../../../img/4-internet/binary-places.jpg
:alt: "lugares de los valores en binario 1101: 1 en los octavos, 1 en los cuartos, 0 en los dobles, 1 en las unidades"
:class: indent noshadow
```

:::{endnote}
El subíndice 2 en 1101{sub}`2` significa que el 1101 está en la base 2. Los números normalmente se escriben en base 10, por lo que un subíndice 10 solo se usa cuando es necesario para mayor claridad.
:::

## Leer binario

{ap-standard}`DAT-1.C.5`

En notación de **base 10**, cada valor de lugar representa una **potencia de diez**: el lugar de las unidades (10{sup}`0` = 1), el lugar de las decenas (10{sup}`1` = 10), el lugar de las centenas(10{sup}`2` = 100), el lugar de las unidades de mil (10{sup}`3` = 1000), etc. Así, por ejemplo,:

:::{div}
:class: center

9827 &nbsp; = &nbsp; 9 × 10{sup}`3` &nbsp;+&nbsp; 8 × 10{sup}`2` &nbsp;+&nbsp; 2 × 10{sup}`1` &nbsp;+&nbsp; 7 × 10{sup}`0`
:::

{ap-standard}`DAT-1.C.4`

```{image} ../../../../img/4-internet/binary-places(18).jpg
:alt: "colocar lugares en binario 10010: 1 en los 16, 0 en los 8, 0 en los 4, 1 e2, 0 en la unidad"
:class: imageRight
```

**Base 2** utiliza la misma idea pero con **potencias de dos** en lugar de potencias de diez. Los valores de lugar binario representan el lugar de las unidades (2{sup}`0` = 1), el lugar de los dos (2{sup}`1` = 2), el lugar de los cuatro (2{sup}`2` = 4), el octavo lugar (2{sup}`3` = 8), el lugar de los dieciséis (2{sup}`4` = 16), etc. Así, por ejemplo:

:::{div}
:class: center

10010{sub}`2` &nbsp; = &nbsp; **1 × 2{sup}`4`** &nbsp;+&nbsp; 0 × 2{sup}`3` &nbsp;+&nbsp; 0 × 2{sup}`2` &nbsp;+&nbsp; **1 × 2{sup}`1`** &nbsp;+&nbsp; 0 × 2{sup}`0` &nbsp; = &nbsp; 16 &nbsp;+&nbsp; 2 &nbsp; = &nbsp; 18{sub}`10`
:::

::::{take-note}
Para traducir desde binario (por ejemplo), 101101{sub}`2` a base 10, **primero, escribe el número en un papel. A continuación, escribe los valores de lugar binario** duplicando la izquierda desde el lugar de las unidades:

:::{sidenote}
:size: big

101101{sub}`2` tiene solo seis dígitos, por lo que no necesitamos potencias de dos a la izquierda de eso.
:::

:::{div}
:class: bjc-table byte indent

<table>
<caption><span class="visually-hidden">Traducción de 101101 de binario a base 10: cada dígito binario sobre su valor posicional</span><img src="../../../../img/8-recursive-reporters/r-to-l.png" alt="flecha de derecha a izquierda" class="indent noshadow"></caption>
<tr><th scope="col">1</th><th scope="col">0</th><th scope="col">1</th><th scope="col">1</th><th scope="col">0</th><th scope="col">1</th></tr>
<tr><td><strong>32</strong></td><td>16</td><td><strong>8</strong></td><td><strong>4</strong></td><td>2</td><td><strong>1</strong></td></tr>
</table>
:::

Esto significa que este número es, en base 10, 32 + 8 + 4 + 1 = 45. Entonces, 101101{sub}`2` = 45{sub}`10`.
::::

:::{for-you-to-do}
1. {ap-standard}`DAT-1.C part a`

   Traduce estas representaciones binarias a la notación base 10:

   1. 101{sub}`2`
   2. 111{sub}`2`
   3. 1010011{sub}`2`
   4. 1000000000{sub}`2`
:::

## Escribir binario

::::{take-note}
Para traducir desde la base 10 (como 89{sub}`10`) a base 2, **primero escribe los valores de lugar binario** *duplicando a la izquierda desde el lugar de las unidades* hasta llegar a un valor mayor que su número (128 para este ejemplo). **Entonces piensa**, "Puedo sacar un 64, así que escribo un 1 allí, y quedan 25 (89&nbsp;−&nbsp;64). Tengo 0 treinta y dos, porque solo tengo 25. Pero puedo sacar 16, y quedan 9. Entonces, 8 y 1 son los últimos bits distintos de cero.

:::{div}
:class: bjc-table remainders indent

<table>
<tr><td>89<br> 25<br> 9<br> 1<br> 0</td></tr>
</table>
:::

:::{div}
:class: bjc-table byte indent

<table>
<caption><span class="visually-hidden">Traducción de 89 de base 10 a binario: cada valor posicional sobre su dígito binario</span><img src="../../../../img/8-recursive-reporters/r-to-l.png" alt="flecha de derecha a izquierda" class="indent noshadow"></caption>
<tr><th scope="col">128</th><th scope="col">64</th><th scope="col">32</th><th scope="col">16</th><th scope="col">8</th><th scope="col">4</th><th scope="col">2</th><th scope="col">1</th></tr>
<tr><td></td><td><strong>1</strong></td><td>0</td><td><strong>1</strong></td><td><strong>1</strong></td><td>0</td><td>0</td><td><strong>1</strong></td></tr>
</table>
:::

Ahora, lea el número desactivado: 1011001{sub}`2` = 89{sub}`10`.
::::

Aquí hay una descripción más precisa de este *algoritmo* para encontrar la representación binaria de cualquier número entero positivo:

:::{div}
:class: list-lower-alpha

1. Primero, encuentra la mayor potencia de dos que sea menor que el número.

2. Luego, resta esa potencia de 2 del número, mantén el nuevo número y registra un 1 en el lugar para esa potencia de 2.

3. A continuación, determina si la siguiente potencia mayor de 2 que es menor que el nuevo número, y:

   - Si lo haces, resta esa potencia de 2 del número, mantén el nuevo número y registra un 1 en el lugar para esa potencia de 2.
   - Si no es así, mantén el mismo número y registre un 0 para esa potencia de 2.

   Repite todo este paso con la siguiente potencia más grande de 2 hasta que tenga un bit (1 o 0) para todos los lugares restantes hasta e incluyendo el lugar (momento en el que no debería quedar nada del número original).
:::

La cadena de unos y ceros que has registrado es la representación binaria de tu número original.

:::::{for-you-to-do}
2. {ap-standard}`DAT-1.C part a`

   Representa estos números base 10 en binario (base 2):

   1. 63
   2. 64
   3. 65
   4. 129
   5. 128
   6. 127

3. {ap-standard}`DAT-1.C part b`

   Pon estos números en orden ascendente sin convertirlos a notación decimal:

   - 1011001{sub}`2`
   - 11001{sub}`2`
   - 100001{sub}`2`
   - 101011{sub}`2`

4. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)¿Cuál fue tu algoritmo para comparar estos números?

5. Esta pregunta es similar a las que verás en el examen AP CSP.

   {anchor}`self-check-1`

   ::::{self-check}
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
:::::
