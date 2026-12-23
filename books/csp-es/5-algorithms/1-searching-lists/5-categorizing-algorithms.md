# Categorizar algoritmos

:::{learn}
**En esta página**, compararás cuatro algoritmos y aprenderás cómo cada uno de ellos toma una categoría diferente de tiempo para ejecutarse.
:::

::::{for-you-to-do}
1. Localiza el bloque ![25,000 enteros empezando desde ()](../../../../img/5-algorithms/25000integers.es.png) incluido en tu proyecto, y registra el tiempo que demora para varios números iniciales.

   :::{div}
   :class: bjc-table bordered center standard

   <table>
   <tr><th scope="col">Número inicial</th><th scope="col">Tiempo de <code>25,000 números enteros<br></code></th></tr>
   <tr><td>1000</td><td><br></td></tr>
   <tr><td>10,000</td><td><br></td></tr>
   <tr><td>100,000</td><td><br></td></tr>
   <tr><td>1,000,000</td><td><br></td></tr>
   <tr><td>10,000,000</td><td><br></td></tr>
   </table>
   :::

2. ```{image} ../../../../img/icons/talk-with-your-partner.es.png
   :alt: "Habla con tu compañero"
   :class: imageRight
   ```

   Mira la tabla. ¿Cómo describirías lo que sucede con el tiempo a medida que el número inicial se hace más grande? Escribe una hipótesis sobre este patrón.

3. :::{sidenote}
   :size: big

   Hay varias maneras diferentes de ordenar una lista, algunas de las cuales aprenderás en la Unidad 8. El bloque `categoría` utiliza un algoritmo de "categoría de inserción".
   :::

   Localiza el bloque <img src="../../../../img/5-algorithms/sort.es.png" alt="ordenar &#x27;ranura de entrada de lista&#x27;" class="nopadtb"> incluido en tu proyecto, y prográmalo para cada longitud de lista.

   :::{div}
   :class: bjc-table bordered center standard

   <table>
   <tr><th scope="col">Longitud de la lista</th><th scope="col">Tiempo de la <code>categoría</code></th></tr>
   <tr><td>10</td><td><br></td></tr>
   <tr><td>100</td><td><br></td></tr>
   <tr><td>1000</td><td><br></td></tr>
   </table>
   :::

4. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png)¿Cómo describirías lo que sucede con el tiempo a medida que el tamaño de la lista de entrada se hace más grande? Escribe una hipótesis.
::::

Puedes clasificar los algoritmos por la cantidad de tiempo que tardan en ejecutarse.

::::{for-you-to-do}
{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Tiempo lineal**, **tiempo sublineal**, **tiempo constante** y **tiempo cuadrático**

- Un algoritmo toma **tiempo lineal** (*linear time*) el número de pasos es proporcional al tamaño de la entrada; doblando el tamaño de la entrada se dobla el tiempo requerido.
- Un algoritmo toma **tiempo sublineal** (*sublinear time*) si el tiempo aumenta más lentamente que el tamaño.
- Un algoritmo toma **tiempo constante** (*constant time*) si toma la misma cantidad de tiempo sin importar el tamaño de la entrada.
- Un algoritmo toma **tiempo cuadrático** (*quadratic time*) si el número de pasos es proporcional al *cuadrado* del tamaño de la entrada.
:::

5. Vuelve a mirar tu tabla para la `búsqueda lineal`. Confirma que al multiplicar la longitud de la lista por diez, se multiplica aproximadamente el tiempo empleado por diez&nbsp;(*tiempo lineal*).
6. Vuelve a mirar tu tabla para la `búsqueda binaria`. Confirma que el tiempo de búsqueda para cada lista de palabras es menor que para la búsqueda lineal (*tiempo sublineal*).
7. Vuelve a ver tu tabla para los `25,000 números enteros`. Confirma que toma aproximadamente la misma cantidad de tiempo independientemente de la entrada (*tiempo constante*).
8. Vuelve a ver tu tabla para `ordenar`. Confirma que al multiplicar la longitud de la lista por diez, se multiplica aproximadamente el tiempo por cien. (*tiempo cuadrático*).
::::

La diferencia entre la búsqueda lineal y la búsqueda binaria puede ser muy importante si se busca en una lista de diez millones de elementos, pero la diferencia *más* importante en el algoritmo de eficiencia está entre el tiempo polinómico (proporcional a cualquier potencia del tamaño de la entrada) y el tiempo exponencial.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Tiempo polinómico** y **tiempo exponencial**

- Un algoritmo toma **tiempo polinómico** si el número de pasos es menor o igual a una potencia del tamaño de la entrada, como la constante (*n*{sup}`0`), sublineal, lineal (*n*{sup}`1`), cuadrático (*n*{sup}`2`), o cúbico (*n*{sup}`3`).
- Un algoritmo toma **tiempo exponencial** si el número de pasos es menor o igual a una función como 2<sup>*n*</sup>, 10<sup>*n*</sup>, etc., que es mucho más lento que cualquier polinomio.
:::

En un algoritmo de tiempo exponencial, solo *añadiendo 1* al tamaño de la entrada (*n*) of a 2<sup>*n*</sup> el algoritmo de tiempo ¡*duplica* el número de pasos! Así que, por ejemplo, si el tamaño de la entrada es 20, *cualquier* algoritmo de tiempo polinómico será lo suficientemente rápido, pero un algoritmo de tiempo exponencial puede tomar muchos *años* en finalizar.

```{image} ../../../../img/5-algorithms/algorithm-time-graphs.gif
:alt: "gráfica animada de tiempo contra tamaño de la entrada que dibuja cinco curvas, una a la vez: una recta que sube desde el origen (tiempo lineal), una curva que sube rápido y luego se aplana (tiempo logarítmico), una recta horizontal (tiempo constante), una curva que se dobla hacia arriba y cruza por encima de la recta (tiempo cuadrático) y una curva que sube casi en vertical (tiempo exponencial)"
:class: indent noshadow
:width: 230px
```

{anchor}`exam-1`

:::{ap-exam}
:size: full

- {ap-standard}`AAP-4.A.7`

  El término "**tiempo razonable**" describe cualquier algoritmo que se ejecuta en tiempo polinómico. Los algoritmos de tiempo exponencial *no* son considerados razonables.
:::

{ap-standard}`AAP-2.M.2 text before bullets`

Una razón por la que vale la pena aprender estas categorías es para evitar reinventar la rueda. Por ejemplo, has aprendido que si una lista está ordenada, puedes buscarla en tiempo sublineal utilizando la búsqueda binaria. Por lo tanto, cuando escribas un programa que necesite buscar en una lista repetidamente, vale la pena ordenar la lista antes de buscar. Conocer los algoritmos que ya existen puede ayudarte a construir nuevos algoritmos.

Todos los algoritmos que has explorado hasta ahora en este laboratorio (`búsqueda lineal`; `búsqueda binaria`; `25,000 números enteros`; y `ordenar`) son algoritmos de tiempo razonable. La siguiente actividad opcional es un ejemplo de un algoritmo de tiempo exponencial.

::::{if-time}
Un problema que puede ser familiar y que requiere un algoritmo de tiempo exponencial es el de calcular cualquier elemento dado del Triángulo de Pascal. En el triángulo de Pascal, cada número se encuentra sumando los dos números de arriba. Por ejemplo, 4 + 6 = 10 y 15 + 6 = 21 como se muestra abajo. El primer y último número de cada fila, que no tienen dos números encima de ellos son 1.

```{image} ../../../../img/5-algorithms/pascals-triangle-numbers.jpg
:alt: "1 1 1 1 2 1 1 3 3 1 1 4 6 4 1 1 5 10 10 5 1 1 6 15 20 15 6 1 1 7 21 35 35 21 7 1 1 8 28 56 70 56 28 8 1"
:class: indent noshadow
```

```{image} ../../../../img/5-algorithms/pascals-triangle-6-3-reporting.es.png
:alt: "triángulo de Pascal, fila: (6) posición (3) reporta 10"
:class: indent
```

9. Localiza el bloque ![triángulo de Pascal, fila: () posición: ()](../../../../img/8-recursive-reporters/pascals-triangle.es.png) incluido en tu proyecto, y prográmalo para varias entradas.

   :::{endnote}
   Si tardan demasiado en ejecutarse, puedes detener el programa; solo tienes que rellenar la tabla hasta donde te permita la velocidad de tu computadora.
   :::

   :::{div}
   :class: bjc-table bordered center

   <table>
   <tr><th scope="col">Entradas</th><th scope="col">Triángulo de tiemo de Pascal</th></tr>
   <tr><td>5, 2</td><td><br></td></tr>
   <tr><td>10, 5</td><td><br></td></tr>
   <tr><td>15, 7</td><td><br></td></tr>
   <tr><td>20, 10</td><td><br></td></tr>
   <tr><td>25, 12</td><td><br></td></tr>
   </table>
   :::

   :::{endnote}
   El valor de la&nbsp; {var}`fila` es la entrada del `triángulo de Pascal` que interesa. (La entrada de {var}`posición` solo se da para obtener un tiempo para una de las posiciones cercanas al centro de la fila, que tardan más en calcularse.)
   :::

   Estas entradas de {var}`fila` son muy pequeñas comparadas con el tamaño de la entrada de los algoritmos de `búsqueda lineal`, `búsqueda binaria`, y `ordenar`, y aún así el tiempo requerido para el `triángulo de Pascal` es mucho mayor. Tu computadora probablemente no puede hacer mucho más allá de los {var}`25`.

   :::{endnote}
   Este algoritmo funciona sumando los dos números de arriba usando el algoritmo dentro de sí mismo recursivamente, pero hay mejores algoritmos que calculan el valor de un número en el triángulo de Pascal en tiempo lineal.
   :::
::::

:::::{for-you-to-do}
10. {ap-standard}`AAP-4.A part a`

    Escribe un párrafo que explique la diferencia entre los algoritmos que se ejecutan en un tiempo razonable y los que no lo hacen.

11. Esta pregunta es similar a las que verás en el examen de AP CSP.

    {anchor}`self-check-1`

    ::::{self-check}
    La siguiente tabla muestra el tiempo que tarda la computadora en realizar varias tareas sobre los datos de ciudades de diferentes tamaños.

    :::{div}
    :class: bjc-table bordered center standard

    <table>
    <tr><th scope="col">Tarea</th><th scope="col">Ciudad pequeña<br>(población 1,000)</th><th scope="col">Ciudad mediana<br>(población 10,000)</th><th scope="col">Ciudad grande<br>(población 100,000)</th></tr>
    <tr><th scope="row">Entrada de datos</th><td>2 horas</td><td>20 horas</td><td>200 horas</td></tr>
    <tr><th scope="row">Copia de seguridad de los datos</th><td>0.5 hora</td><td>5 horas</td><td>50 horas</td></tr>
    <tr><th scope="row">Búsqueda a través de los datos</th><td>5 horas</td><td>15 horas</td><td>25 horas</td></tr>
    <tr><th scope="row">Clasificación de datos</th><td>0.01 hora</td><td>1 hora</td><td>100 hora</td></tr>
    </table>
    :::

    Basado en la información de la tabla, cuál de las siguientes tareas es probable que tome ***la mayor*** cantidad de tiempo cuando se amplía para una ciudad con una población de 1,000,000.

    :::{choice} Entrar datos
    Al multiplicar el tamaño de la población por 10, el tiempo necesario para introducir los datos también se multiplica por 10, de modo que para una población de 1.000.000, debería tomar alrededor de 10×200=2000 horas.
    :::

    :::{choice} Realizar una copia de seguridad de los datos
    Al multiplicar el tamaño de la población por 10, el tiempo necesario para hacer copias de seguridad de los datos se multiplica por 10, por lo que para una población de 1.000.000, debería tardar unas 10×50=500 horas.
    :::

    :::{choice} Buscar entre los datos
    La búsqueda de datos parece aumentar en unas 10 horas cada vez que la población se multiplica por 10, por lo que para una población de 1.000.000, debería llevar unas 35 horas..
    :::

    :::{choice} Clasificar datos
    :correct:

    ¡Correcto! Al multiplicar el tamaño de la población por 10, el tiempo necesario para la clasificación de los datos se multiplica por 100. Por lo tanto, para una población de 1.000.000, debería tomar alrededor de 100×100=10.000 horas.
    :::
    ::::
:::::
