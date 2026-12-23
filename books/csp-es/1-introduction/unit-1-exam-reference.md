# Laboratorio 2: Conversaciones

::::{ap-exam}
de [**laboratorio 2, página 2**](2-gossip-and-greet/2-gossip.md#exam-1)

{ap-standard}`AAP-3.A.6`

:::{div}
:class: pseudop

En el examen AP no hay un bloque exactamente igual a <img src="../../../img/1-introduction/say-gossip.es.png" alt="decir (chisme)" class="nopadtb"> o <img src="../../../img/1-introduction/say-gossip-for-3-secs.es.png" alt="decir (chisme) por (3) segundos" class="nopadtb"> ya que no tienen personajes o globos de conversación. En su lugar, la forma correcta de presentar texto al usuario es utilizar, en inglés, `DISPLAY(chisme())`, en el caso que esté escrito como texto, o de la forma <img src="../../../img/1-introduction/display(gossip).es.png" alt="un rectángulo blanco con dos palabras, la primera es &#x27;DISPLAY&#x27; en mayúsculas y la segunda &#x27;gossip&#x27; en minúsculas" class="nopadtb"> si está representado como un bloque.
:::

No sería necesario que sepas *escribir* código utilizando esta notación en el examen AP. Solo debes ser capaz de *leerlo* para que puedas responder a las preguntas relacionadas con dicha funcionalidad.
::::

::::{ap-exam}
de [**laboratorio 2, página 4**](2-gossip-and-greet/4-making-a-new-block.md#exam-1)

{ap-standard}`AAP-3.A.7, AAP-3.C.2`

- El procedimiento ![doble número { reportar (2 * x (número)) }](../../../img/1-introduction/double-block-definition.es.png) estará escrito de la siguiente forma

  :::{div}
  :class: pre-container

  `PROCEDURE doble(x) { RETURN(2 * x) }`
  :::

  o ![PROCEDURE doble(x) { RETURN(2 * x) }](../../../img/1-introduction/double-blocktran.es.png).

  Varios lenguajes de programación (y la notación del AP CS Principles Exam) usan la palabra `return` (devolver) en lugar de `report` (reportar) para representar el comando para retornar un valor al final de la llamada de una función.

- Se utiliza el término "valor de un procedimiento" para representar el valor de retorno cuando el mismo es llamado. Por ejemplo, "el valor de `doble(5)`" es 10.

  {ap-standard}`AAP-3.A.9`
::::

::::{ap-exam}
de [**laboratorio 2, página 5**](2-gossip-and-greet/5-if-else.md#exam-1)

{ap-standard}`AAP-3.E.1`

{ap-standard}`AAP-3.E.2`

:::{div}
:class: pseudop

La expresión ![número al azar entre (1) y (10)](../../../img/blocks/pick-random-1-to-10-full-size.es.png) será presentada con la notación en inglés `RANDOM(1, 10)` or ![RANDOM(1, 10)](../../../img/1-introduction/random-blocktran.png). Cada vez que se ejecuta este código, vas a obtener un número aleatorio entre 1 y 10.
:::
::::

## Laboratorio 3: Arte moderno con polígonos

:::::{ap-exam}
de [**laboratorio 3, página 4**](3-drawing/4-modify-your-pinwheel.md#exam-1)

{ap-standard}`AAP-3.C.1, AAP-2.K.2`

::::{div}
:class: pseudop

La definición del comando personalizado `molinete` que se muestra a continuación

```{image} ../../../img/1-introduction/pinwheel-definition.es.png
:alt: "molinete, ramas: (número de ramas) { repetir(número de ramas) { mover (100) pasos mover (-37) pasos girar (360 / número de ramas) grados } }"
:class: indent
```

se escribe en inglés con la siguiente notación

:::{div}
:class: pre-container indent

```text
PROCEDURE molinete(numeroDeRamas)
{
    REPEAT numeroDeRamas TIMES
    {
        mover(100)
        mover(-37)
        girar_sentidodelreloj(360 / numeroDeRamas)
    }
}
```
:::

or ![PROCEDURE molinete(numeroDeRamas) { REPEAT numeroDeRamas TIMES { mover(100) mover(-37) girar_sentidodelreloj(360 / numeroDeRamas) } }](../../../img/1-introduction/pinwheel-blocktran-definition.es.png)
::::

::::{endnote}
:::{div}
:class: pseudop

Los procedimientos `mover()` y `girar_sentidodelreloj()` no forman parte del lenguaje AP, por lo que están escrito en minúsculas, de la misma forma que otros procedimientos definidos por el programador.
:::

:::{div}
:class: pseudop

Ten en cuenta que el bloque sombrero, <img src="../../../img/1-introduction/pinwheel-hat-block.es.png" alt="molinete, ramas: (número de ramas)" class="nopadtb">, se escribiría como `PROCEDURE molinete(numeroDeRamas)`. La palabra `procedure` (procedimiento) te indica que la línea de código es como un bloque sombrero; el nombre de la variable entre paréntesis en esa línea es la entrada que toma el procedimiento.
:::
::::
:::::

::::{ap-exam}
de [**laboratorio 3, página 4**](3-drawing/4-modify-your-pinwheel.md#exam-2)

{ap-standard}`AAP-3.A.5`

:::{div}
:class: pseudop

La siguiente instrucción ![molinete, ramas: (6) tamaño: (80) respaldo: (20)](../../../img/1-introduction/U1ImageVideoAddendum_img/U1L3-PinwheelwithInputs1.es.png) tendría la siguiente notación `molinete(6, 80, 20)` o <img src="../../../img/1-introduction/pinwheel-blocktran.es.png" alt="un rectángulo blanco que contiene la palabra &#x27;molinete&#x27; en mayúsculas seguida de un rectángulo más pequeño que contiene las entradas&#x27;6, 80, 20&#x27;" class="nopadtb">.
:::

Posiblemente has escuchado que algunas personas utilizan el término "pseudocódigo" para referirse a este pseudo-lenguaje usado en el examen de principios AP CS, pero esto *no* es pseudocódigo. El pseudocódigo no es un lenguaje de programación, se usa cómo un lenguaje humano natural para describir un algoritmo.
::::

## Laboratorio 5: Seguir un objeto

:::::{ap-exam}
de [**laboratorio 5, página 2**](5-follow-the-leader/2-sprite-interaction.md#exam-1)

{ap-standard}`AAP-2.K.3`

::::{sidenote}
:size: big

:::{div}
:class: pseudop

El lenguaje utilizado en el examen AP no permite espacios en los nombres de las entradas (como {var}`número de peces`) o en los procedimientos definidos por el programador (como `ratón y`, que no está integrado en su idioma). Así que este ejemplo los traduce a `numPeces` y `ratónY()`.
:::

:::{div}
:class: pseudop

El motivo de incluir `()` o un cuadro después de `ratónY` se debe a que `ratónY()` es una llamada de procedimiento a pesar de que no toma ninguna entrada.
:::
::::

El guion

```{image} ../../../img/1-introduction/example-repeat-until.es.png
:alt: "repetir hasta que (ratón y < 0) {decir (número de peces)}"
:class: indent
```

se escribiría como

:::{div}
:class: pre-container indent

```text
REPEAT UNTIL (ratónY() < 0)
{
    DISPLAY(numPeces)
}
```
:::

o ![un rectángulo gris con bordes redondeados que contiene todo lo siguiente: en la primera línea, primero las palabras 'REPEAT UNTIL' en mayúsculas y después un rectángulo más pequeño que contiene 'MouseY () < 0' y en la segunda lína un rectángulo blanco con bordes redondeados que contiene en la primera línea la palabra 'DISPLAY' en mayúsculas y luego un rectángulo blanco más pequeño que contiene 'numFish'](../../../img/1-introduction/repeat-until-blocktran.es.png)

Recuerda, no necesitas aprender a escribir el idioma inventado que se usa en el examen AP. Solo tienes que ser capaz de leer y responder preguntas al respecto.
:::::
