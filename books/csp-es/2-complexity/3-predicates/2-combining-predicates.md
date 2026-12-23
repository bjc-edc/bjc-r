# Combinar predicados

:::{learn}
**En esta página**, combinarás predicados usando funciones booleanas para escribir en el escenario en tres colores.
:::

## Funciones booleanas

En el nivel más bajo, los circuitos de la computadora están hechos de cables, y cada cable está encendido o apagado. Entonces, las únicas operaciones que se pueden realizar en ese nivel más bajo son aquellas que *opera en valores de un solo bit* (solo unos y ceros, es decir, solo encendidos y apagados). Estas son llamadas *funciones lógicas (o booleanas)*. (Son predicados, porque su rango es booleano, pero estos son especiales porque su *dominio* también es booleano.) Hay tres funciones booleanas en la paleta Operadores:

```{image} ../../../../img/prog/Booleans.es.png
:alt: "bloques y, o, no"
:class: indent
```

{ap-standard}`AAP-2.F.5, AAP-2.F.1`

Ten en cuenta que tanto los bloques como las ranuras de entrada en los bloques son hexagonales. Las funciones booleanas toman valores booleanos (`Verdadero` o `Falso`) como entradas y reportan un nuevo valor booleano como salida. Cuando usas funciones booleanas en un programa, las entradas serán, normalmente, expresiones como ![variable = 3](../../../../img/2-complexity/var=3.png).

::::{for-you-to-do}
1. Experimenta con diferentes valores de entrada en los tres bloques y toma notas sobre los resultados que te dan.

   :::{endnote}
   En lugar de arrastrar un bloque `verdadero` o `falso` a la ranura de entrada de los bloques `y`, `o`, o `no`, puedes hacerle clic en la ranura de entrada vacía para controlar el interruptor de `verdarero`/`falso`: ![(verdadero) y (falso)](../../../../img/2-complexity/true-and-false.es.png)
   :::
::::

Los bloques `y` y `no` funcionan exactamente de la manera que esperarías de los significados de esas palabras en español:

- {ap-standard}`AAP-2.F.3`

  ![(verdader) y (verdadero)](../../../../img/2-complexity/true-and-true.es.png) reporta `verdadero`, y cualquier otra combinación de informes de entradas diría `falso`.

- {ap-standard}`AAP-2.F.2`

  ![no ()](../../../../img/blocks/not.es.png)reporta lo contrario de cualquier valor de entrada que utilice.

{ap-standard}`AAP-2.F.4`

Pero `o` es un poco diferente en informática. En español, la palabra "o" tiene dos significados diferentes:

- **Cualquiera, pero no los dos:** como "Veamos si mañana llueve o hace sol". En informática, esto se llama *o exclusivo* porque una opción excluye a la otra.
- **Cualquiera o los dos:** como "Pregúntale a tu maestro si tienes alguna pregunta o si necesitas ayuda". Esto se llama *o inclusivo* porque es posible incluir las dos opciones.

:::{for-you-to-do}
2. Experimenta. ¿El bloque ![() o ()](../../../../img/blocks/or.es.png) implementa un `o` *exclusivo* o *inclusivo*?
:::

{anchor}`exam-1`

::::{ap-exam}
:size: full

{ap-standard}`AAP-2.F.1`

:::{div}
:class: pseudop

Los bloques ![() y ()](../../../../img/blocks/and-full-size.es.png), ![() o ()](../../../../img/blocks/or.es.png), y ![no ()](../../../../img/blocks/not.es.png) aparecerán en inglés como `AND`, `OR` y `NOT` y funcionarán exactamente de la misma manera que lo hacen en Snap!.
:::
::::

:::::{for-you-to-do}
3. Crea los bloques ![less than or equal](../../../../img/blocks/less-than-or-equal.png), ![mayor o igual a](../../../../img/blocks/greater-than-or-equal.png) y ![() distinto a ()](../../../../img/2-complexity/not-equal.png). (Puedes copiar los caracteres ≤, ≥ y ≠ de esta página y pegarlos en la ventana de Snap! llamada Crear bloque).

4. Vas a crear un predicado que indica si una entrada está entre otras dos entradas y pruébelo con varios casos diferentes.

   :::{sidenote}
   Puedes decidir si `entre` incluirá los números de las dos entradas o no.
   :::

   ```{image} ../../../../img/2-complexity/number-between-two-others(with-result-false).es.png
   :alt: "¿El número (3.8) está entre (3.9) y (4.7) ? reporta falso"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/word-between-two-others(with-result-true).es.png
   :alt: "¿ (manzana) está entre (mango) y (martes) ? reporta verdadero"
   :class: indent
   ```

   :::{div}
   :class: narrower

   **Hacer un predicado**

   - Elige el *predicado* con la forma hexagonal.

     ```{image} ../../../../img/2-complexity/make-predicate.es.png
     :alt: "Crea un bloque de diálogo que destaque el botón Predicado"
     :class: indent
     ```

   - Debes usar el bloque <img src="../../../../img/blocks/report.es.png" alt="reportar()" class="nopadtb"> para reportar el resultado de los reporteros (incluyendo predicados).
   :::

5. Usa `entre` para crear un guion que te permita escribir en el escenario en tres colores (dependiendo de la altura del escenario), usando el ratón.

   ::::{endnote}
   :::{dropdown} Haz clic para ver un ejemplo de escritura en el escenario en tres colores.
   ```{image} ../../../../img/2-complexity/U2ImageVideoAddendum_img/tri-color-bjc.gif
   :alt: "utilizar el ratón para escribir en tres colores en el escenario"
   :class: indent
   ```
   :::
   ::::

6. {ap-standard}`AAP-2.E parte b`

   {anchor}`self-check-1`

   ::::{self-check}
   No hay un bloque ≤ incorporado en Snap!. Supongamos que quisiéramos construir uno. ¿Cuáles ***dos*** de las siguientes expresiones booleanas son equivalentes a la expresión ![núm menor o igual a predicado 23](../../../../img/2-complexity/num-le-23.es.png)?

   :::{choice} ![(num < 23) y (num = 23)](../../../../img/2-complexity/num-le-23-opt-1.es.png)
   ¿Puede {var}`num` ser menor que 23 e igual a 23 al mismo tiempo?
   :::

   :::{choice} ![(núm < 23) o (núm = 23)](../../../../img/2-complexity/num-le-23-opt-2.es.png)
   :correct:

   ¡Correcto! Esta imagen muestra una expresión que reportará `verdadero` si {var}`núm` es menor o igual a 23.
   :::

   :::{choice} ![no (núm > 23)](../../../../img/2-complexity/num-le-23-opt-3.es.png)
   :correct:

   ¡Correcto! Si {var}`núm` **no** es mayor que 23, entonces es menor que 23 o igual a 23.
   :::

   :::{choice} ![no (núm > 22)](../../../../img/2-complexity/num-le-23-opt-4.es.png)
   Imagina que el valor de {var}`núm` es 22.5. ¿Esta expresión y la expresión dada en la pregunta reportarán la misma respuesta?
   :::
   ::::

7. {ap-standard}`AAP-2.F parte b`

   {anchor}`self-check-2`

   ::::{self-check}
   ¿Cuál de las siguientes expresiones reportará `verdadero`?

   :::{div}
   :class: list-upper-roman

   1. ![(T y F) y (no (T y F))](../../../../img/6-computers/boolean-quiz-a.es.png)
   2. ![(no (T o F)) o (T o F)](../../../../img/6-computers/boolean-quiz-b.es.png)
   :::

   :::{choice} Solamente I
   :::

   :::{choice} Solamente II
   :correct:
   :::

   :::{choice} I y II
   :::

   :::{choice} Ni I ni II
   :::
   ::::
:::::

:::::::{take-it-further}
::::::{div}
:class: list-upper-alpha

1. Debido a que solo hay dos valores booleanos (`verdadero` y `falso`), solo hay cuatro combinaciones de entradas para un operador booleano de dos entradas. Aquí están las cuatro combinaciones que se muestran con el operador`o`:

   ```{image} ../../../../img/2-complexity/or-t-t.es.png
   :alt: "o (verdadero) (verdadero)"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/or-t-f.es.png
   :alt: "o (verdarero) (falso)"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/or-f-t.es.png
   :alt: "o (falso) (verdarero)"
   :class: indent
   ```

   ```{image} ../../../../img/2-complexity/or-f-f.es.png
   :alt: "o (falso) (falso)"
   :class: indent
   ```

   :::::{div}
   :class: list-lower-roman

   1. Con `o`, las cuatro combinaciones reportan `verdadero`, `verdadero`, `falso` y `falso`, en ese orden. (Comprueba por ti mismo que eso sea cierto.) De esta forma, puedes representar la función `o` como VVVF (usando V y F como abreviaturas de `verdadero` y `falso`). ¿Cuáles son las cuatro letras para la función `y`? (Utiliza el mismo orden de las entradas: VV, VF, FV, y FF como se muestra arriba con `o`.)

   2. Inventa otra combinación de cuatro letras (como VFVF) y construye una función de predicado con ese comportamiento. Describe cómo se comporta la función.

      ::::{endnote}
      :::{dropdown} Haz clic para ver un ejemplo que muestra y describe el comportamiento de VFVF.
      ```{image} ../../../../img/2-complexity/TFTF-TT-reporting.es.png
      :alt: "(verdadero) VFVF (verdadero) reporta verdadero"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/TFTF-TF-reporting.es.png
      :alt: "(verdadero) VFVF (falso) reporta verdadero"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/TFTF-FT-reporting.es.png
      :alt: "(falso) VFVF (verdadero) reporta verdadero"
      :class: indent
      ```

      ```{image} ../../../../img/2-complexity/TFTF-FF-reporting.es.png
      :alt: "(falso) VFVF (falso) reporta false"
      :class: indent
      ```

      La función VFVF reporta verdadero siempre que la segunda entrada sea verdadera, sin importar cuál sea la primera entrada. No es una función útil porque podría usar la segunda entrada como predicado en lugar de construir esta función de predicados.
      :::
      ::::

   3. Haz lo mismo con otra combinación de cuatro letras.

   4. ¿Cuántos posibles operadores booleanos de dos entradas hay?

   5. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)Obviamente, VVVF (la función `o`) es útil, pero VVVV no es útil (¿por qué no?). ¿Cuál de los posibles operadores booleanos de dos entradas crees que sería útil? Reflexiona por qué.

   6. ¿Cuántos operadores booleanos de *tres* entradas hay?
   :::::
::::::
:::::::
