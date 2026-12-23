# Un problema indecidible

:::{learn}
**En esta página**, considerarás un problema que *no puede* tener una respuesta.
:::

En este punto del curso, has experimentado la frustración de depurar un programa. Sería genial si hubiera un programa de depuración de propósito general que pudiera leer cualquier código y determinar si había errores. Desafortunadamente, podemos usar prueba por contradicción (como hicieron Morgan, Jasmine y Omar en la página anterior) para demostrar que esto no se puede hacer.

Primero, asumiremos que es posible escribir una función para determinar si hay *bucles infinitos* en un programa (situaciones en las que una función se ejecuta para siempre sin devolver un valor). Luego, utilizaremos esa función en un programa especialmente diseñado para crear una contradicción (una incompatibilidad lógica) para demostrar que la suposición es incorrecta—**no puede existir un programa de depuración de uso general**. "Este programa tiene errores" es un *problema indecidible*; nunca se puede construir un algoritmo que siempre lo resuelva correctamente para cada programa.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Bucle infinito**, **problema irresoluble** y **problema indecidible**

Un **bucle infinito** (*infinite loop*) es una secuencia de instrucciones de computadora que se repite para siempre.

Un **problema irresoluble** (*unsolvable problem*) es aquel para el que nunca se puede escribir un algoritmo para encontrar la solución.

Un **problema indecidible** (*undecidable problem*) es aquel para el que nunca se puede escribir un algoritmo que siempre dé una *decisión verdadero/falso* correcta para cada valor de entrada. Los problemas indecidibles son una subcategoría de problemas irresolubles que incluyen solo problemas que deberían tener una respuesta sí/no (como: ¿mi código tiene un error?).
:::

## Suposición de que existe una función `¿detener?`

**Realizar la suposición**

:::{sidenote}
No podemos mostrar el código dentro de `¿detener?`; estamos demostrando que no se puede escribir en absoluto, sin importar qué código lo implemente.
:::

Primero, *asumimos* que existe una función llamada `¿detener?` que determina si dado un reportero reportará un valor en un tiempo finito. (Si es así, decimos que el reportero *se detiene.*) Se necesitan dos entradas: una función y un valor de entrada para esa función. Reporta `verdadero` si la función reportase un valor cuando se le da esa entrada; y reporta `falso` si la función se ejecutase para siempre (en un bucle infinito).

```{image} ../../../../img/5-algorithms/halts.es.png
:alt: "¿detener? (función) (entrada)"
:class: indent
```

Por ejemplo, la función `redondear` no se ejecutará para siempre cuando se le dé la entrada {var}`7.5`; reportará 8.

:::{sidenote}
El circulo gris alrededor de la función de entrada significa que el código de `¿detener?` tratará la función de entrada como datos en lugar de ejecutarla.
:::

:::{div}
:class: indent

![¿detener?(redondear())(7.5) reporta verdadero](../../../../img/5-algorithms/halts-reporting.es.png) porque ![redondear(7.5)](<../../../../img/5-algorithms/round(7-5).es.png>) reporta un valor.
:::

Por otro lado, imagina que tenemos una función que se atascará en un bucle infinito cuando se le dé la entrada {var}`foo`; nunca reportara (nunca se detendra).

:::{div}
:class: indent

![¿detener?(programa con un bucle infinito ())(foo) reporta falso](../../../../img/5-algorithms/halts-reporting-false.es.png) porque ![programa con un bucle infinito (foo)](<../../../../img/5-algorithms/program-with-loop(foo).es.png>) bucles infinitamente.
:::

**Revisión del plan para la prueba**

Usaremos prueba por contradicción para mostrar que la siguiente pregunta *no se puede* responder*en general*:

:::{div}
:class: center

**¿Un determinado programa de computadora, dada una determinada entrada, reportara un resultado en un tiempo finito?**
:::

:::{endnote}
El "programa de computadora" es la primera entrada para `¿detener?`. La "entrada dada" es la segunda entrada para `¿detener?`. Y lo qué `¿detener?` reporta es `verdadero` o `falso`: si el "programa de computadora" se detendrá o no.

Tenga en cuenta que `¿detener?` siempre debe reportar un resultado, incluso si el programa que está probando no lo hace. Esto se debe a que estamos *asumiendo* (una suposición que mostraremos es falsa) que `¿detener?` siempre funciona—que siempre reporta una respuesta.
:::

*Podemos* responder esta pregunta para algunas funciones *específicas*, pero estamos tratando de determinar si podemos idear una prueba *general* que nos diga si *alguna* función particular reportará un valor para *alguna* entrada específica.

::::{endnote}
:::{dropdown} ¿Qué significa responder la pregunta para funciones *específicas*?
La parte "en general" es importante. Por supuesto, podemos responder la pregunta para ciertos programas particulares. Éste se detiene (reporta un valor) para *cualquier* entrada:

```{image} ../../../../img/5-algorithms/three-fn.es.png
:alt: "tres(x): reportar (3)"
:class: indent
```

Este *nunca* se detiene para cualquier entrada:

```{image} ../../../../img/5-algorithms/loop-fn.es.png
:alt: "bucle(x): por siempre (esperar 1 segs)"
:class: indent
```

Y este se detiene *a veces*—para cualquier entrada excepto 87:

```{image} ../../../../img/5-algorithms/weird-fn.es.png
:alt: "extraño(x): si (x = 87) (por siempre (esperar 1 segs)) sino (reportar (3))"
:class: indent
```

Recuerda: la pregunta es si podemos idear una prueba que nos dirá si *alguna* función particular reportará un valor para *cualquier* entrada específica.
:::
::::

:::{for-you-to-do}
1. ![Habla con tu pareja](../../../../img/icons/talk-with-your-partner.es.png)

   1. Describa el proceso de prueba por contradicción.
   2. Describa qué hace la función `¿detener?`.
   3. Describa cómo va a utilizar la función `¿detener?` en este proceso de prueba por contradicción.
:::

## Muestra de cómo esto crea una contradicción

**Construir un programa para el cual `¿detener?` no funcionará**

Para demostrar que no puede existir tal función, necesitamos crear una contradicción. Necesitamos demostrar que tiene que haber al menos una función y una entrada a esa función para la cual `¿detener?` no funciona de la manera que asumimos. Por lo tanto, podemos hacer un bloque `prueba`, específicamente con el propósito de romper `¿detener?`:

:::{sidenote}
:size: big

Al igual que los símbolos `#` y `⋮` para las entradas declaradas como *números* o *listas*, el `λ` no forma parte del nombre de la entrada, pero es una **sugerencia de tipo** que se creó al seleccionar el tipo de entrada *reportero*:

```{image} ../../../../img/5-algorithms/input-type-reporter.es.png
:alt: "seleccionar el tipo de entrada de reportero"
:class: indent
```

Recuerde que seleccionar un tipo de entrada cambia la apariencia de la ranura de entrada para que indique qué tipo de entrada se espera. La ranura de entrada para `prueba` tendrá un anillo gris redondeado para indicar que la entrada debe ser un reportero: <img src="../../../../img/5-algorithms/tester().es.png" alt="prueba ()" class="nopadtb">
:::

```{image} ../../../../img/5-algorithms/tester-halting.es.png
:alt: "prueba(reportero){si(¿detener?(reportero)(reportero){por siempre{}}sino{reportar(No importa qué valor es reportado.)}}"
:class: indent
```

El bloque `por siempre` en este script crea un bucle infinito. Si el código de `prueba` termina en esta parte de la declaración `si`, nunca reportara nada. Entonces, entonces si `prueba` se detendrá *el mismo* depende de la salida del predicado `¿detener?` en la declaración `si` dentro de él.

La expresion ![¿detener? (reportero) (reportero)](../../../../img/5-algorithms/halts-reporter-reporter.es.png) pregunta qué sucederá si llamamos a la función de entrada ({var}`reportar`) con *el mismo* como su propia entrada. Esto es similar a cuando Jasmine hizo una declaración sobre la declaración que estaba haciendo, cuando dijo: "La declaración que estoy haciendo *en este momento* es falsa".

:::{endnote}
![Actividades desafiantes](../../../../img/icons/tough-stuff-mini.png) Este *es* desafiante. ¡Quédate con eso! Estamos *creando una contradicción* para demostrar que no puede existir la función `¿detener?` a la que se llama dentro de `prueba`.
:::

**Uso de autorreferencia para conducir a la contradicción**

Para hacer que la situación sea *exactamente* como lo que dijo Jasmine ("La declaración que estoy haciendo *en este momento* es falsa"), llamaremos a `prueba` dentro de *sí mismo*:

```{image} ../../../../img/5-algorithms/testertester.es.png
:alt: "prueba(prueba())"
:class: indent
```

Ahora, la instrucción `si` dentro del bloque `prueba` preguntará si `prueba` se detendrá (no se ejecutará para siempre) si se llama con `prueba` como su entrada. El predicado en la instrucción `si` se convertirá en `¿detener? (prueba) (prueba)`.

![prueba(prueba) -> entrada reportero en la definición de prueba -> ¿detener? (prueba) (prueba)](../../../../img/5-algorithms/tt-t-htt.es.png)

Entonces, al igual que en los ejemplos anteriores,

:::{div}
:class: indent

![¿detener? (prueba) (prueba) reporta verdadero](../../../../img/5-algorithms/halts-tester-tester-reporting-true.es.png) significaría que ![prueba(prueba())](../../../../img/5-algorithms/testertester.es.png) devuelve un valor.
:::

:::{div}
:class: indent

![¿detener? (prueba) (prueba) reporta falso](../../../../img/5-algorithms/halts-tester-tester-reporting-false.es.png) significaría que ![prueba(prueba())](../../../../img/5-algorithms/testertester.es.png) bucles infinitamente.
:::

**Entender la contradicción**

Cuando llamamos ![prueba(prueba())](../../../../img/5-algorithms/testertester.es.png), nos encontramos con la contradicción. Para ver cómo, mire hacia atrás en la definición de `prueba`:

```{image} ../../../../img/5-algorithms/tester-halting.es.png
:alt: "prueba(reportero){si(¿detener?(reportero)(reportero){por siempre{}}sino{reportar(verdadero)}}"
:class: indent
```

Mostrar que **el resultado tiene que estar equivocado** implica un *análisis de casos* como los utilizados para resolver los acertijos lógicos en la página 1. Considera los dos casos posibles:

1. Si ![¿detener? (prueba) (prueba) reporta verdadero](../../../../img/5-algorithms/halts-tester-tester-reporting-true.es.png) entonces `prueba` tomará la primera parte del `si`, por lo que se repetirá para siempre. Eso significa ![prueba(prueba())](../../../../img/5-algorithms/testertester.es.png) *no se* detendrá, ¿entonces `¿detener?` dio la respuesta incorrecta.
2. Si ![¿detener? (prueba) (prueba) reporta falso](../../../../img/5-algorithms/halts-tester-tester-reporting-false.es.png) entonces `prueba` tomará la parte `sino` y reportará "No importa qué valor se reporte". Eso significa ![prueba(prueba())](../../../../img/5-algorithms/testertester.es.png) *que se detendrá*, por lo que `¿detener?` vuelve a estar equivocado.

:::{endnote}
No importa *qué* valor `prueba` reporta, solo que reporta *algún* valor, pero *sí* importa qué valor reporta `¿detener?`.
:::

:::{take-note}
No importa lo que reporte `¿detener?`, siempre estará en desacuerdo consigo mismo en un programa como este. **Esta contradicción (esta imposibilidad lógica) significa que la suposición de que es posible escribir `¿detener?` tiene que estar equivocada**. Esto no es solo un reclamo sobre lo que sucederá en Snap!. El lenguaje que uses para explorar un problema computacional puede afectar la claridad o la legibilidad de tu código, pero no si existe una solución a un problema. Incluso con los avances en computación cuántica, nunca podremos crear un programa de depuración de propósito general. Este famoso ejemplo se conoce como el *problema de detención* y el hecho de que el problema de detención no sea decidible es el *Teorema de detención*.
:::

:::{for-you-to-do}
2. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Revisen toda esta prueba nuevamente juntos. Asegúrate que tanto tú como tu pareja entiendan:

   1. Se utilizará todo lo que hay desde el ejercicio 1 sobre la prueba por contradicción, qué hace `¿detener?` y cómo funciona.
   2. Los fundamentos de cómo se comporta la función `prueba` (para *cualquier* función de entrada)
   3. Cómo llamar ![prueba(prueba())](../../../../img/5-algorithms/testertester.es.png) conduce a una contradicción
   4. ¿Qué significa esa contradicción en la prueba?
   5. Si el problema de detención es un problema irresoluble, un problema indecidible o ambos; y *por qué*.

3. Escribe un párrafo que explique la diferencia entre un problema que *no se puede* resolver (como el problema de detención) y un problema que toma un tiempo irrazonable.
:::

::::{at-work}
:size: full

:::{div}
:class: imageRight

```{image} ../../../../img/atwork/Alan_Turing.jpeg
:alt: "foto de Alan Turing"
:class: noshadow
:height: 200px
```
:::

Alan Turing (1912–1954) fue un científico de la computación y matemático británico. Durante la Segunda Guerra Mundial, desarrolló una serie de tecnologías críticas para descifrar mensajes alemanes encriptados, desempeñando un papel clave en ayudar a las fuerzas aliadas a derrotar a los nazis. Mientras trabajaba en la Universidad de Manchester después de la guerra, dedicó más tiempo a la idea de la Inteligencia Artificial, proponiendo lo que ahora se conoce como el "Test de Turing". Junto a su colega, Alonzo Church, Turing fue uno de los fundadores de la ciencia de la computación teórica, demostrando que las computadoras deben funcionar independientemente de la tecnología futura.

Demostró que existen problemas matemáticos bien definidos que las computadoras nunca pueden resolver, sin importar lo grande y rápido que sean. Trágicamente, Turing fue procesado por "indecencia" cuando las autoridades descubrieron que era homosexual, y se sospecha que se suicidó después de ser sometido a tratamientos hormonales. A menudo se le considera el "padre de la computación moderna".

[Artículo: "Overlooked No More"](https://www-nytimes-com.translate.goog/2019/06/05/obituaries/alan-turing-overlooked.html?_x_tr_sl=auto&_x_tr_tl=es&_x_tr_hl=en&_x_tr_pto=wapp)
::::
