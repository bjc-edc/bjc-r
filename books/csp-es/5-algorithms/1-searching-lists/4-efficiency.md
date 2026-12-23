# ¿Exactamente cuánto más rápido es la búsqueda binaria?

:::{learn}
**En esta página**, compararás el tiempo que se requiere para realizar una búsqueda binaria y una búsqueda lineal.
:::

::::{for-you-to-do}
1. {ap-standard}`AAP-2.P.3`

   Localiza el bloque ![búsqueda líneal para () en 'lista ranura de entrada'](../../../../img/5-algorithms/linear-search.es.png) incluido en tu proyecto y mira dentro de él. Compáralo con el algoritmo que usaste para contar el número de palabras de cinco o siete letras. Este bloque hace el mismo cálculo que el bloque de búsqueda binaria,&nbsp; pero utiliza el algoritmo lineal.

2. Utiliza ![tiempo de ejecución computacional de 'ranura de entrada'](../../../../img/5-algorithms/computation-time-of.es.png)para probar cuánto tiempo le toma a la `búsqueda lineal` encontrar la palabra "zumo" en cada lista.

   :::{div}
   :class: bjc-table bordered center standard

   <table>
   <tr><th scope="col">Longitud de la lista</th><th scope="col">Tiempo de la <code>búsqueda lineal</code></th></tr>
   <tr><td>1000</td><td><br></td></tr>
   <tr><td>10,000</td><td><br></td></tr>
   <tr><td>100,000</td><td><br></td></tr>
   </table>
   :::

3. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Mira la tabla. ¿Cómo describirías lo que sucede con el tiempo a medida que la entrada se hace más grande?
::::

La cantidad actual de tiempo físico que se necesita para resolver un problema depende no solo de tu algoritmo, sino también de la velocidad de tu ordenador y de qué otros programas tienes en ejecución, etc. Por lo tanto, los informáticos que quieren medir la velocidad de un algoritmo lo hacen en términos del número de *pasos*. Por ejemplo, lo qué realmente queremos saber sobre la eficiencia del algoritmo de `búsqueda lineal` es cúantas veces el {var}`elemento actual` es comparado al&nbsp; {var}`valor` (es decir, cuántas veces <img src="../../../../img/5-algorithms/current-item=value.es.png" alt="(elemento actual) = (valor)" class="nopadtb"> es llamado).

::::{for-you-to-do}
4. {ap-standard}`AAP-2.P.3`

   Añade otra columna a tu tabla. Asumiendo que "zumo" es la *última palabra* en cada lista de palabras, ¿cuántas comparaciones son hechas por el algoritmo de `búsqueda lineal` para cada lista?

   :::{div}
   :class: bjc-table bordered center standard

   <table>
   <tr><th scope="col">Longitud de la lista</th><th scope="col">Tiempo de la <code>búsqueda lineal</code></th><th scope="col">Pasos de la  <code>búsqueda lineal</code></th></tr>
   <tr><td>1000</td><td><br></td><td><br></td></tr>
   <tr><td>10,000</td><td><br></td><td><br></td></tr>
   <tr><td>100,000</td><td><br></td><td><br></td></tr>
   </table>
   :::

5. ```{image} ../../../../img/icons/talk-with-your-partner.es.png
   :alt: "Habla con tu compañero"
   :class: imageRight
   ```

   ¿Cómo describirías lo que sucede con el número de *pasos* a medida que la lista de entradas se hace más grande? Escribe tu hipótesis sobre este patrón.

6. ¿Lo que sucede con los pasos coincide con lo que sucede con el tiempo? Es decir, ¿puedes contar los pasos como una medida de tiempo?
::::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Eficiencia**

{ap-standard}`AAP-4.A.3`

La relación entre el tamaño de la entrada y el número de pasos requeridos para resolver un problema es la **eficiencia** (*efficiency*) del algoritmo utilizado para resolver el problema.
:::

{ap-standard}`AAP-4.A.4, AAP-4.A.5`

Contando el número de pasos, como lo acabas de hacer, es *informal*, pero es una buena forma de determinar la eficiencia de un algoritmo.&nbsp; La medición *formal*&nbsp;de un algoritmo requiere de una prueba matemática.

:::{take-note}
En este curso, la mayoría de las veces estás trabajando con problemas pequeños, por lo que no importa lo eficiente que sea el algoritmo. Pero en el mundo real, los programadores se ocupan de listas de miles de millones de elementos, por lo que la eficiencia de un algoritmo puede marcar una gran diferencia.
:::

::::{for-you-to-do}
7. {ap-standard}`AAP-2.P part a`

   {ap-standard}`AAP-2.P.3`

   Ahora, prueba cuánto tiempo le toma a la `búsqueda binaria`encontrar la palabra "zumo" en las listas *clasificadas*, y determina cuántas comparaciones por el algoritmo si "zumo" es la última palabra en cada lista.

   :::{div}
   :class: bjc-table bordered center standard

   <table>
   <tr><th scope="col">Longitud de la lista</th><th scope="col">Tiempo de la <code>búsqueda lineal</code></th><th scope="col">Pasos de la  <code>búsqueda lineal</code></th></tr>
   <tr><td>1000</td><td><br></td><td><br></td></tr>
   <tr><td>10,000</td><td><br></td><td><br></td></tr>
   <tr><td>100,000</td><td><br></td><td><br></td></tr>
   </table>
   :::

8. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)Describe lo que sucede con el tiempo y el número de pasos a medida que la lista de entradas se hace más grande. Escribe tu hipótesis.

9. {ap-standard}`AAP-2.P.3, AAP-4.A.6`

   Mira de nuevo tus tablas de algoritmos para la `búsqueda lineal`y la&nbsp; `búsqueda binaria`, y compara los dos algoritmos de búsqueda:

   1. ¿Cúal tiene más bloques en su código?
   2. ¿Cuál se ejecuta más rápido para grandes entradas?
   3. ¿Qué algoritmo es más eficiente?

10. {ap-standard}`AAP-2.P part b`

    ![Escribe tus ideas](../../../../img/icons/write-out-thoughts.es.png) ¿Cuáles son los dos requerimientos para utilizar la búsqueda binaria?
::::
