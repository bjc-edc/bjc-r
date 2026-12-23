# Dominio digital: Arquitectura

:::{learn}
**En esta página**, cambiamos de software a hardware, comenzando con la *arquitectura*, que es esencialmente el hardware como se ve para el software.
:::

El software en una computadora sería inútil sin el *hardware* de la computadora: el circuito real dentro de la caja. Así como hay capas de abstracción para el software, los diseñadores de hardware también piensan en capas de abstracción.

```{image} ../../../../img/6-computers/hardware-abstraction-mini.es.png
:alt: "diagrama simplificado de la jerarquía de abstracción computacional que muestra tres niveles de abstracción decreciente: dominio de software, dominio digital y dominio analógico; hay una línea divisoria entre los dominios de software y digital etiquetada como 'barrera de abstracción del programa' y una línea divisoria entre los dominios analógico y digital etiquetada como 'barrera de abstracción digital;' hay una flecha vertical de dos puntas a la derecha que indica que los elementos enumerados primero en la lista tienen un 'alto nivel de abstracción' y los que están más abajo en la lista tienen un 'bajo nivel de abstracción'"
:class: imageRight noshadow
```

Todos hablan de computadoras representando todos los datos utilizando solo dos valores, 0 y 1. Pero en realidad no es así como funcionan los circuitos electrónicos. Los diseñadores de computadoras pueden trabajar *como si* los circuitos estuvieran apagados (0) o encendidos (1) debido a la **abstracción digital**, la abstracción más importante en hardware. Por encima de ese nivel de abstracción, hay cuatro niveles más detallados, llamados **dominio digital**. Debajo de la abstracción digital, los diseñadores trabajan en el **dominio analógico**, en el que un cable en un circuito puede tener cualquier valor de voltaje, no solo dos valores.

En las siguientes cuatro páginas, exploraremos cuatro niveles del dominio digital.

::::{endnote}
## La computadora del programa almacenado

Como verás en el Laboratorio 2, ha habido máquinas para realizar cálculos durante miles de años. Pero los inicios de la computadora moderna *programable* se remontan a principios de 1800 con el trabajo de Charles Babbage.

Babbage era principalmente un matemático, pero contribuyó a campos tan variados como la astronomía y la economía. Babbage vivió hace unos 150 años de 1791-1871. La electricidad como fuente de energía era desconocida. La máquina de vapor entró en uso generalizado en la época en que nació. La maquinaria más precisa de su tiempo era el mecanismo de relojería/engranajes.

**Máquina diferencial**

La primera computadora de Babbage fue la máquina diferencial. Utilizó engranajes para diseñar una máquina compleja que calcularía e imprimiría tablas de números (como las tablas de registro o funciones trigonométricas que puede tener en la parte posterior un libro de texto de matemáticas). Pero estos engranajes debían ser tan precisos que cada uno tenía que ser hecho a mano. El proyecto se volvió tan costoso que el gobierno dejó de financiarlo y Babbage nunca terminó una versión a gran escala.

:::{div}
:class: bjc-table indent

<table>
<tr><td><img src="../../../../img/6-computers/babbage-difference-engine.jpg" alt="La máquina diferencial en el Museo de Ciencias de Londres: la imagen muestra un gran dispositivo mecánico con muchos engranajes y una gran manivela al lado." height="200"><br> La máquina diferencial en el Museo de Ciencias de Londres<br>  Imagen del usuario geni de Wikimedia. Copyright 2008. Licencia: GFDL, CC BY-SA.</td><td><img src="../../../../img/6-computers/closeup-difference-eng.jpg" alt="Un primer plano que muestra los engranajes de la máquina diferencial más claramente" height="200"><br> Un primer plano que muestra los engranajes de la máquina diferencial más claramente<br>  Imagen de Carsten Ullrich. Copyright 2005. License: CC-BY-SA-2.5.</td></tr>
</table>
:::

:::{dropdown} Aprende más sobre la historia de la máquina diferencial.
En la época de Babbage, tales tablas numéricas fueron calculadas a mano por matemáticos humanos y fueron escritas a mano para su impresión. Tanto el cálculo como la copia para imprenta eran propensos a errores, y se necesitaban tablas precisas para fines que iban desde la ingeniería hasta la navegación.

Babbage construyó una primera máquina diferencial pequeña en 1822. Este primer esfuerzo demostró que una máquina diferencial era posible, pero no tenía la precisión (número de dígitos en cada número) para ser práctica. En 1823, el gobierno británico financió a Babbage para construir una versión más grande. Desafortunadamente, los metalúrgicos en su día no podían producir engranajes muy precisos en grandes cantidades; cada uno tenía que ser hecho a mano. Así, había gastado diez veces su presupuesto aprobado para cuando el gobierno canceló el proyecto en 1842.

En 1991, el Museo de Ciencias de Londres completó una máquina diferencial siguiendo el diseño original de Babbage utilizando engranajes hechos por procesos modernos pero con el nivel de precisión que estaba disponible para Babbage. Esto demostró que, en principio, Babbage podría haber completado una máquina en funcional, con suficiente tiempo y dinero.
:::

**La máquina analítica**

La máquina diferencial podría usarse para calcular muchas funciones diferentes configurando manualmente la posición de inicio de varios engranajes. Pero tenía **solo un algoritmo**: el construido en el diseño de hardware. En 1833, Babbage comenzó a trabajar en la máquina analítica, que se basaba en la idea general de la máquina diferencial, pero **podía llevar a cabo instrucciones** en un lenguaje de programación primitivo preparado en tarjetas perforadas.

:::{sidenote}
<span class="small">Tarjetas perforadas utilizadas para programar la máquina analítica</span>\
<span class="small"><span class="small">Karoly Lorentey. Copyright 2004. License: CC-BY.</span></span>
:::

```{image} ../../../../img/6-computers/punched-cards-analytical-engine.jpg
:alt: "Tarjetas perforadas utilizadas para programar la máquina analítica"
:class: indent
:height: 300px
```

En estos días, estamos rodeados de computadoras programables, y tener software parece obvio ahora. Pero no era obvio, y antes de Babbage, todos los algoritmos se implementaron directamente en el hardware.

Entonces, hace 150 años, Babbage creó planes para lo que es esencialmente una computadora moderna, aunque no tenía dispositivos electrónicos disponibles. Su idea fundamental para el hardware era completamente mecánica, pero resultó que no le fue posible construirlo con la tecnología de su tiempo. No obtuvimos computadoras *utilizables* hasta que hubo una tecnología fundamental, lo suficientemente pequeña, económica y lo suficientemente rápida como para soportar la abstracción del software. Pronto aprenderás sobre esta tecnología, transistores.

:::{dropdown} Aprende más sobre la máquina analítica.
La máquina analítica, al igual que las computadoras modernas, tenía un procesador aritmético (llamado "molino") y una memoria separada (el "almacén") con capacidad para 1000 números, cada uno con hasta 40 dígitos. El molino hacía aritmética en decimal (con dígitos 0-9 igualmente espaciados alrededor de cada engranaje); el uso de "unos y ceros" en computación llegó más tarde.

El lenguaje de programación utilizado en la máquina analítica incluía condicionales y bucles, que es todo lo que se necesita para representar cualquier algoritmo. (Podría hacer bucles porque podía avanzar o retroceder a través de las tarjetas perforadas que contienen el programa).

Por desgracia, Babbage podo construir solo una pequeña parte de la máquina analítica, lo que habría requerido aún más trabajo en metal que la máquina diferencial. Sus notas sobre el diseño no estaban completas, por lo que nadie ha construido nunca un modelo funcional, aunque hay simulaciones disponibles en la Web (consulte el problema Llevar más allá a continuación). Lamentablemente, en los primeros días de las computadoras electrónicas, el trabajo de Babbage no era ampliamente conocido y la gente terminó reinventando muchas de sus ideas.
:::
::::

::::{at-work}
:size: full

:::{div}
:class: imageRight

```{image} ../../../../img/atwork/Ada_Lovelace.jpeg
:alt: "photo of Ada Lovelace"
:class: noshadow
:height: 200px
```
:::

Ada Lovelace (1815-1852) fue una matemática inglesa que trabajó con Charles Babbage en la máquina analítica. Es ampliamente considerada como "la primera programadora". Gran parte de lo que sabemos hoy sobre el diseño de Babbage proviene de las extensas notas de Ada Lovelace sobre su diseño, incluido el primer programa publicado para la máquina analítica.

Fue Ada, Condesa de Lovelace, quien primero reconoció que los números en la computadora de Babbage podían ser utilizados no solo como cantidades, sino también para representar notas musicales, caracteres de texto y demás. Por lo tanto, se le atribuye la invención de la idea de la computación simbólica (que incluye texto, imágenes, música, etc.) en contraposición a la computación puramente numérica. Esta visión allanó el camino para todas las formas en que se utilizan las computadoras hoy en día, desde películas a la carta hasta programas de interacción por voz como Siri y Alexa.

[Artículo: 10 Things You May Not Know About Ada Lovelace](https://www.history.com/news/10-things-you-may-not-know-about-ada-lovelace) (10 cosas que quizás no conocías acerca de Ada Lovelace) [(en español)](https://www-history-com.translate.goog/news/10-things-you-may-not-know-about-ada-lovelace?_x_tr_sl=auto&_x_tr_tl=es&_x_tr_hl=en&_x_tr_pto=wapp&_x_tr_hist=true)
::::

:::{take-note}
La abstracción del *software* (un programa almacenado en la memoria de la computadora) es lo que hace que una computadora sea utilizable para más de un propósito.
:::

## ¿Qué es una arquitectura?

La máquina analítica (descrito anteriormente) fue la primera arquitectura de computadora programable. El procesador en la computadora que está utilizando hoy comprende un solo idioma, su propio *lenguaje de máquina*—no Java, ni C, ni Snap!, ni Python, ni ninguna otra cosa. Los programas escritos en esos otros idiomas primero deben traducirse al lenguaje de máquina.

La parte más importante de la arquitectura es el lenguaje de máquina, el conjunto de instrucciones de nivel ultrabajo que comprende el hardware. Este lenguaje es como un contrato entre el hardware y el software: el hardware promete comprender un conjunto de instrucciones, y el software compila programas de lenguaje amigable para los humanos en esas instrucciones.

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Lenguaje de máquina** y **arquitectura**

**Lenguaje de máquina** (*machine language*) es el lenguaje de programación de más bajo nivel; es entendido directamente por el hardware de la computadora.

**Arquitectura** (*architecture*) es una abstracción, una especificación del lenguaje de máquina. También indica cómo se conecta el procesador a la memoria. No especifica la circuitería; la misma arquitectura se puede construir como circuitería de muchas maneras diferentes.
:::

Una parte importante de una arquitectura es la cantidad de cables que conectan el procesador y la memoria. Esto se llama el *ancho* de la arquitectura, medido en *bits* (número de cables). Una computadora más ancha puede procesar más datos en una sola instrucción.

:::::{endnote}
::::{dropdown} ¿Cómo se ve el lenguaje de máquina?
Considera la instrucción de Snap! <img src="../../../../img/6-computers/set-c-to-a+b.es.png" alt="asignar a (c) el valor (a + b)" class="nopad">. En un lenguaje de nivel más bajo como C o Java, la misma idea se escribiría como:

```text
c = a+b;
```

Ese simple comando podría traducirse a *seis* instrucciones de lenguaje de máquina (ligeramente simplificadas aquí):

```text
movq    _c, %rcx
movq    _b, %rdx
movq    _a, %rsi
movl    (%rsi), %edi
addl    (%rdx), %edi
movl    %edi, (%rcx)
```

Esta notación, llamada *lenguaje ensamblador*, es un equivalente línea por línea a los códigos de instrucción numéricos reales, pero un poco más legible.

:::{dropdown} ¿Qué significa ese código?
Las primeras tres instrucciones cargan las *direcciones* de las tres variables en registros dentro del procesador. Los nombres con signos de porcentaje, como `%rcx`, se refieren a registros específicos del procesador. `Movq` es el nombre de una instrucción de lenguaje de máquina. (Abrevia "move quote", que dice mover un valor constante a un registro. Nota que {var}`a` es una variable, pero *la dirección de* {var}`a` es un valor constante: la variable no se mueve en la memoria de la computadora.)

La siguiente instrucción, `movl` ("move long"), dice mover una palabra de un lugar a otro. Escribir un nombre de registro entre paréntesis, como `(% rsi)`, significa usar la ubicación de memoria cuya dirección está en el registro. En este caso, dado que el tercer `movq` coloca la dirección de {var}`a` en el registro `%rsi`, el primer `movl` dice mover la variable {var}`a` de la memoria a un registro del procesador. Luego, la instrucción `addl` dice agregar la variable {var}`b` en ese mismo registro. Finalmente, el valor en el registro `%edi` se mueve a la ubicación de memoria que contiene la variable {var}`c`.
:::

¡No te gustaría tener que programar en este lenguaje! Y *no* tienes que hacerlo; las arquitecturas modernas están diseñadas para compiladores, no para programadores humanos de lenguaje máquina.
::::
:::::

::::::{endnote}
Aprende sobre:

- :::{dropdown} Arquitectura de PC/Mac
  La mayoría de los procesadores de computadora (la parte que lleva a cabo las instrucciones) en computadoras de escritorio o portátiles utilizan una arquitectura llamada "x86" que fue diseñada por Intel, un fabricante de chips. El primer procesador que usó esa arquitectura se llamó 8086, lanzado en 1978. (La razón del nombre x86 es que las primeras versiones mejoradas se llamaron 80286, 80486, y así sucesivamente). El 8086 original era una arquitectura de 16 bits; desde entonces se han desarrollado versiones de 32 bits (desde 1985) y 64 bits (desde 2003). Incluso con todos los refinamientos de la arquitectura, los nuevos procesadores x86 son casi siempre *compatibles con versiones anteriores,* lo que significa que las versiones actuales seguirán ejecutando programas escritos para el 8086 original.

  ¿Por qué la arquitectura x86 llegó a gobernar el mundo? La respuesta breve es que IBM lo usó en su PC original y todos los fabricantes de PC posteriores siguieron su ejemplo porque podían ejecutar software compatible con IBM sin modificaciones. Pero, ¿por qué IBM eligió el x86? Podría decirse que habia mejores arquitecturas competidoras disponibles, como el Motorola 68000 y el propio 801 de IBM. Los diseñadores de PC discutieron sobre qué usar, pero al final, lo que marcó la diferencia fue la larga historia de IBM de trabajar con Intel.

  El Apple Macintosh usó originalmente la arquitectura Motorola 68000 y en 1994 Apple diseñó su propia arquitectura PowerPC en un proyecto conjunto con IBM y Motorola, pero en 2006 ellos también cambiaron al x86, porque Intel sigue produciendo versiones más nuevas y más rápidas del x86 más a menudo de lo que otras compañías podrían mantener el ritmo.
  :::

- :::::{dropdown} Arquitectura de teléfonos inteligentes
  Todo lo relacionado con la arquitectura de los teléfonos inteligentes está determinado por el pequeño tamaño del espacio dentro de la carcasa. La altura y el ancho del teléfono están limitados por el tamaño de los bolsillos frontales de las personas. *(No guardes tu teléfono en el bolsillo trasero de tu pantalón. Eso es perjudicial tanto para el teléfono como para la espalda).* La profundidad entre la parte delantera y la trasera de un teléfono podría ser mucho mayor de lo que es, pero por alguna razón, los fabricantes de teléfonos compiten por la delgadez de sus teléfonos, lo que les da a los diseñadores aún menos espacio en el interior.

  Como resultado, muchos componentes que estarían separados del chip del procesador en una computadora son, en cambio, parte del mismo chip en un teléfono. Estos componentes pueden incluir parte o la totalidad de un módem celular, un módem WiFi, un procesador de gráficos (otro procesador que se especializa en aritmética paralela en listas de números), memoria, un receptor GPS para encontrar la ubicación física de su teléfono, circuitos para administrar el agotamiento de la energía y recarga de la batería, y más. En estos días, es probable que el chip incluya dos, cuatro o incluso ocho copias de la CPU real, para hacer sistemas multinúcleo. Esta colección de componentes se denomina <em>sistema en un chip,</em>o SoC.

  Intel creó un SoC de baja potencia basado en x86 (es decir, la misma arquitectura utilizada en las PC) llamado Atom, que se usó en algunos teléfonos Motorola y en otros fabricados por compañías de las que nunca has oído hablar. Fue hecho para soportar teléfonos Android, Linux y Windows.

  Pero la gran mayoría de los teléfonos usan la arquitectura ARM, que (a diferencia del x86) fue diseñada desde el principio para ser una arquitectura de bajo consumo de energia. El acrónimo significa máquina avanzada RISC. Está disponible en configuraciones de 32 bits y 64 bits.

  ::::{endnote}
  :::{dropdown} ¿Qué es un RISC?
  El nombre significa computadora con conjunto de instrucciones reducido (Reduced Instruction Set Computer, en inglés), a diferencia de las arquitecturas CISC (Computadora con conjunto de instrucciones complejas o Complex Instruction Set Computer, en inglés), incluida la x86. El *conjunto de instrucciones* de una arquitectura es, como se podría adivinar por el nombre, el conjunto de instrucciones que entiende el procesador. Un RISC tiene menos instrucciones que un CISC, pero también es más simple en otros aspectos. Por ejemplo, un CISC generalmente tiene más *modos de direccionamiento* en sus instrucciones. En la arquitectura x86, la instrucción `add` (agregar) puede agregar dos registros del procesador, o un registro y un valor de la memoria de la computadora, o un valor constante incorporado en la instrucción misma. La instrucción `add` de una arquitectura RISC simplemente sabe cómo agregar dos registros (quizás colocando el resultado en un tercer registro), y hay instrucciones separadas `load` (cargar) y `store` (almacenar) que copian valores de la memoria a un registro o al revés. Además, en una arquitectura RISC, todas las instrucciones tienen la misma longitud (digamos, 32 bits) mientras que en una arquitectura CISC, las longitudes de las instrucciones pueden variar. Estas diferencias son importantes porque un RISC puede cargar la siguiente instrucción antes de que termine con la instrucción anterior, y un RISC nunca tiene más de una referencia de datos de memoria por instrucción.

  Entonces, ¿por qué no usan una arquitectura RISC en las PC? Hubo un tiempo en que Apple usaba un procesador RISC llamado PowerPC en sus computadoras Macintosh, pero la gran mayoría de las computadoras vendidas son PC, no Macs, y como resultado Intel gasta grandes sumas de dinero en construir circuitos cada vez más rápidos implementando la arquitectura x86. La moraleja se trata de la interacción entre diferentes niveles de abstracción: una mejor arquitectura puede ser superada mediante un mejor diseño de circuito o una mejor tecnología para agrupar componentes en un circuito integrado.
  :::
  ::::

  La compañía que diseñó el ARM, llamada ARM Holdings, en realidad no fabrica procesadores. Licencian el diseño de arquitectura o un diseño de circuito real a otras compañías que integran procesadores ARM en SoC. Entre las principales empresas que construyen chips de procesador basados en ARM se incluyen Apple, Broadcom, Qualcomm y Samsung. Los fabricantes de teléfonos inteligentes compran chips de una de estas empresas.
  :::::

- ::::{dropdown} Arquitectura integrada e "Internet de las cosas"
  Puedes comprar termostatos, refrigeradores o juguetes de animales de peluche con computadoras integradas, e icluso más y más cosas, a medida que pase el tiempo. Los automóviles modernos tienen *varias* computadoras en ellos, principalmente por razones de seguridad; no te gustaría que los frenos fallen porque el reproductor de DVD tiene un problema. La meta, según lo descrito por los investigadores en computación, es el "polvo inteligente", lo que significa que muchas computadoras podrían estar flotando alrededor de un edificio sin ser vistas. ¿De qué sirve una computadora que pase inadvertida? Esta es una tecnología clásica de doble uso. El uso beneficioso del que todos hablan es la respuesta de emergencia ante desastres; sería de gran ayuda para el departamento de bomberos saber, desde el exterior, qué habitaciones de un edificio tienen personas. Pero otro uso de esta tecnología sería el espionaje.

  :::{div}
  :class: indent

  ![Chip Freescale SCM-i.MX6D, más pequeño que un centavo](../../../../img/6-computers/freescale_scmimx6d-sm.jpg)

  <span class="small"><span class="small">Chip NXP Freescale SCM-i.MX6D</span></span>
  :::

  Para la computación integrada, los criterios de diseño principales se basan en tener un tamaño pequeño y un bajo consumo de energía. El chip de la imagen de arriba se basa en la arquitectura ARM, como la mayoría de los teléfonos celulares. Esto es en realidad un *gran* chip de sistemas integrados; la MCU Kinetis KL02 (unidad de microcontrolador) cabe en un cuadrado de 2 milímetros, menos de 1/10 de pulgada. Esto todavía es demasiado grande para flotar en el aire como el polvo, pero imagínalo en un recipiente pegajoso y arrojado a la pared.

  Algún día, el espionaje será aún más efectivo (junto con, esperamos, un tratamiento para enfermedades cerebrales): [ARM apunta a tu cerebro con nuevos chips implantables](https://www.engadget.com/2017/05/17/arm-targets-your-brain-with-new-implantable-chips/) (Engadget, 5/17/2017).

  Intel fabricó un chip compatible con x86 del tamaño de un botón en 2015, pero anunció en 2017 que se descontinuaría, dejando solo a los procesadores basados en ARM y PowerPC compitiendo en este mercado.
  ::::

- :::::{dropdown} Arquitectura de la computadora de aficionados
  En cierto sentido, *cualquier* arquitectura puede ser una arquitectura para aficionados. Incluso en los días de las computadoras de un millón de dólares, había aficionados al software que encontraban formas de ingresar a los laboratorios de computación de la universidad, a menudo ofreciéndose para ayudar de alguna manera. Hoy en día, hay computadoras mucho más potentes que son lo suficientemente baratas como para que los aficionados estén dispuestos a desarmarlas. Pero hay algunas arquitecturas de computadora *específicamente* destinadas a los aficionados.

  ```{image} ../../../../img/6-computers/arduino.jpg
  :alt: "Placa Arduino"
  :class: imageRight
  ```

  Por mucho, la computadora más popular específicamente para los aficionados es el Arduino. Es una placa de circuito, no solo un procesador. Alrededor de los bordes del tablero hay conectores. En el borde corto a la izquierda de la imagen se encuentra la entrada de alimentación, que puede conectarse a una fuente de alimentación conectada a la pared o a una batería para un dispositivo móvil como un robot, y un conector USB utilizado principalmente para descargar programas de una computadora de escritorio o portátil. En los bordes largos hay conectores para cables individuales conectados a sensores remotos (para luz, calor, estar cerca de una pared, tocar otro objeto, etc.) o actuadores (motores paso a paso, luces, zumbadores, etc.).

  Un aspecto importante del diseño de Arduino es que es *libre* ("libre como en libertad"). Cualquiera puede hacer e incluso vender copias del Arduino. Esto es bueno porque mantiene el precio bajo (la placa básica Arduino Uno cuesta 22 dólares) y fomenta la innovación, pero también significa que puede haber placas incompatibles similares a Arduino. (El nombre "Arduino" es una marca comercial que solo se puede utilizar con licencia de Arduino AG).

  El procesador en la mayoría de los modelos Arduino es un sistema RISC de ocho bits con memoria incluida en el chip, llamado AVR, de una compañía llamada Atmel. Fue diseñado por dos (entonces) estudiantes en Noruega, llamados Alf-Egil Bogen y Vegard Wollan. Aunque oficialmente "AVR" no significa nada, se cree ampliamente que proviene del "RISC de Alf y Vegard". Hay varias versiones del procesador AVR, con diferentes velocidades, capacidades de memoria y, por supuesto, precios; hay varios modelos Arduino que utilizan los diferentes procesadores.

  A diferencia de la mayoría de las computadoras ("arquitectura de von Neumann"), el AVR ("arquitectura de Harvard") separa la memoria del programa de la memoria de datos. (En realidad, tiene *tres* tipos de memoria: una para el programa en ejecución, otra para datos a corto plazo y otra para datos a largo plazo). La maquina analítica de Babbage también fue diseñada con una memoria de programa separada de su memoria de datos.

  ::::{endnote}
  :::{dropdown} ¿Por qué querrías más de un tipo de memoria?
  En realidad, hay dos problemas de diseño diferentes en funcionamiento en esta arquitectura. Uno está en el dominio analógico, que tiene que ver con el tipo de circuito físico utilizado. Existen *muchas* tecnologías de memoria, que varían en costo, velocidad y *volatilidad:* la memoria volátil pierde la información almacenada cuando el dispositivo está apagado, mientras que la memoria no volátil retiene la información. Así es como se usa la memoria en los chips AVR:

  - **EEPROM** (512 Bytes–4kBytes) es no volátil y se usa para datos a muy largo plazo, como un archivo en el disco de una computadora, excepto que solo hay una pequeña cantidad disponible. Los programas en Arduino deben solicitar explícitamente el uso de esta memoria, con una biblioteca EEPROM.

    - El nombre significa memoria de solo lectura programable y borrable eléctricamente (Electrically Erasable Programmable Read-Only Memory, en inglés), que suena como una contradicción en terminos. En los primeros días de las computadoras basadas en transistores, había dos tipos de memoria, volátil (memoria de acceso aleatorio o Random Access Memory / RAM, en inglés) y no volátil (memoria de solo lectura o Read-Only Memory / ROM, en inglés). Los valores almacenados en las primeras ROM tenian que ser incorporados por el fabricante del chip de memoria, por lo que era costoso fabricar uno nuevo. Luego vino la memoria programable de solo lectura (Programmable Read-Only Memory / PROM, en inglés), que era de solo lectura una vez instalada en una computadora, pero que podía programarse, solo una vez, usando una máquina que solo era algo costosa. Luego vino EPROM, PROM borrable (Erasable PROM, en inglés), que podría borrarse en su totalidad al iluminarlo con una luz ultravioleta brillante, y luego reprogramarse como una PROM. Finalmente, había PROM borrable eléctricamente (Electrically Erasable PROM, en inglés), que podría borrarse mientras estaba instalado en una computadora, esencialmente equivalente a RAM, excepto que el borrado es mucho más lento que reescribir una palabra de RAM, por lo que se usa solo para valores que no van a cambiar a menudo

  - **SRAM** (1k–4kBytes): Esta memoria puede perder sus valores cuando la máquina está apagada; en otras palabras, es volátil. Se utiliza para datos temporales, como las variables de script en un script Snap!.

    - El nombre significa memoria estática de acceso aleatorio (Static Random Access Memory, en inglés). La parte de "Acceso aleatorio" lo diferencia del almacenamiento de cinta magnética utilizado en computadoras muy antiguas, en la que tomaba mucho tiempo llegar de un extremo a otro de la cinta, por lo que solo era práctico escribir o leer datos en secuencia. Actualmente toda la memoria de la computadora es de acceso aleatorio, y el nombre "RAM" realmente significa "grabable", en lugar de solo lectura. La parte "Estática" del nombre significa que, aunque la memoria requiere energía para retener su valor, *no* requiere una actualización periódica como lo hace la memoria regular ("Dinámica") principal de la computadora. ("Actualizar" significa que cada cierto tiempo, la computadora tiene que leer el valor de cada palabra de memoria y reescribir el mismo valor, o de lo contrario se desvanece. Este es un buen ejemplo de circuitos de computadora cuyo trabajo es mantener la *abstracción digital* en la cual un valor es cero o uno, y no existe tal cosa como "desvanecimiento" o "valores intermedios". ) La RAM estática es más rápida pero más cara que la RAM dinámica; es por eso que DRAM se utiliza para las memorias muy grandes (varios gigabytes) de las computadoras de escritorio o portátiles.

  - memoria **Flash** (16k–256kBytes): Esta es la memoria principal, utilizada para programas y datos. Probablemente le resulte familiar la memoria flash porque se usa para las memorias USB que funcionan como almacenamiento externo portátil. Técnicamente es un tipo de EEPROM, pero con una implementación física diferente que lo hace mucho más barato (por lo que puede haber más en el Arduino), pero más complicado de usar, lo que requiere un circuito de control especial para mantener la abstracción digital.

    - "Más complicado" significa, por ejemplo, que cambiar un valor de bit de 1 a 0 es fácil, pero cambiarlo de 0 a 1 es un proceso mucho más lento que implica borrar un gran bloque de memoria a *todos* los bits de 1 y luego reescribir los valores de los bits que no querías cambiar.

  Entonces, es por eso que hay físicamente diferentes tipos de memoria en los chips AVR, pero nada de eso explica completamente la arquitectura de Harvard, en la cual la memoria se divide en *programa* y *datos,* independientemente de cuánto tiempo deben sobrevivir los datos. La razón principal para tener dos circuitos de interfaz de memoria diferentes es que le permite al procesador leer una instrucción de programa y un valor de datos *al mismo tiempo.* En principio, esto puede hacer que el procesador sea el doble de rápido, aunque en la práctica toda esa ganancia de velocidad no se encuentra.

  Para comprender el beneficio de la lectura simultánea de instrucción y de datos, debes comprender que los procesadores a menudo se diseñan utilizando una idea llamada *segmentación* (*pipelining*). La metáfora estándar es sobre lavar la ropa cuando tienes más de una carga. Lavas la primera carga, mientras que la secadora no hace nada; después *lavas la segunda carga mientras se seca la primera carga* y así sucesivamente hasta la última carga. De manera similar, el procesador de una computadora incluye un sistema de circuitos para decodificar una instrucción y sistema de circuitos para hacer aritmética. Si el procesador hace una cosa a la vez, en cualquier momento el circuito de decodificación de instrucciones o el circuito aritmético no está haciendo nada. Pero si puedes leer la siguiente instrucción al mismo tiempo que se lleva a cabo la anterior, todo el procesador se mantiene ocupado.

  Esta fue una explicación larga, pero todavía está muy simplificada. Por un lado, también es posible utilizar la segmentación en una arquitectura von Neumann. Y por otro lado, una arquitectura Harvard *pura* no permitiría que una computadora cargue programas para que se ejecute. Por lo tanto, se utilizan varios compromisos en la práctica.
  :::
  ::::

  Desde entonces, Atmel ha introducido una línea de procesadores de 32 bits compatibles con ARM, y Arduino tiene placas que usan ese procesador pero son compatibles con el diseño de los conectores en los bordes.

  Una cosa que ha contribuido a la popularidad del Arduino entre los aficionados es la disponibilidad de *complementos,* que son placas de circuito auxiliar que se conectan a los conectores del borde lateral y tienen los mismos conectores en su lado superior. Los complementos agregan funciones al sistema. Algunos ejemplos son los complementos de control de motores, de Bluetooth para comunicarse con teléfonos celulares, los complementos de RFID para leer las etiquetas de productos que se encuentran dentro del embalaje de muchos productos, etc. Tanto la compañía Arduino como otros venden complementos.

  :::{sidenote}
  <span class="small">Pila de placas Arduino</span>\
  <span class="small"><span class="small">Imagen del usuario de Wikimedia Marlon J. Manrique, CC-BY-SA 2.0.</span></span>
  :::

  ```{image} ../../../../img/6-computers/arduino-shields.jpg
  :alt: "pila de placas Arduino"
  :class: indent
  :width: 250px
  ```

  Una arquitectura de aficionados completamente diferente es la *Raspberry Pi.* Fue diseñada para usarse como una computadora de escritorio o portátil, pero con más acceso a su electrónica. Utiliza un procesador compatible con ARM, como la mayoría de los teléfonos celulares, pero en lugar de ejecutar el software del sistema operativo del teléfono como Android, ejecuta sistemas operativos de computadora "reales". Se envía con Linux, pero la gente ha ejecutado Windows en él.

  Lo principal que lo hace emocionante es que es económico: los diferentes modelos varían en precio desde 5 hasta 35 dólares. El precio incluye solo la placa de circuito, como en la imagen, sin teclado, pantalla, mouse, adaptador de corriente o estuche. El gasto principal en los kit computadoras es la pantalla, por lo que el Pi está diseñado para conectarse a su televisor. Puedes comprar kits que incluyen un estuche mínimo, un teclado y otros complementos importantes por alrededor de 20 dólares. También puedes comprar estuches elegantes para que se vea como cualquier otra computadora, con una pantalla, por cientos de dólares.

  Debido a que el Pi está destinado para uso educativo, viene con software, algunos de los cuales son gratuitos para cualquier persona, pero otros generalmente cuestan dinero para computadoras que no son Pi. Un ejemplo importante es Mathematica, que cuesta más de 200 dólares para los estudiantes (su precio más barato), pero se incluye gratis en el Pi.

  Al igual que el Arduino, el Pi admite placas de circuito adicionales con elementos como sensores y módulos de comunicación inalámbrica.

  :::{sidenote}
  <span class="small">Placa Raspberry Pi</span>\
  <span class="small"><span class="small">Imagen de Evan Amos, a través de Wikimedia, dominio público.</span></span>
  :::

  ```{image} ../../../../img/6-computers/raspberry-pi.jpg
  :alt: "Placa Raspberry Pi"
  :class: indent
  :width: 250px
  ```
  :::::
::::::

::::{endnote}
:::{dropdown} Aprende más acerca de la arquitectura de computadoras en general.
**La jerarquía de memoria**

Por un costo determinado de circuito hardware, **cuanto más grande es la memoria, más lento funciona.** Por esta razón, las computadoras no solo tienen una gran cantidad de memoria. Habrá un pequeño número de *registros* dentro del procesador, generalmente entre 8 y 16 de ellos. El "tamaño" (número de bits) de un registro de datos es igual al ancho de la arquitectura.

La memoria principal de la computadora, en estos días, se mide en GB (gigabytes o miles de millones de bytes). Una memoria de ese tamaño no puede ser lo suficientemente rápida como para llevarle el paso a un procesador moderno. Afortunadamente, los programas de computadora generalmente tienen *localidad de referencia*, lo que significa que si el programa acaba de usar una ubicación de memoria particular, probablemente usará una ubicación cercana a continuación. Por lo tanto, un programa completo puede ser muy grande, pero en el transcurso de un segundo más o menos solo se necesitará una pequeña parte. Por lo tanto, las computadoras modernas están diseñadas con una o más memorias *caché*, mucho más pequeñas y, por lo tanto, más rápidas, entre el procesador y la memoria principal. El procesador se asegura de que la memoria utilizada más recientemente se copie en la memoria caché.

Un procesador x86 de 64 bits reciente tiene un caché de primer nivel (L1) de 64 KB (miles de bytes) dentro del chip del procesador, un caché L2 más grande pero más lento de 256 KB, también dentro del procesador, y un caché L3 de hasta 2 MB (megabytes, millones de bytes) fuera del procesador. Cada nivel de caché tiene una copia de las partes usadas más recientemente del siguiente nivel hacia afuera: el caché L1 copia parte del caché L2, que copia parte del caché L3, que copia parte de la memoria principal. El procesador puede acceder a los datos en el caché L1 casi tan rápido como sus registros internos, y cada nivel externo es un poco más lento. El hardware en el procesador maneja toda esta complejidad, de modo que los programadores pueden escribir programas como si el procesador estuviera directamente conectado a la memoria principal.

**Segundo abastecimiento**

Intel otorga licencias a otros fabricantes de chips para fabricar procesadores que usen la misma arquitectura que los procesadores de Intel. ¿Por qué hacen eso? ¿No ganarían más dinero si la gente tuviera que comprarle a Intel? La razón es que los fabricantes de computadoras, como Dell, Apple y Lenovo, no construirán sus sistemas alrededor de una arquitectura que solo esté disponible en una compañía. No les preocupa que Intel vaya a la quiebra; La preocupación es que puede haber una demanda mayor de la esperada para un procesador en particular, e Intel puede no ser capaz de completar los pedidos a tiempo. Pero si ese procesador también está disponible en otras compañías como AMD y Cyrix, un retraso en Intel no se convertirá en un retraso en Dell. Esos otros fabricantes de chips pueden no usar el mismo circuito que la versión Intel, siempre y cuando se comporten de la misma manera a nivel de arquitectura.
:::
::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Aprender lo suficiente sobre la máquina analítica para poder escribir incluso un programa *simple* para ella es una tarea bastante grande. No lo intentes hasta después del examen AP, pero si te interesa, hay muchos recursos en línea disponibles aquí:

   - [The Analytical Engine Table of Contents](http://www.fourmilab.ch/babbage/contents.html) (La máquina analítica - Tabla de contenido) [(en español)](https://www-fourmilab-ch.translate.goog/babbage/contents.html?_x_tr_sl=auto&_x_tr_tl=es&_x_tr_hl=en&_x_tr_pto=wapp)
   - [The Analytical Engine Web Emulator](http://www.fourmilab.ch/babbage/emulator.html) (Emulador web de la máquina analítica) [(en español)](https://www-fourmilab-ch.translate.goog/babbage/emulator.html?_x_tr_sl=auto&_x_tr_tl=es&_x_tr_hl=en&_x_tr_pto=wapp)
:::
::::
