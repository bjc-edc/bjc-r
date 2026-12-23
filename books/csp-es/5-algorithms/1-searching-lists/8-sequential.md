# Paralelismo

:::{learn}
**En esta página**, aprenderás cómo la ejecución de múltiples programas en paralelo puede reducir el tiempo total que se tarda en ejecutar un algoritmo.
:::

En Snap!, estás acostumbrado a ver un montón de programas que se ejecutan de forma independiente, que pueden o no estar asociados con diferentes objetos. Esto es una especie de *computación en paralelo*. Así que, si tuviéramos un ordenador diferente para cada objeto, eso sería el verdadero paralelismo. Tal como es, solo hay un ordenador, y divide su atención entre los procesos ejecutando un poco de uno y luego ejecutando un poco del siguiente. Específicamente, cambia en la parte inferior de los bucles (`por siempre`, `repetir`, etc.).

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Computación secuencial** vs. **computación en paralelo**

{ap-standard}`CSN-2.A.1, CSN-2.A.2`

Esta sección cubre dos modelos de computación:

- En **computación secuencial** (*sequential computing*), las operaciones se realizan en orden de una en una.
- En **computación en paralelo** (*parallel computing*), el programa se divide en pasos más pequeños, algunos de los cuales se realizan al mismo tiempo. Las computadoras modernas tienen múltiples procesadores (2, 4, u 8) en una sola computadora, para que puedas hacer un procesamiento paralelo a pequeña escala en la máquina de tu escritorio.
:::

{ap-standard}`CSN-2.A.4`

Puedes comparar la eficiencia de dos soluciones algorítmicas diferentes a un problema comparando el tiempo que les toma realizar la misma tarea.

:::::{for-you-to-do}
1. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "CSN-2.A part b, CSN-2.A.5"

   ¿Cuánto tiempo tardará este programa *secuencial* en ejecutarse?

   ```{image} ../../../../img/5-algorithms/quizlet-sequential.es.png
   :alt: "esperar (6), esperar (4), esperar (8)"
   :class: indent
   ```

   :::{choice} 18
   :correct:

   ¡Correcto!
   :::

   :::{choice} 8
   Una solución secuencial toma tanto tiempo como la suma de los tiempos de ejecución de todos sus pasos.
   :::

   :::{choice} 4
   Una solución secuencial toma tanto tiempo como la suma de los tiempos de ejecución de todos sus pasos.
   :::

   :::{choice} 6
   Una solución secuencial toma tanto tiempo como la suma de los tiempos de ejecución de todos sus pasos.
   :::
   ::::
:::::

{ap-standard}`CSN-2.A.5`

El tiempo de ejecución de un algoritmo secuencial es la suma de los tiempos de ejecución de todos sus pasos.

:::::{for-you-to-do}
2. {anchor}`self-check-2`

   ::::{self-check}
   :standard: "CSN-2.A part b, CSN-2.A.6"

   ¿Cuánto tiempo tardará este programa *paralelo* en ejecutarse?

   ```{image} ../../../../img/5-algorithms/quizlet-parallel-1.es.png
   :alt: "enviar mensaje (ir) y esperar, esperar (6) segs"
   :class: indent
   ```

   ```{image} ../../../../img/5-algorithms/quizlet-parallel-2.es.png
   :alt: "enviar mensaje (ir): esperar (4) segs"
   :class: indent
   ```

   ```{image} ../../../../img/5-algorithms/quizlet-parallel-3.es.png
   :alt: "enviar mensaje (ir): esperar (8) segs"
   :class: indent
   ```

   :::{choice} 18
   Las dos tareas `cuando yo recibo` ocurren en paralelo, no una después de la otra.
   :::

   :::{choice} 8
   El tiempo paralelo más largo importa, pero no es lo único que contribuye al tiempo total.
   :::

   :::{choice} 6
   `Transmitir y esperar`&nbsp; hasta que todas las tareas que comenzaron han terminado.
   :::

   :::{choice} 14
   :correct:

   ¡Correcto!
   :::
   ::::
:::::

{ap-standard}`CSN-2.B.1, CSN-2.B.2, CSN-2.B.3, CSN-2.B.4`

{anchor}`vocab-2`

:::{vocab}
:size: big

\: **Computación distribuida**

{ap-standard}`CSN-2.A.3`

**Computación distribuida** (*distributed computing*) es una forma de computación paralela que utiliza múltiples computadoras (tal vez incluso se extienda por todo el mundo).
:::

Escribir un programa que no hace nada más que esperar es, por supuesto, poco realista, pero lo que *es* realista es que en la mayoría de los problemas, no hay una solución que sea puramente paralela. Alguna parte de la computación tiene que hacerse de forma secuencial. En la pregunta previa,&nbsp; la parte secuencial es modelada por `esperar 6 segs`. El paralelismo con este tonto ejemplo se siente trivial, pero imagina que trabajas para Google. Millones de consultas de búsqueda y ediciones de páginas web han ocurrido hoy en día, y es tu trabajo tener que procesarlos. Si no tuvieran enormes instalaciones de servidores con miles de computadoras en cada edificio, no podrían seguir el ritmo en absoluto. La informática distribuida te permite *escalar* a problemas muy grandes.

{ap-standard}`CSN-2.A.6`

```{image} ../../../../img/5-algorithms/sequential-parallel-parts.es.png
:alt: "Diagrama de algoritmo para encontrar la longitud promedio de palabras en una lista de 100,000 palabras: los primeros dos pasos (Dividir la lista de palabras, Enviar tareas a cada otra una de las computadoras) están etiquetados como 'secuenciales'; luego, las flechas indican la ramificación en múltiples tareas (Contar todas las palabras con 'A', Contar todas las palabras con 'B', ..., Contar todas las palabras con 'Z') que están etiquetadas como 'paralelas'; finalmente, las flechas indican la reunión de estos resultados de nuevo en un solo hilo de tres pasos (Agregar los 26 resultados parciales, Dividir la suma por el total de número de palabras, Reportar el promedio) etiquetados como 'secuenciales'"
:class: noshadow imageRight
```

Como un ejemplo más específico, supongamos que quieres saber la longitud media de las palabras de una lista de 100.000 palabras. Puedes dividir la tarea entre varias computadoras (uno para cada letra de inicio). Cada computadora suma las longitudes de todas las palabras que se le asignan (todas las palabras "A", todas las palabras "B", etc.). Luego una computadora tiene que sumar los 26 resultados parciales y dividirlos por el número total de palabras para encontrar el promedio. Para calcular el tiempo de ejecución de esta solución paralela, añadirías el tiempo de ejecución de la parte paralela más larga (el tiempo de ejecución de la letra con más palabras) al tiempo de ejecución de la parte secuencial (sumando los 26 resultados parciales y dividiendo la suma por el número total de palabras).

:::::{for-you-to-do}
Debido a que cada cómputo incluye una porción secuencial, hay un límite de cuánto puede acelerar una tarea al agregar *procesadores*.

{anchor}`vocab-3`

::::{vocab}
\: **Procesador**

Un **procesador** (*processor*) es una pieza de circuitos dentro de una computadora que procesa las instrucciones de los programas de computación.

:::{div}
:class: center

![CPU](../../../../img/6-computers/Hardware_img/CPU_small.jpg)
:::

<span class="small">Créditos de la imagen: Wikipedia usuario Solipsist</span>
::::

3. {ap-standard}`CSN-2.A parts a and b, CSN-2.A.4, CSN-2.B.5`

   Supongamos que una tarea incluye un minuto de pasos secuenciales y una porción paralelizable que tomaría una hora si se hace de manera secuencial. Completa esta tabla:

   :::{div}
   :class: bjc-table bordered standard nowrap center

   <table>
   <tr><th scope="col">Número de procesadores</th><th scope="col">Tiempo total requerido</th><th scope="col">Tipo de solución</th></tr>
   <tr><td>1</td><td>61 minutos (1 hr + 1 min)</td><td>solución secuencial</td></tr>
   <tr><td>2</td><td>31 minutos (30 min + 1 min)</td><td rowspan="10">soluciones paralelas</td></tr>
   <tr><td>3</td><td><br></td></tr>
   <tr><td>4</td><td><br></td></tr>
   <tr><td>10</td><td><br></td></tr>
   <tr><td>20</td><td><br></td></tr>
   <tr><td>30</td><td><br></td></tr>
   <tr><td>60</td><td><br></td></tr>
   <tr><td>120</td><td><br></td></tr>
   <tr><td>240</td><td><br></td></tr>
   <tr><td>480</td><td><br></td></tr>
   </table>
   :::

4. {ap-standard}`CSN-2.B.5`

   Ten en cuenta la ley de los rendimientos decrecientes:

   1. Si tienes un procesador y añades uno más, ¿cuánto tiempo te ahorras?
   2. Si tienes 240 procesadores y añades 240 más, ¿cuánto tiempo te ahorras?
   3. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)¿Cuántos procesadores crees que vale la pena tener para este problema?

   ::::{endnote}
   :::{dropdown} ¿Qué es la ley de rendimientos decrecientes?
   La ley de los rendimientos decrecientes es una idea de la economía que básicamente dice que después de cierto punto, más no es mejor. Por ejemplo, si recibiste cinco regalos de cumpleaños, puede que seas más feliz que si solo recibiste uno, pero recibir más regalos no es necesariamente mejor. Imagina que recibes cien regalos. Te aburrirías abriéndolos y probablemente te sentirías abrumado. Y recibir mil o un millón de regalos no haría más feliz tu cumpleaños. La misma regla al ¡pastel de cumpleaños!
   :::
   ::::
:::::

{anchor}`vocab-4`

:::{vocab}
:size: full

\: **Aceleración**

{ap-standard}`CSN-2.A.7`

Los programadores se refieren a la **aceleración** (*speedup*) de la solución paralela para describir cuántas veces más rápido se compara la solución paralela con la solución secuencial:\
$\text{aceleración} = \frac{\text{tiempo secuencial}}{\text{tiemo paralelo}}$
:::

El hardware de la computadora es muy fiable; es raro que se averíe mientras estás ejecutando un programa. Pero en la computación distribuida con decenas de miles de computadoras trabajando en el mismo problema, es *probable* que uno de ellos falle. (Si la probabilidad de que una computadora falle durante la ejecución de un programa es de 0,0001 y utilizas 10.000 computadoras, entonces la probabilidad de que uno de ellos falle es de alrededor de 0,368, aproximadamente ¡un tercio de las veces!) Por lo tanto, el software tiene que compensar comprobando que las máquinas están funcionando y reasignando las tareas de una computadora que ha fallado a una que funciona.

Además, cuando se hacen las cosas en paralelo, los procesos paralelos pueden interferir entre sí.

:::::{endnote}
::::{dropdown} Un ejemplo de interferencia de procesos con la banca...
Si una persona retira dinero de un cajero automático al mismo tiempo que otra persona en un cajero automático diferente retira dinero de la misma cuenta, podrías encontrarte con una situación como la siguiente:

:::{div}
:class: bjc-table bordered standard nowrap center

<table>
<tr><td rowspan="9"><img src="../../../../img/5-algorithms/time-arrow.png" alt="downward pointing arrow labeled &#x27;time&#x27;" class="noshadow"></td><th scope="col">Cajero automático 1</th><th scope="col">Cajero automático 2</th></tr>
<tr><td>Busca el saldo ($100)</td><td><br></td></tr>
<tr><td><br></td><td>Busca el saldo ($100)</td></tr>
<tr><td><br></td><td>Revisa si la cantidad requerida ($40) está disponible</td></tr>
<tr><td><br></td><td>Ajusta el saldo ($60)</td></tr>
<tr><td><br></td><td>Reparte el dinero</td></tr>
<tr><td>Revisa si la cantidad requerida ($20) está disponible</td><td><br></td></tr>
<tr><td>Ajusta el saldo ($80)</td><td><br></td></tr>
<tr><td>Reparte el dinero</td><td><br></td></tr>
</table>
:::

Debido a que el cajero automático 2 cambió el saldo de la cuenta después de que el cajero automático 1 buscó el saldo, el cajero automático 1 no sabía que el saldo había sido cambiado. La cuenta bancaria terminó con un saldo de 80 dólares, aunque empezó con 100 dólares y se retiró un total de 60 dólares.
::::
:::::

Por estas y otras razones, un programa paralelo es más difícil de escribir y depurar que un programa secuencial.

:::{for-you-to-do}
5. {ap-standard}`CSN-2.B`

   ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Identifica algunos beneficios y desafíos potenciales de la computación paralela y distribuida. ![Escribe tus pensamientos](../../../../img/icons/write-out-thoughts.es.png)
:::

:::::{if-time}
6. {anchor}`self-check-3`

   ::::{self-check}
   ¿Cuál es la *aceleración* para esta solución paralela en comparación con la solución secuencial?

   - Solución secuencial: ![esperar (6), esperar (4), esperar (8)](../../../../img/5-algorithms/quizlet-sequential.es.png)
   - Solución paralela: ![enviar mensaje (ir) y esperar, esperar (6) segs](../../../../img/5-algorithms/quizlet-parallel-1.es.png) ![cuando me llegue (ir): esperar (4) segs](../../../../img/5-algorithms/quizlet-parallel-2.es.png) ![cuando me llegue (ir): esperar (8) segs](../../../../img/5-algorithms/quizlet-parallel-3.es.png)

   :::{choice} $\frac{18}{14}$
   :correct:

   ¡Correcto!
   :::

   :::{choice} $\frac{14}{18}$
   La aceleración se calcula dividiendo el tiempo secuencial por el tiempo paralelo.
   :::

   :::{choice} $\frac{18}{6}$
   `Transmitir y esperar` espera hasta que todas las tareas que comenzó han terminado.
   :::

   :::{choice} $\frac{18}{8}$
   El tiempo paralelo más largo sí importa, pero no es lo único que contribuye al tiempo paralelo total.
   :::
   ::::
:::::
