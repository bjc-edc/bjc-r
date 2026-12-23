# Combinar condicionales

:::{learn}
**En esta página**, aprenderás sobre declaraciones condicionales anidadas.
:::

:::{for-you-to-do}
1. {ap-standard}`AAP-2.E part b, AAP-2.L, AAP-2.L.1, AAP-2.L.3, AAP-2.L.4, AAP-2.L.5`

   ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) Aquí hay cuatro formas posibles de definir `≥`. Reflexiona sobre las ventajas que tiene cada estilo:

   1. ¿Funcionan todos correctamente?
   2. ¿Cuáles parecen elegantes porque son cortos?
   3. ¿Cuáles parecen elegantes porque son claros?
   4. ¿Cuáles parecen elegantes porque los pasos son simples?
   5. ¿Cuál se acerca más a lo que piensas sobre ≥ en la clase de matemáticas?
   6. ¿Cuál se te hace a *más claro* de entender?

   ```{image} ../../../../img/2-complexity/ge-ifelseelse.es.png
   :alt: "a ≥ b {si (a > b) {reporta verdadero} sino {si (a = b) {reporta verdadero} sino {reporta falso}}}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/ge-ifelse.es.png
   :alt: "a ≥ b {si (a > b) {reporta verdadero} sino {reporta (a = b)}}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/ge-notless.es.png
   :alt: "a ≥ b {reporta (no (a < b))}"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/ge-or.es.png
   :alt: "a ≥ b {reporta ((a > b) o (a = b))}"
   :class: indent
   ```
:::

{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Condicional anidada**

{ap-standard}`AAP-2.I.1`

Una **sentencia condicional anidada** (*nested conditional statement*) es una sentencia `si` o `si / sino` dentro de otra sentencia `si / sino`.
:::

Revisa los dos primeros ejemplos del problema anterior. Dado que la expresión de predicado {var}`a` `=` {var}`b` reportará verdadero cuando son iguales y falso de lo contrario, no es necesario usar la declaración condicional anidada en el primer ejemplo, y el segundo ejemplo que usa el predicado dentro de la parte `sino` es suficiente. A veces, sin embargo (especialmente cuando no estás construyendo un predicado), puede ser útil usar declaraciones condicionales anidadas.

:::::{for-you-to-do}
2. {ap-standard}`AAP-2.I parte b`

   ```{image} ../../../../img/icons/talk-with-your-partner.es.png
   :alt: "Habla con tu compañero"
   :class: imageRight
   ```

   Describe lo que hará este segmento de código.

   ```{image} ../../../../img/2-complexity/is-today-tuesday.es.png
   :alt: "pregunta (¿Es hoy martes?) y esperar si (respuesta = 'sí') { decir (Mary Chung está cerrado hoy.) } sino { si (respuesta = 'no') { decir (Mary Chung está abierto hoy.) } sino { decir (Por favor responde sí o no.) } }"
   :class: indent
   ```

3. {ap-standard}`AAP-2.I parte a`

   Revisa tu código para escribir en el escenario en tres colores. Si aún no tienes una declaración condicional anidada, copia el código y crea una nueva versión que sí la tenga.

4. {anchor}`self-check-1`

   ::::{self-check}
   :standard: "AAP-2.I.4.B"

   Estás trabajando en una aplicación meteorológica que categoriza las condiciones exteriores según la temperatura (en grados Fahrenheit) y la humedad (como porcentaje). El siguiente código se utiliza para determinar si es "Caluroso y húmedo", "Caluroso y seco", "Frío y húmedo" o "Frío y seco".

   ```{image} ../../../../img/2-complexity/2-3-3-temperature-es.png
   :alt: "si (temperatura > 70) { si (humedad > 50) {fijar resultado a Caluroso y húmedo} sino {fijar resultado a Caluroso y seco}} sino { si (humedad > 50) {fijar resultado a Frío y húmedo} else {fijar resultado a Frío y seco}}"
   :class: indent
   ```

   Supongamos que los sensores de tu aplicación detectan una temperatura de 60°F y una humedad del 40%. ¿Cuál será el resultado del programa?

   :::{choice} Caluroso y húmedo
   La temperatura de 60°F no satisface la condición de temperatura > 70.
   :::

   :::{choice} Caluroso y seco
   La temperatura de 60°F no satisface la condición de temperatura > 70.
   :::

   :::{choice} Frío y húmedo
   La temperatura ≤ 70 pero la humedad es del 40%, lo que no satisface la condición de humedad > 50.
   :::

   :::{choice} Frío y seco
   :correct:

   ¡Correcto! La temperatura es ≤ 70 y la humedad es ≤ 50.
   :::
   ::::
:::::
