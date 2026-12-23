# Autoevaluación: macrodatos

:::{learn}
**En esta página**, te prepararás para las preguntas de datos del examen AP.
:::

{ap-standard}`DAT-2.C.6, DAT-2.C.7, DAT-2.C.8`

El tamaño de un conjunto de datos afecta a la cantidad de información que se puede extraer de este. Los conjuntos de datos con los que trabajarás en este curso son pequeños comparados con los "macrodatos" utilizados para observar las tendencias en las búsquedas en Internet, la investigación ambiental o la tecnología financiera. Grandes conjuntos de datos (billones o trillones de entradas) son difíciles de procesar usando una sola computadora y pueden requerir cómputo paralelo a través de múltiples sistemas; la escalabilidad se convierte en un problema porque la capacidad de cómputo de un sistema puede afectar a la forma en que los conjuntos de datos pueden ser procesados y almacenados.

:::::{for-you-to-do}
1. {ap-standard}`DAT-2.A`

   Estas preguntas son similares a las que verás en el examen AP CSP.

   {anchor}`self-check-1`

   ::::{self-check}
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

   {anchor}`self-check-2`

   ::::{self-check}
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

   {anchor}`self-check-3`

   ::::{self-check}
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

   {anchor}`self-check-4`

   ::::{self-check}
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
:::::
