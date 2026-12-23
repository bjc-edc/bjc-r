# Laboratorio 1: Lidiar con la complejidad

::::{self-check}
:standard: "AAP-3.B.5"

:::{div}
:class: additional-info

de [**laboratorio 1, página 3**](1-abstraction/3-fractal-art-recursive.md#self-check-1)
:::

Imagina que usas el procedimiento `calcular_área(largo, ancho)` para calcular el área de rectángulos. ¿Qué acción demuestra la ventaja de usar parámetros en este procedimiento?

:::{choice} Puede utilizar el mismo procedimiento con diferentes valores de largo y ancho para calcular el área de varios rectángulos.
:correct:

¡Correcto! Los parámetros permiten reutilizar la función con diferentes entradas.
:::

:::{choice} Los parámetros {var}`largo` y {var}`ancho` ahora se pueden usar como nombres de variables en todas partes de su programa.
Los parámetros son locales al procedimiento. Solo se definen dentro del procedimiento.
:::

:::{choice} Puede permitir que el usuario cambie el nombre de las variables {var}`largo` y {var}`ancho`.
Los nombres de las variables no cambian el funcionamiento del programa.
:::

:::{choice} Puede utilizar los mismos valores de largo y ancho para cada rectángulo en el programa.
Esto contradice el propósito de usar parámetros: no es necesario convertir estos valores en parámetros si los argumentos son siempre los mismos.
:::
::::

::::{self-check}
:standard: "AAP-3.B.1"

:::{div}
:class: additional-info

de [**laboratorio 1, página 4**](1-abstraction/4-brick-wall.md#self-check-1)
:::

Imagina que estás desarrollando un programa que calcula el coste total de un carrito de la compra tras aplicar un descuento e impuestos. Tu equipo ha creado la función que se muestra a continuación, la cual realiza un paso de esta tarea. ¿Cuál de las siguientes opciones demuestra la abstracción procedimental en este escenario?\
`PROCEDURE calcular_impuestos(carro, tasa_impositiva)`

:::{choice} Utilizar la función `calcular_impuestos` sin conocer las operaciones matemáticas específicas dentro de ella.
:correct:

¡Correcto! La abstracción procedimental permite usar una función sin necesidad de comprender su implementación. Solo necesitas saber qué hace, no cómo lo hace.
:::

:::{choice} Leer el código de función para determinar cómo funciona para que puedas escribir tu propia versión.
Usar la versión ya escrita por tu equipo demostraría la abstracción procedimental. Esto significa que puedes usar la función sin saber exactamente cómo funciona internamente.
:::

:::{choice} Declarar las variables `carro` y `tasa_impositiva` fuera de la función y utilizar esas variables al invocar la función.
Una variable es una forma de abstracción que contiene valores, pero la abstracción procedimental se refiere al beneficio del procedimiento en sí.
:::

:::{choice} Este no es un buen ejemplo de abstracción procedimental. Su equipo no debería escribir un procedimiento para realizar solo un paso de la tarea.
Dividir programas más grandes en partes más pequeñas es parte de la abstracción procedimental.
:::
::::

::::{self-check}
:standard: "AAP-1.A.2"

:::{div}
:class: additional-info

de [**laboratorio 1, página 4**](1-abstraction/4-brick-wall.md#self-check-2)
:::

Estás revisando los siguientes dos fragmentos de código escritos por un compañero de clase:

:::{div}
:class: indent

Código 1:

```text
x ← 5
y ← 3
z ← x * y
DISPLAY(z)
```

Código 2:

```text
largo ← 5
ancho ← 3
área ← largo * ancho
DISPLAY(área)
```
:::

¿Cuál afirmación explica mejor por qué es preferible el Código 2?

:::{choice} El código se ejecuta más rápido que el Código 1.
Los nombres de las variables no afectan la velocidad de ejecución.
:::

:::{choice} Utiliza nombres de variables significativos, lo que hace que sea más fácil de entender.
:correct:

¡Correcto! Los nombres descriptivos mejoran la legibilidad y la comprensión.
:::

:::{choice} Utiliza más variables, lo que hace que el programa sea más generalizable.
Ambos códigos utilizan el mismo número de variables.
:::

:::{choice} No hay nada que haga que el Código 2 sea preferible al Código 1.
El código 2 es preferible debido a su mejor legibilidad.
:::
::::

## Laboratorio 2: Lista de contactos

::::{self-check}
:standard: "AAP-1.D.3.C"

:::{div}
:class: additional-info

de [**laboratorio 2, página 1**](2-contact-list/1-build-the-list.md#self-check-1)
:::

¿Por qué se utilizan tipos de datos abstractos (TDA) en programación? Seleccione todas las opciones que correspondan.

:::{choice} Para hacer que el código se ejecute más rápido.
Los tipos de datos abstractos mejoran la organización y la abstracción, no la velocidad.
:::

:::{choice} Ocultar la complejidad y proporcionar una interfaz personalizada para gestionar datos.
:correct:

¡Correcto! Los tipos de datos abstractos simplifican el manejo de datos y pueden ayudar a ocultar detalles de implementación.
:::

:::{choice} Para eliminar la necesidad de declaraciones condicionales.
Los tipos de datos abstractos no eliminan la necesidad de condicionales.
:::

:::{choice} Para eliminar la necesidad de depuración.
Los tipos de datos abstractos no evitan todos los errores.
:::
::::

::::{self-check}
:standard: "CRD-2.C.3.A, CRD-2.D.3.A"

:::{div}
:class: additional-info

de [**laboratorio 2, página 2**](2-contact-list/2-adding-contact.md#self-check-1)
:::

Esta pregunta trata sobre la identificación de entradas y salidas.\
Imagina que estás trabajando en un programa para un termostato inteligente. El termostato utiliza un sensor de temperatura para monitorizar la temperatura ambiente y envía un mensaje al sistema de calefacción para ajustarla. A continuación, se muestra un diagrama de flujo de la lógica del código del programa que controla el termostato.\
![comenzar -> leer temp_actual -> leer temp_deseada -> temp_actual < temp_deseada? {verdadero -> reportar encender el sistema de calefacción} {falso -> reportar apagar el sistema de calefacción}](../../../img/3-lists/3-2-2-flowchart-es.png) Con base en el programa del termostato descrito en el diagrama de flujo, determine si las siguientes afirmaciones son verdaderas o falsas.

1. La temperatura ambiente actual es una entrada para el programa.
2. La temperatura deseada establecida por el usuario es una salida del programa.
3. Un mensaje enviado al sistema de calefacción para encenderlo o apagarlo es una salida del programa.
4. El aumento o disminución de la temperatura ambiente es una salida del programa.

:::{choice} Verdadero, Verdadero, Verdadero, Falso
La temperatura deseada establecida por el usuario es una entrada, no una salida.
:::

:::{choice} Verdadero, Falso, Verdadero, Falso
:correct:

¡Correcto! El programa lee la temperatura actual de un sensor y envía una señal de control al sistema de calefacción.
:::

:::{choice} Verdadero, Falso, Falso, Verdadero
La salida de este programa es el mensaje enviado al sistema de calefacción para encenderlo o apagarlo, no el cambio de temperatura.
:::

:::{choice} Falso, Falso, Verdadero, Falso
Tanto la temperatura ambiente actual como la temperatura deseada son entradas para el programa.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 2, página 5**](2-contact-list/5-mapping-over-list.md#self-check-1)
:::

¿Cuáles de las siguientes afirmaciones son verdaderas acerca de esta lista?

```{image} ../../../img/3-lists/words_numbers.es.png
:alt: "asignar a (números y palabras) el valor {conejo, 5, beneficio, es, 34, papalote, 2, 305, el, 61}"
:class: indent
```

:::{choice} ![mapear (letra (1) de ()) sobre (números y palabras)](../../../img/3-lists/check2mapc1.es.png) reporta la lista {r, 5, b, i, 3, k, 2, 3, t, 6}.
:correct:

Correcto.
:::

:::{choice} ![mapear (elemento (1) de ()) sobre (palabras y números)](../../../img/3-lists/check2mapc2.es.png) reporta la lista {conejo}.
El espacio en blanco en `elemento de` espera una lista como entrada, pero `mapear` coloca un único elemento de {var}`palabras y números,` en ese espacio.
:::

:::{choice} Las dos anteriores.
La lista de entrada ({var}`palabras y números`) contiene cadenas de texto (no listas), por lo que el espacio en blanco en la función de entrada debe esperar una cadena de texto (no una lista).
:::

:::{choice} Ninguna de las anteriores.
`Mapear` realiza la función de entrada sobre cada elemento en la lista de entrada.
:::
::::

:::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 2, página 5**](2-contact-list/5-mapping-over-list.md#self-check-2)
:::

¿Cuáles de las siguientes afirmaciones son verdaderas acerca de esta lista?

```{image} ../../../img/3-lists/check1capitals.es.png
:alt: "asignar a (capitales) el valor {{Augusta, Maine}, {Boise, Idaho}, {Columbia, Carolina del Sur}, {Des Moines, Iowa}}"
:class: indent
```

Elige **todos** los que correspondan.

::::{endnote}
:::{dropdown} ¿Por qué no usar un tipo de datos abstractos?
La lista dentro de una lista que se muestra arriba deja más claro ahora que responde a este elemento de autocomprobación cuál es la estructura, pero tienes razón, en un programa real sería mejor usar un tipo de dato abstracto:

```{image} ../../../img/3-lists/capitals-adt-reporting.es.png
:alt: "estado: (Augusta) capital: (Maine)"
:class: indent
```
:::
::::

:::{choice} ![mapear (elemento (1) de ()) sobre (capitales)](../../../img/3-lists/check2mapc3.es.png) reporta la lista {Augusta, Boise, Columbia, Des Moines}.
:correct:

Correcto.
:::

:::{choice} ![mapear (elemento (1) de ()) sobre (capitales)](../../../img/3-lists/check2mapc3.es.png) reporta la lista {Augusta, Maine}.
No. `Mapear` realiza la función de entrada en *cada elemento de la lista*, no en toda la lista. La expresión `elemento (1) de (capitales)` (sin usar `mapear` en absoluto) reportaría la lista {Augusta, Maine}.
:::

:::{choice} ![mapear (letra (1) de ()) sobre (capitales)](../../../img/3-lists/check2mapc4.es.png) reporta la lista {A, B, C, D}.
No. Puede encontrar la primera letra de una palabra, pero no la primera letra de una lista. La expresión `mapear (letra (1) de (elemento (1) de ( ))) sobre (capitales)` reportaría la lista {A, B, C, D}.
:::

:::{choice} ![mapear (todos menos el primero de ()) sobre (capitales)](../../../img/3-lists/check2mapc5.es.png) reporta la lista {Maine, Idaho, Carolina del Sur, Iowa}.
No. Esta es complicada. Lo que se reporta es en realidad una lista de listas de un elemento: {{Maine}, {Idaho}, {Carolina del Sur}, {Iowa}}. Es posible que desees probarlo en Snap!. La expresión`mapear (elemento (2) de ()) sobre (capitales)` reportaría la lista {Maine, Idaho, Carolina del Sur, Iowa}.
:::

:::{choice} ![mapear (todos menos el primero de ()) sobre (capitales)](../../../img/3-lists/check2mapc5.es.png) reporta la lista {{Boise, Idaho}, {Columbia, Carolina del Sur}, {Des Moines, Iowa}}.
No. `Mapear` realiza la función de entrada en *cada elemento de la lista*, no en toda la lista. La expresión `todas menos la primera de (capitales)` (sin usar `mapear` en absoluto) reportaría la lista de listas {{Boise, Idaho}, {Columbia, South Carolina}, {Des Moines, Iowa}}.
:::
:::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 2, página 5**](2-contact-list/5-mapping-over-list.md#self-check-3)
:::

Considera esta lista de cuadrados:

```{image} ../../../img/3-lists/squares.es.png
:alt: "asignar a (cuadrados) el valor {1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225}"
:class: indent
```

¿Cuál de las siguientes expresiones reportará una lista? Elige todas las que correspondan.

:::{choice} ![mapear (raíz cuadrada de ()) sobre (cuadrados)](../../../img/3-lists/check2squares1c1.es.png)
:correct:

Correcto.
:::

:::{choice} ![mantener los elementos donde (() módulo (2) = 0) de (cuadrados)](../../../img/3-lists/check2squares1c2.es.png)
:correct:

Correcto.
:::

:::{choice} ![combinar los elementos de (cuadrados) con (()+())](../../../img/3-lists/check2squares1c3.es.png)
No, + reporta un número, entonces en este caso `combinar` reportará un número.
:::

:::{choice} ![mantener elementos donde (letra (longitud de ()) de () = 1) de (cuadrados)](../../../img/3-lists/check2squares1c4.es.png)
:correct:

Correcto.
:::

:::{choice} ![combinar los elementos de (cuadrados) con (unir ()())](../../../img/3-lists/check2squares1c6.es.png)
No.Unir (1,4) reportará 14.
:::

:::{choice} ![mapear ((0)-()) sobre (cuadrados)](../../../img/3-lists/check2squares1c7.es.png)
:correct:

Correcto.
:::
::::
