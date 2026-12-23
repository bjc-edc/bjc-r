# Unidad 1 Preguntas de autocomprobacion

## Laboratorio 2: Conversaciones

::::{self-check}
:standard: "AAP-2.D"

:::{div}
:class: additional-info

de [**laboratorio 2, página 3**](2-gossip-and-greet/3-customizing.md#self-check-1)
:::

¿Cuál o cuáles de las siguientes cadenas representa un posible resultado de ejecutar el código `chisme`?

```{image} ../../../img/1-introduction/gossip-definition.es.png
:alt: "chisme: (reportar (unir (quién) ( ) (hace) ( ) (quién)))"
:class: indent
```

:::{endnote}
Toma como referencia las siguientes definiciones:

```{image} ../../../img/1-introduction/who-block-definition.es.png
:alt: "quién definición del bloque reportar: reportar (elemento (aleatorio) de lista (Señora) (Sra. C) (mi gato) (Hannah) (Jake)))"
:class: indent
```

```{image} ../../../img/1-introduction/does-what-block-definition.es.png
:alt: "hace definición del bloque reportar: reportar (elemento (aleatorio) de lista (lista (escuchó) (ama) (escapó) (ayudó) (está en una banda con)))"
:class: indent
```
:::

:::{choice} Señora y Sra. C ayudaron.
Es correcto que existen dos personas (dos "quién") y únicamente una acción (un "qué hace"), pero no se encuentran en el orden correcto. Ten en cuenta también que la palabra "y" no aparece en ningún lugar en el programa.
:::

:::{choice} Señora se alejó de mi gato.
:correct:

¡Respuesta correcta! La respuesta sigue el patrón: "quién" "qué hace" "quién".
:::

:::{choice} Hannah escuchó a Hannah.
:correct:

¡Respuesta correcta! La respuesta sigue el patrón: "quién "qué hace" "quién".
:::

:::{choice} Jake ayudó.
La cadena no contiene la segunda sub-cadena generada por "quién".
:::
::::

::::{self-check}
:standard: "AAP-3.E"

:::{div}
:class: additional-info

de [**laboratorio 2, página 5**](2-gossip-and-greet/5-if-else.md#self-check-1)
:::

```{image} ../../../img/1-introduction/more-complicated-who-script.es.png
:alt: "más complicado quién { si (número al azar entre (1) y (4)) = (3) { reportar (unir (quién) (', quién') (hacer) ( ) (quién) (,)) } sino { reportar (quién) } }"
:class: imageRight
```

Aproximadamente, ¿con qué frecuencia el código `más complicado quién` elegirá la respuesta más complicada?

:::{choice} La mitad de las veces
En el caso que un número sea elegido al azar entre 1, 2, 3, y 4, ¿Con qué frecuencia elegirá el número 3?
:::

:::{choice} Una tercera parte de las veces
En el caso que un número sea elegido al azar entre 1, 2, 3, y 4, ¿Con qué frecuencia elegirá el número 3?
:::

:::{choice} Una cuarta parte de las veces
:correct:

¡Correcto!
:::

:::{choice} Tres cuartas partes de las veces
En el caso que un número sea elegido al azar entre 1, 2, 3, y 4, ¿Con qué frecuencia elegirá el número 3?
:::
::::

::::{self-check}
:standard: "AAP-3.E"

:::{div}
:class: additional-info

de [**laboratorio 2, página 5**](2-gossip-and-greet/5-if-else.md#self-check-2)
:::

```{image} ../../../img/1-introduction/more-complicated-who-script.es.png
:alt: "más complicado quién { si (número al azar entre (1) y (4)) = (3) { reportar (unir (quién) (', quién') (hacer) ( ) (quién) (,)) } sino { reportar (quién) } }"
:class: imageRight
```

Aquí se presenta la secuencia de comandos dentro de `más complicado quién`. ¿Qué cambio a esta secuencia puede hacer que la frase más complicada aparezca más a menudo?

:::{choice} Cambiar el 4 a 5.
En este caso la tercera opción será elegida de forma aleatoria una de cada cinco veces en lugar de cuatro y la frase complicada aparecerá con menor frecuencia.
:::

:::{choice} Cambiar el 4 a 3.
:correct:

¡Correcto! En este caso la tercera opción se eligirá una de cada tres veces y la frase complicada aparecerá con mayor frecuencia.
:::

:::{choice} Cambiar el 3 a 1.
1 es una opción tan aleatoria como 3, uno de cada cuatro veces y la frase complicada aparecerá con la misma frecuencia que antes.
:::

:::{choice} Cambiar el 3 a 5.
El número elegido nunca podría ser 5, por lo que nunca aparecerá una frase complicada.
:::
::::

:::::{self-check}
:standard: "AAP-3.E"

:::{div}
:class: additional-info

de [**laboratorio 2, página 5**](2-gossip-and-greet/5-if-else.md#self-check-3)
:::

::::{sidenote}
:::{dropdown} Haz clic para refrescar los conceptos de números pares e impares.
Un número **par** es un entero que es divisible entre 2 (tales como 2, 14, 0, -4, -6, -28, y -176).

En contraste, un número **impar** es un número que *no* es divisible entre 2 (tales como 1, 3, 9, 17, -5, -33, y -221).
:::
::::

¿Qué expresión va a devolver un número aleatorio *par* entre 1 y 10?

:::{choice} `RANDOM(2, 10)`
La expresión `RANDOM(2, 10)` devuelve 2, 3, 4, 5, 6, 7, 8, 9 o 10.
:::

:::{choice} `2 * RANDOM(1, 5)`
:correct:

¡Correcto! `RANDOM(1, 5)` devuelve 1, 2, 3, 4 o 5, y por lo tanto `2 * RANDOM(1, 5)` devuelve los valores 2, 4, 6, 8 o 10.
:::

:::{choice} `RANDOM(1, 10) / 2`
`RANDOM(1, 10)` devuelve 1, 2, 3, 4, 5, 6, 7, 8, 9 o 10, y por lo tanto `RANDOM(1, 10) / 2` devuelve ½, 1, 1&nbsp;½, 2, 2&nbsp;½, 3, 3&nbsp;½, 4, 4&nbsp;½, 5.
:::

:::{choice} `RANDOM(1, 5)`
`RANDOM(1, 5)` devuelve 1, 2, 3, 4 o 5.
:::
:::::

::::{self-check}
:standard: "AAP-3.E"

:::{div}
:class: additional-info

de [**laboratorio 2, página 5**](2-gossip-and-greet/5-if-else.md#self-check-4)
:::

¿Cuál de las siguientes expresiones simula el resultado de lanzar dos dados?

:::{choice} `RANDOM(1, 6) + RANDOM(1, 6)`
:correct:

¡Correcto! `RANDOM(1, 6)` devuelve un número entre 1, 2, 3, 4, 5 o 6 con una probabilidad similar, simulando el lanzamiento de un dado. La suma de las dos expresiones representa claramente el lanzamiento de dos dados. `RANDOM(1, 6) + RANDOM(1, 6)` devuelve 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 o 12 con la misma probabilidad de dos datos.
:::

:::{choice} `2 * RANDOM(1, 6)`
Vas por el buen camino usando `RANDOM(1, 6)` tendremos el resultado equivalente al lanzamiento de un dado. Sin embargo, esta expresión no lanza dos dados, representa el equivalente a lanzar un dado y duplicar el resultado. Por lo tanto `2 * RANDOM(1, 6)` devuelve únicamente los valores 2, 4, 6, 8, 10 o 12.
:::

:::{choice} `RANDOM(2, 12)`
`RANDOM(2, 12)` devuelve 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, o 12 con la misma probabilidad por lo que no genera el resultado deseado.
:::

:::{choice} `RANDOM(1, 12)`
¿Es posible obtener el resultado 1, lanzando dos dados?
:::
::::

## Laboratorio 3: Arte moderno con polígonos

::::{self-check}
:standard: "AAP-2.A.1"

:::{div}
:class: additional-info

de [**laboratorio 3, página 1**](3-drawing/1-exploring-motion.md#self-check-1)
:::

¿Cuáles de los siguientes son ejemplos de algoritmos?

:::{choice} Código de Snap! que suma dos números.
Este es un ejemplo de un algoritmo, pero no es el único en esta lista.
:::

:::{choice} Direcciones para ir de un punto a otro en un mapa.
Este es un ejemplo de un algoritmo, pero no es el único en esta lista.
:::

:::{choice} Una secuencia de diferentes movimientos que haces en un videojuego.
Este es un ejemplo de un algoritmo, pero no es el único en esta lista.
:::

:::{choice} Una receta para hornear un pastel con medidas e instrucciones precisas.
Este es un ejemplo de un algoritmo, pero no es el único en esta lista.
:::

:::{choice} Todo lo anterior.
:correct:

¡Correcto! Todos estos son algoritmos, o secuencias de pasos.
:::
::::

:::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 3, página 2**](3-drawing/2-exploring-snap-drawing-motion.md#self-check-1)
:::

¿Qué forma dibujaría el siguiente guion?

```{image} ../../../img/1-introduction/pentagon-draw-script.es.png
:alt: "borrar; bajar lápiz; repetir (5) {avanzar (100) pasos; girar (360-divido-por-5) grados}"
:class: indent
```

::::{choice}
:correct:

```{image} ../../../img/1-introduction/pentagon-with-sprite.png
:alt: "pentagon"
:class: noshadow
```

:::{feedback}
¡Correcto! Los ángulos de giro, el número de pasos y el número de giros necesarios para hacer esta forma coinciden con el guion.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/five-branch-asterisk.png
:alt: "asterisk with five branches"
:class: noshadow
```

:::{feedback}
Esta forma requiere que el sprite se mueva hacia atrás además de moverse hacia adelante.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/five-sides-not-closed.png
:alt: "figure with five sides, but not a closed polygon"
:class: noshadow
```

:::{feedback}
Los ángulos de giro necesarios para hacer esta forma no coinciden con el guion.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/circle-with-sprite.png
:alt: "circle"
:class: noshadow
```

:::{feedback}
El número de giros, los ángulos de giro y el número de pasos necesarios para hacer esta forma no coinciden con el guion.
:::
::::
:::::

::::{self-check}
:standard: "CRD-2.G.2"

:::{div}
:class: additional-info

de [**laboratorio 3, página 3**](3-drawing/3-blocks-with-inputs.md#self-check-1)
:::

Compara y contrasta los dos guiones mostrados aquí.

```{image} ../../../img/1-introduction/1-3-3-compare-script-1.es.png
:alt: "bajar lápiz; repetir (5) {avanzar (5) steps; girar (15) grados}"
:class: indent
```

![bajar lápiz (con comentario: establecer el color del lápiz a verde); repetir (5) {avanzar (5) steps; girar (15) grados}](../../../img/1-introduction/1-3-3-compare-script-2.es.png)

:::{choice} Ambos guiones son exactamente iguales.
:correct:

Correcto! Uno de los guiones tiene un comentario, pero no cambia cómo se ejecuta el programa.
:::

:::{choice} Uno de los guiones tiene un comentario, pero no cambia cómo se ejecuta el programa.
:correct:

Correcto! Agregar un comentario no cambia el guion.
:::

:::{choice} En uno de los guiones, el color del lápiz será verde.
Agregar un comentario no cambiará el guion.
:::

:::{choice} El guion con el comentario no se ejecutará.
Un guion se ejecutará exactamente de la misma manera con o sin un comentario.
:::
::::

::::{self-check}
:standard: "AAP-3.B.4"

:::{div}
:class: additional-info

de [**laboratorio 3, página 4**](3-drawing/4-modify-your-pinwheel.md#self-check-1)
:::

Si estuvieras tratando de hacer la imagen de abajo, ¿qué describe correctamente la elección de usar o no un procedimiento para dibujar los molinetes?

```{image} ../../../img/1-introduction/assorted-pinwheels.png
:alt: "assortment of pinwheels"
:class: indent
```

:::{choice} No se deben usar procedimientos en este caso porque los molinetes son demasiado diferentes entre sí.
Los procedimientos pueden manejar variaciones usando parámetros.
:::

:::{choice} Los procedimientos mejoran la eficiencia de dibujar molinetes, resultando en un dibujo más rápido de la imagen en la pantalla.
Aunque los procedimientos pueden mejorar la eficiencia, no cambiarán el tiempo de dibujo para este proyecto.
:::

:::{choice} Los procedimientos permiten la colocación aleatoria de molinetes, agregando variación artística a la imagen.
Usar un procedimiento no cambia si los nuevos molinetes pueden colocarse aleatoriamente o no.
:::

:::{choice} Los procedimientos facilitan la reutilización del código, permitiendo la fácil replicación de diseños de molinetes con diferentes parámetros de entrada.
:correct:

Correcto! Usar procedimientos promueve la reutilización del código y la adaptabilidad para diferentes diseños de molinetes.
:::
::::

::::{self-check}
:standard: "AAP-3.B.5"

:::{div}
:class: additional-info

de [**laboratorio 3, página 5**](3-drawing/5-remix-your-pinwheel.md#self-check-1)
:::

¿Qué afirmación ilustra mejor la importancia de usar parámetros en los procedimientos de programación (como {var}`número de ramas` en el código `molinete`)?

:::{choice} Los parámetros restringen la flexibilidad de los procedimientos, haciéndolos aplicables solo a valores de entrada específicos.
Los parámetros aumentan la flexibilidad al permitir diferentes valores de entrada.
:::

:::{choice} Los parámetros hacen que los procedimientos sean más difíciles de entender para los principiantes y deben evitarse siempre que sea posible.
Los parámetros pueden mejorar la comprensión al hacer que los procedimientos sean adaptables.
:::

:::{choice} Los parámetros permiten que los procedimientos se generalicen, permitiendo que se reutilicen con varios valores de entrada (argumentos).
:correct:

Correcto! Los parámetros generalizan los procedimientos, permitiendo la reutilización con diferentes entradas.
:::

:::{choice} Parameters can be omitted without affecting the functionality of a procedure.
Los parámetros pueden omitirse sin afectar la funcionalidad de un procedimiento.
:::
::::

:::::{self-check}
:standard: "AAP-2.J.1"

:::{div}
:class: additional-info

de [**laboratorio 3, página 6**](3-drawing/6-the-for-block.md#self-check-1)
:::

Dado el código del programa a continuación, ¿cuál será la salida?

```{image} ../../../img/1-introduction/1-3-6-mystery-for-loop.es.png
:alt: "para (i)=(1) hasta (4) {repetir (4) {avanzar ((i)*(20)) pasos; girar (90) grados}}"
:class: indent
```

::::{choice}
```{image} ../../../img/1-introduction/1-3-6-three-nested-squares.png
:alt: "three nested squares"
:class: noshadow
```

:::{feedback}
El patrón no se repite el número correcto de veces.
:::
::::

::::{choice}
:correct:

```{image} ../../../img/1-introduction/1-3-6-four-nested-squares.png
:alt: "four nested squares"
:class: noshadow
```

:::{feedback}
Correcto! La forma muestra correctamente pasos crecientes con cuatro iteraciones y giros adecuados.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/1-3-6-spiral-of-nested-squares.png
:alt: "three nested squares, growing in a spiral"
:class: noshadow
```

:::{feedback}
El patrón no se repite el número correcto de veces.
:::
::::

::::{choice}
```{image} ../../../img/1-introduction/1-3-6-three-nested-triangles.png
:alt: "three nested triangles"
:class: noshadow
```

:::{feedback}
La forma no muestra el ángulo de giro correcto.
:::
::::
:::::

## Laboratorio 4: Proteger tu privacidad

::::{self-check}
:standard: "IOC-2.A.1"

:::{div}
:class: additional-info

de [**laboratorio 4, página 1**](4-privacy/1-your-image-in-the-cloud.md#self-check-1)
:::

¿Cuál es un efecto potencial de tener tu PII (información de identificación personal) compartida en línea?

:::{choice} Puede limitar la cantidad de anuncios que ves.
Compartir PII no limita los avisos publicitarios.
:::

:::{choice} Puede ser utilizada para robo de identidad, acoso o fraude.
:correct:

¡Correcto! La PII compartida puede ser explotada para robo de identidad, acoso o fraude.
:::

:::{choice} Aumenta la eficiencia de tu navegación de internet.
Compartir PII no mejora la eficiencia de la navegación de internet.
:::

:::{choice} Actualiza tu software automáticamente.
Compartir PII no está relacionado con las actualizaciones de software.
:::
::::

::::{self-check}
:standard: "IOC-2.A.5"

:::{div}
:class: additional-info

de [**laboratorio 4, página 2**](4-privacy/2-examining-privacy.md#self-check-1)
:::

Al vender datos a terceros sin el consentimiento del consumidor, ¿qué está haciendo una empresa de lo siguiente?

:::{choice} Usar indebidamente los datos de los clientes para obtener beneficios de la empresa.
:correct:

¡Correcto! Vender datos sin consentimiento es un uso indebido con fines de lucro.
:::

:::{choice} Usar los datos de los clientes para mejorar la calidad del producto.
Vender datos sin consentimiento no mejora la calidad del producto.
:::

:::{choice} Almacenarlo de forma segura en los sistemas de bases de datos de terceros.
El problema no es el almacenamiento seguro, sino la venta no autorizada.
:::

:::{choice} Colaborar con los clientes para mejorar la protección de datos.
Vender datos sin consentimiento no mejora la protección de datos.
:::
::::

::::{self-check}
:standard: "IOC-2.A.8"

:::{div}
:class: additional-info

de [**laboratorio 4, página 2**](4-privacy/2-examining-privacy.md#self-check-2)
:::

¿Cuál de los siguientes es un ejemplo de cómo la PII y otra información recopilada por un sitio web pueden ser utilizadas para beneficiar al usuario?

:::{div}
:class: list-lower-roman

1. Mejorar la experiencia del usuario.
2. Restringir el acceso a la información según la ubicación geográfica.
3. Proveer servicios personalizados.
:::

:::{choice} i only
Mejorar la experiencia del usuario es un beneficio, pero no es el único.
:::

:::{choice} ii only
Restringir el acceso no beneficia directamente al usuario.
:::

:::{choice} i and ii
Restringir el acceso no beneficia directamente al usuario.
:::

:::{choice} i and iii
:correct:

¡Correcto! Mejorar la experiencia del usuario y proveer servicios personalizados son ambos beneficios.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 4, página 3**](4-privacy/3-tanya-rider.md#self-check-1)
:::

¿Por qué hubo un retraso en el uso de registros de teléfonos celulares para localizar a la persona perdida, Tanya Rider?

:::{choice} La tecnología para rastrear registros de teléfonos celulares aún no estaba disponible.
Por favor, revisa las páginas 1 y 2 de la historia en *Blown to Bits*.
:::

:::{choice} Hubo un problema legal y de privacidad con respecto al acceso a sus registros de teléfonos celulares.
:correct:

¡Correcto! El acceso a los datos de ubicación no se proporcionó debido a problemas legales y de privacidad.
:::

:::{choice} Los registros de teléfonos celulares fueron borrados accidentalmente.
Por favor, revisa las páginas 1 y 2 de la historia en *Blown to Bits*.
:::

:::{choice} La policía no consideró los registros de teléfonos celulares como una fuente confiable.
Por favor, revisa las páginas 1 y 2 de la historia en *Blown to Bits*.
:::
::::

::::{self-check}
:standard: "IOC-1.F.11"

:::{div}
:class: additional-info

de [**laboratorio 4, página 4**](4-privacy/4-privacy-affected.md#self-check-1)
:::

¿Cuál es la razón principal por la que la tecnología de reconocimiento facial se considera controvertida?

:::{choice} Porque es menos precisa que los métodos tradicionales de identificación.
La tecnología de reconocimiento facial puede ser muy certero.
:::

:::{choice} Debido a su potencial de uso indebido en la vigilancia y violaciones de privacidad.
:correct:

¡Correcto! La principal controversia es su potencial de uso indebido y violaciones de privacidad. Las innovaciones informáticas pueden plantear preocupaciones legales y éticas como estas.
:::

:::{choice} Porque requiere un alto poder computacional.
Aunque puede requerir poder computacional, esta no es la principal controversia.
:::

:::{choice} Solo está disponible para dispositivos de alta gama.
Aunque el acceso a la tecnología plantea algunas preocupaciones éticas, la disponibilidad no es la principal preocupación con la tecnología de reconocimiento facial.
:::
::::

::::{self-check}
:standard: "IOC-2.A.3"

:::{div}
:class: additional-info

de [**laboratorio 4, página 4**](4-privacy/4-privacy-affected.md#self-check-2)
:::

¿Qué tipo de datos pueden recopilar los sitios web sobre sus visitantes sin su conocimiento?

:::{choice} Solo el nombre y la dirección de correo electrónico del visitante.
Los sitios web generalmente no pueden recopilar el nombre y la dirección de correo electrónico de alguien sin su conocimiento.
:::

:::{choice} Datos relacionados con la salud física del visitante.
Los datos relacionados con la salud física generalmente no son recopilados por sitios web generales sin el conocimiento de la persona.
:::

:::{choice} Solo la información de la tarjeta de crédito del visitante.
Los sitios web generalmente no pueden recopilar la información de la tarjeta de crédito de alguien sin su conocimiento.
:::

:::{choice} Información como el historial de navegación, preferencias y detalles de inicio de sesión.
:correct:

¡Correcto! Los sitios web recopilan varios datos como el historial de navegación, preferencias y detalles de inicio de sesión sin el conocimiento de los visitantes.
:::
::::

## Laboratorio 5: Seguir un objeto

::::{self-check}
:standard: "AAP-2.K.4"

:::{div}
:class: additional-info

de [**laboratorio 5, página 2**](5-follow-the-leader/2-sprite-interaction.md#self-check-1)
:::

Cuando se ejecuta el código de abajo, ¿cuál describe correctamente cuántas veces el sprite se mueve 10 pasos y por qué?

```{image} ../../../img/1-introduction/1-5-2-less-than.es.png
:alt: "apuntar en dirección (90); ir A x:(0) y:(0); repetir hasta ((posición x)<(0)) {avanzar (10) pasos}"
:class: indent
```

:::{choice} 0 veces
El sprite se mueve porque la posición inicial en x no es menos que cero.
:::

:::{choice} 1 vez
El sprite se mueve más de una vez porque la posición x siempre será mas que cero.
:::

:::{choice} 10 veces
El sprite se mueve más de 10 veces porque la posición x siempre será mas que cero.
:::

:::{choice} Para siempre
:correct:

¡Correcto! La posición x nunca será menos que cero, por lo que el sprite continuará moviéndose en incrementos de 10 pasos.
:::
::::

::::{self-check}
:standard: "AAP-2.K.5"

:::{div}
:class: additional-info

de [**laboratorio 5, página 2**](5-follow-the-leader/2-sprite-interaction.md#self-check-2)
:::

Cuando se ejecuta el código a continuación, ¿cuántas veces se mueve el sprite 10 pasos?

```{image} ../../../img/1-introduction/1-5-2-greater-than.es.png
:alt: "apuntar en dirección (90); ir A x:(100) y:(0); repetir hasta ((posición x)>(0)) {avanzar (10) pasos}"
:class: indent
```

:::{choice} 0 veces
:correct:

¡Correcto! El sprite comienza en una posición x mayor que cero, por lo que el sprite no se moverá en absoluto.
:::

:::{choice} 1 vez
El sprite no se mueve porque comienza en una posición x mas que cero.
:::

:::{choice} 10 veces
El sprite no se mueve porque comienza en una posición x mas que cero.
:::

:::{choice} Para siempre
El sprite no se mueve porque comienza en una posición x mas que cero.
:::
::::
