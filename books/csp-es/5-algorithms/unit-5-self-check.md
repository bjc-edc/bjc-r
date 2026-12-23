# Laboratorio 1: Algoritmos de búsqueda y eficiencia

::::{self-check}
:standard: "AAP-2.P part b, AAP-2.P.2"

:::{div}
:class: additional-info

de [**laboratorio 1, página 3**](1-searching-lists/3-spell-checker.md#self-check-1)
:::

Para utilizar una búsqueda binaria, los datos deben ser...

:::{choice} binarios
Todos los datos de una computadora se representan mediante binarios (unos y ceros), pero eso no tiene nada que ver con las búsquedas binarias, que se comparan con el valor medio para elegir cuál de las dos mitades eliminar.
:::

:::{choice} ordenados
:correct:

¡Correcto! Si los datos están ordenados, la comparación con el valor medio te dará una buena información sobre qué mitad de los datos debes guardar.
:::

:::{choice} desordenados
Si los datos no están ordenados, no puedes estar seguro de que se pueda eliminar todo lo que está antes o después del valor medio.
:::

:::{choice} lineales
"Lineal" es el nombre de otro algoritmo de búsqueda, no una propiedad de los datos.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 3**](1-searching-lists/3-spell-checker.md#self-check-2)
:::

¿Cuál de las siguientes preguntas se puede responder con una búsqueda binaria, suponiendo que los datos estén ordenados? Marca todas las que apliquen:

:::{choice} ¿Cuál es el número de teléfono de mi amigo Rasheed?
:correct:

¡Correcto! Estás buscando por **un** número de teléfono en la lista.
:::

:::{choice} Dame una lista de todas las canciones de Beyoncé.
Tenemos que contrar **todas** las canciones de Beyoncé, no solo una.
:::

:::{choice} Dime si el pan está en la lista de compras.
:correct:

¡Correcto! Estás buscando **un** artículo en la lista.
:::

:::{choice} ¿Quién de mi lista de contactos vive en la Gran Avenida?
La lista de tus contactos está probablemente **ordenado por nombre**, no por dirección. También, puede haber **más de una** persona que viva en la Gran Avenida.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 5**](1-searching-lists/5-categorizing-algorithms.md#self-check-1)
:::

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

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 6**](1-searching-lists/6-heuristics.md#self-check-1)
:::

¿En cuál de los siguientes problemas es apropiada una solución heurística?

:::{choice} Encontrar el elemento más grande de una lista.
Podemos encontrar la solución a este problema en el tiempo polinómico.
:::

:::{choice} Encontrar la mejor combinación de ingredientes para la salsa de espagueti.
No hay una solución perfecta (correcta) para este problema porque diferentes personas tienen diferentes gustos.
:::

:::{choice} Jugar al ajedrez.
:correct:

¡Correcto! Este es un buen ejemplo porque hay una solución (una forma de determinar el resultado de un juego perfectamente jugado), la solución no se puede encontrar en tiempo polinómico, y una solución aproximada sería útil.
:::

:::{choice} Encontrar la combinación de una cerradura de *n* números.
No hay posibilidad de una heurística porque no es útil tener una combinación casi correcta (una solución aproximada).
:::
::::

::::{self-check}
:standard: "CSN-2.A part b, CSN-2.A.5"

:::{div}
:class: additional-info

de [**laboratorio 1, página 8**](1-searching-lists/8-sequential.md#self-check-1)
:::

¿Cuánto tiempo tardará este programa *secuencial* en ejecutarse?

```{image} ../../../img/5-algorithms/quizlet-sequential.es.png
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

::::{self-check}
:standard: "CSN-2.A part b, CSN-2.A.6"

:::{div}
:class: additional-info

de [**laboratorio 1, página 8**](1-searching-lists/8-sequential.md#self-check-2)
:::

¿Cuánto tiempo tardará este programa *paralelo* en ejecutarse?

```{image} ../../../img/5-algorithms/quizlet-parallel-1.es.png
:alt: "enviar mensaje (ir) y esperar, esperar (6) segs"
:class: indent
```

```{image} ../../../img/5-algorithms/quizlet-parallel-2.es.png
:alt: "enviar mensaje (ir): esperar (4) segs"
:class: indent
```

```{image} ../../../img/5-algorithms/quizlet-parallel-3.es.png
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

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 1, página 8**](1-searching-lists/8-sequential.md#self-check-3)
:::

¿Cuál es la *aceleración* para esta solución paralela en comparación con la solución secuencial?

- Solución secuencial: ![esperar (6), esperar (4), esperar (8)](../../../img/5-algorithms/quizlet-sequential.es.png)
- Solución paralela: ![enviar mensaje (ir) y esperar, esperar (6) segs](../../../img/5-algorithms/quizlet-parallel-1.es.png) ![cuando me llegue (ir): esperar (4) segs](../../../img/5-algorithms/quizlet-parallel-2.es.png) ![cuando me llegue (ir): esperar (8) segs](../../../img/5-algorithms/quizlet-parallel-3.es.png)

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

## Laboratorio 3: Transformar datos en información

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 3, página 2**](3-turning-data-information/2-self-check.md#self-check-1)
:::

Los científicos que estudian las aves a menudo colocan etiquetas de rastreo a las aves migratorias. Para cada ave, los siguientes datos son recolectados regularmente en intervalos frecuentes:

- Fecha y hora
- Latitud y longitud
- Altitud
- Temperatura

¿Cuál de las siguientes preguntas sobre un ave en particular ***no*** puede ser respondida utilizando ***solo*** los datos recogidos de las etiquetas de rastreo?

:::{choice} Aproximadamente, ¿cuánto tiempo pasa el pájaro en el aire y en el suelo?
Esto podría determinarse a partir de los datos de "Altitud".
:::

:::{choice} ¿El pájaro viaja en grupos con otras aves rastreadas?
Esto podría determinarse a partir de los datos de "Latitud y Longitud".
:::

:::{choice} ¿Se ve afectada la ruta migratoria del ave por los patrones de temperatura?
Esto podría determinarse a partir de los datos de "Temperatura".
:::

:::{choice} ¿Cuáles son los efectos de la contaminación industrial en la ruta de migración del ave?
:correct:

Correcto, no hay datos recogidos sobre la contaminación en el entorno del ave.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 3, página 2**](3-turning-data-information/2-self-check.md#self-check-2)
:::

Usando computadoras, los investigadores a menudo buscan grandes conjuntos de datos para encontrar patrones interesantes en los datos. ¿Cuál de los siguientes ***no*** es un ejemplo donde la búsqueda de patrones es necesaria para reunir la información deseada?

:::{choice} Una empresa de compras en línea que analiza el historial de compras de los clientes para recomendar nuevos productos.
Este es un ejemplo de búsqueda de patrones para reunir la información deseada.
:::

:::{choice} Una escuela secundaria que analiza los registros de asistencia de los estudiantes para determinar qué estudiantes deben recibir una advertencia disciplinaria.
:correct:

Correcto, aquí no hay necesidad de análisis de patrones, solo clasificar los datos para obtener una lista de los estudiantes con inasistencia.
:::

:::{choice} Una compañía de evaluación de crédito que analiza el historial de compras de los clientes para identificar casos de robo de identidad.
Este es un ejemplo de búsqueda de patrones para reunir la información deseada.
:::

:::{choice} Una universidad que analiza los resultados del GPA y el SAT de los estudiantes de secundaria para evaluar su potencial de éxito en la universidad.
Este es un ejemplo de búsqueda de patrones para reunir la información deseada.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 3, página 2**](3-turning-data-information/2-self-check.md#self-check-3)
:::

Una empresa de alquiler de coches utiliza una aplicación para hacer un seguimiento de las tendencias de viaje de sus clientes. Los datos recolectados pueden ser filtrados y clasificados por *localización geográfica*, fecha y hora, *millas recorridas*, y *tarifa cobrada por el viaje*. ¿Cuál de los siguientes es&nbsp;***menos*** probable de ser respondido ***solamente*** con la característica de tendencias?

:::{choice} Qué hora del día es la más ocupada para la compañía en una ciudad determinada.
El filtrado por ubicación geográfica y la clasificación a través de la información de tiempo proporcionaría esta información.
:::

:::{choice} Desde qué ubicación geográfica se originan los paseos más largos.
Clasificando las millas recorridas y anotando la ubicación geográfica se obtendría esta información.
:::

:::{choice} Cómo afecta la competencia con las compañías de taxis locales a los negocios en un distrito determinado.
:correct:

Correcto, no hay información sobre la competencia disponible en los datos recogidos.
:::

:::{choice} Cuánto dinero fue ganado por la compañía en un mes determinado.
El filtrado por fecha y la suma de las tarifas cobradas darían esta información.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 3, página 2**](3-turning-data-information/2-self-check.md#self-check-4)
:::

Una compañía de descargas de música en línea almacena información sobre las compras de canciones realizadas por sus clientes. Cada día, la siguiente información se hace pública en la base de datos del sitio web de la empresa.

- El día y la fecha de cada canción comprada.
- El título de la canción.
- Las ciudades donde los clientes compraron cada canción.
- El número de veces que cada canción fue comprada en una ciudad determinada.

A continuación se muestra una porción de ejemplo de la base de datos. La base de datos está ordenada por fecha y título de la canción.

:::{div}
:class: bjc-table bordered

| Día y fecha | Título de la canción | Ciudad | Número de veces que fue comprada |
| --- | --- | --- | --- |
| lunes&nbsp; 07/10/17 | Despacito | Boston, MA | 117 |
| lunes&nbsp; 07/10/17 | Malibu | Chicago, IL | 53 |
| lunes&nbsp; 07/10/17 | Malibu | New York, NY | 197 |
| lunes&nbsp; 07/10/17 | Bad Liar | Anchorage, AK | 11 |
| martes 07/11/17 | Despacito | San Diego, CA | 241 |
:::

¿Cuál de los siguientes ***no puede*** ser determinado utilizando sola la información en la base de datos?

:::{choice} La canción que más se compra en una semana determinada.
Esta información se puede encontrar sumando todas las compras de cada canción en una semana determinada.
:::

:::{choice} La ciudad con menos compras en un día concreto.
Esta información se puede encontrar sumando todas las compras de cada ciudad en un día determinado.
:::

:::{choice} El número total de ciudades en las que se compró una determinada canción en un mes determinado.
Esta información puede ser encontrada listando las ciudades para todas las compras de una canción en un mes determinado.
:::

:::{choice} El número total de canciones compradas por un cliente particular durante el curso de un año determinado.
:correct:

Correcto, no hay datos mostrados públicamente sobre clientes individuales.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 3, página 6**](3-turning-data-information/6-metadata.md#self-check-1)
:::

Una nueva compañía de telefonía móvil—sin que sus clientes lo sepan—graba periódicamente fragmentos aleatorios de sus conversaciones y considera las grabaciones como datos. Además, recoge los siguientes metadatos de las conversaciones:

- La hora inicial y final de la conversación
- Los números de teléfono de los usuarios en la conversación
- Las ubicaciones GPS de los usuarios en la conversación

¿Para cuál de los siguientes objetivos sería más útil analizar los ***datos*** en lugar de los ***metadatos***?

:::{choice} Para determinar si alguno de sus usuarios estuvo presente en el momento y lugar de un delito.
Para este propósito, el GPS y la información del tiempo (en los metadatos) sería más útil.
:::

:::{choice} Para determinar la hora del día, la aplicación se utiliza con mayor frecuencia en una determinada ubicación geográfica.
Para este propósito, el GPS y la información del tiempo (en los metadatos) sería más útil.
:::

:::{choice} Para determinar el lenguaje que se utiliza con mayor frecuencia en las conversaciones de los usuarios.
:correct:

Correcto. Para este propósito, los datos de la conversación serían analizados.
:::

:::{choice} Para determinar los usuarios más activos de la aplicación en un año determinado.
Para este propósito, los números de teléfono de los usuarios y la información de la hora (en los metadatos) serían más útiles.
:::
::::

::::{self-check}
:::{div}
:class: additional-info

de [**laboratorio 3, página 6**](3-turning-data-information/6-metadata.md#self-check-2)
:::

¿Cuál de los siguientes ***no*** es un ejemplo de *metadatos*?

:::{choice} Los datos sobre una imagen digital describen el tamaño de la imagen, la resolución de la imagen, la profundidad del color, y cuando se creó la imagen.
Este es un ejemplo de datos sobre datos.
:::

:::{choice} Los datos sobre un documento de texto que contienen información sobre la longitud del documento, su autor, la fecha en que se redactó el documento y un breve resumen del contenido.
Este es un ejemplo de datos sobre datos.
:::

:::{choice} Datos sobre una manada de lobos describiendo su entorno, sus hábitos de caza, su dieta y sus ciclos de sueño.
:correct:

Correcto. Los datos sobre los lobos no son datos sobre datos.
:::

:::{choice} Datos sobre una página web que contenga una descripción del contenido de la página y una lista de palabras clave vinculadas al contenido.
Este es un ejemplo de datos sobre datos.
:::
::::
