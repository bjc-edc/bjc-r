# Análisis de datos

:::{learn}
**En esta página**, realizarás y responderás a preguntas más exigentes sobre tu conjunto de datos y aprenderás nuevas herramientas.
:::

{ap-standard}`DAT-2.D.4`

Puedes hacer preguntas acerca de un subconjunto específico de datos *filtrándolos* usando el bloque `mantener`. El filtro es una poderosa técnica para encontrar información y reconocer patrones en los datos. Por ejemplo, te puede ayudar a responder preguntas como "¿Cuál es el promedio de millas por galón (MPG) o kilómetros por litro (KPL) *solo para los carros de marca Subaru* de esta base de datos?"

```{image} ../../../../img/5-algorithms/average-mpg-of-subarus-reporting.es.png
:alt: "Promedio de (columna (1) de la tabla (manteniendo elementos (campo (12) del registro 'ranura de entrada de lista vacía' = Subaru) de los datos de la tabla (carros))) que reporta 19.49..."
:class: indent
```

Columna 12 es la "Marca" del carro, así que `mantenemos` todos los elementos de los {var}`carros` donde el elemento 12 sea igual a Subaru. Luego, tomamos la columna 1 de eso (corresponde a "MPG en ciudad") y tomamos el promedio de esos valores.

:::::{endnote}
Nota que hay muchos dígitos en la respuesta anterior. ¿Cuántos dígitos hay en las MPG de cada carro? Una regla importante en la ciencia de los datos es no reclamar más precisión en un resultado que la que se garantiza con los datos dados, por lo que esta respuesta debe redondearse a 19.

Puedes encontrar que las expresiones con muchas llamadas a funciones anidadas son más fáciles de construir usando el bloque `tubería`. ¿Cómo se vería esto usando el bloque `tubería`?

::::{dropdown} ¿Cómo se vería esto usando el bloque `tubería`?
Puedes utilizar la función de `tubería` de la biblioteca "Análisis de distribución de frecuencia" para trabajar a través del análisis de datos una función a la vez:

:::{comment}
BH, please review revised alt/title text on this image. --MF, 6/27/19
:::

```{image} ../../../../img/5-algorithms/pipe-cars-reporting.es.png
:alt: "tubería (datos de tabla (automóviles)) → (mantener elementos (campo (12) de registro 'ranura de entrada de lista' = Subaru) de 'ranura de entrada de lista') (columna (1) de tabla ()) (promedio de ()) reporta 19.49..."
:class: indent
```

La función `tubería` envía los `datos de la tabla (`{var}`carros``)` a través del filtro `mantener` para obtener solo los carros de la marca Subaru, a través de la `columna (1) de tabla` se obtiene solo el valor de "MPG en ciudad" para esos carros, y finalmente a través del`promedio` se obteniene el promedio de los valores de MPG de los carros de marca Subaru.

Recuerda que los espacios de entrada vacíos en cada función se llenan con la salida de la función anterior (o el conjunto de datos de inicio en el caso de la primera función): Los espacios vacíos de la función `mantener`&nbsp; son ocupados por los `datos de la tabla (`{var}`carros``)`; los espacios vacía de la `columna (1) de la tabla` son ocupados por la salida de `mantener`; y el espacio vacía de entrada de `promedio` es completada con la salida de la `columna (1) de la tabla`. Es como un tubo de piezas conectadas entre sí; los datos van en un extremo y funcionan a través de cada función, procesando un nuevo valor en cada paso.
::::
:::::

:::::{for-you-to-do}
1. Abre tu proyecto U5L4-ProcesamientoDeDatos si aún no está abierto.

2. :::{sidenote}
   Aprendiste a cargar bibliotecas y exportar/importar bloques en [Unidad 2 Laboratorio 4 Página 2: Crear una biblioteca matemática](../../2-complexity/4-making-computers-do-math/2-math-predicates.md).
   :::

   Añade las herramientas que necesitarás para este proyecto:

   1. Descarga el "Análisis de distribución de frecuencia" de la biblioteca... opción en Snap! Archivo menú (<img src="../../../../img/1-introduction/file_button.png" alt="Botón de menú Archivo" height="1.6em">).
   2. Importa los bloques `máximo de lista`, `mínimo de lista`, `suma de lista` y `promedio de lista` de tu proyecto U2L4-HerramientasMatemáticas.

3. {ap-standard}`DAT-2.D`

   ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) Determina una pregunta que puedes responder **mira una sola columna de una *porción*** de tu base de datos, y luego construye el código para responder a esa pregunta. Puedes anidar tu función o utilizar `tubería`. (¡O intenta ambos!)

   ::::{endnote}
   :::{dropdown} Haz clic para ver preguntas de ejemplo para preguntar sobre una parte de una sola columna.
   - ¿Cuál es el promedio de MPG en la ciudad de los carros de marca *Volvo* en esta base de datos? (Necesitas `promedio`.)
   - ¿Cuál es el año del carro *Honda* más antiguo en esta base de datos? (Necesitas `minímo`.)
   - ¿Cuántos carros del año *2009* tienen transmisión manual en esta base de datos?

   Observa que la columna que usas para filtrar los datos (como el año) no tiene que ser la columna sobre la que estás preguntando (como la transmisión).
   :::
   ::::
:::::

Algunas veces, quieres mantener un subconjunto de tus datos (como "¿Qué carros se fabricaron en el 2010?"), pero otras veces, solo quieres un elemento que coincida con tus requerimientos (como "¿Qué carro se fabricó en el 2010?"). Snap! tiene una función de orden superior <img src="../../../../img/blocks/find-first.es.png" alt="primer elemento donde () en &#x27;ranura de entrada de lista&#x27;" class="nopadtb">que funciona similar a `mantener`, pero solo reporta el primer elemento que encuentra.

::::{endnote}
`Primer elemento donde` equivale a `elemento (1) de (mantener)`. Hay una función de order superior como `mantener`, `mapear` y `combinar` porque toma una función (un predicado) como entrada.

:::{todo}
Images need alt/title text. --MF, 6/27/19
:::

:::{dropdown} Haz clic para ver un ejemplo de `mantener` vs. `primer elemento donde`.
![mantener los elementos donde (campo (16) de registro = 2010) de (datos de tabla (carros)) reportando una tabla con 1789 filas de registros de carros](../../../../img/5-algorithms/keep-cars-2010.es.png) ![primer elemento donde (campo (16) de registro = 2010) en (datos de tabla (carros)) reportando un solo registro, una lista de 18 elementos de un BMW X5 M SUV de 2010](../../../../img/5-algorithms/find-first-car-2010.es.png)
:::
::::

{ap-standard}`DAT-2.D.6`

Puedes acceder a los datos o modificarlos para crear nueva información utilizando:

- `Mapear` para transformar cada elemento de una base de datos (por ejemplo, duplicar cada elemento de una lista, o extraer el correo electrónico de los padres de cada registro del estudiante).
- `Mantener` o `primer elemento donde` para filtrar la base de datos (por ejemplo, mantener solo los números positivos de una lista, o mantener solo los estudiantes que se inscribieron en la orquesta dentro de un registro de todos los estudiantes).
- `Combinar` para combinar o comparar datos de alguna manera (por ejemplo, sumando una lista de números, o encontrando al estudiante que tiene el mayor promedio de notas).
- Herramientas de visualización para presentar el conjunto de datos en un diagrama, gráfico u otra representación visual (por ejemplo utilizando un `histograma`, el cual aprenderás en la siguiente página).

:::{for-you-to-do}
4. {ap-standard}`DAT-2.D`

   ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner-mini.png) Pregunta y responde a una consulta que puedes resolver mirando una sola columna de una parte de tu base de datos y **examinando solo el primer elemento que coincida**. Crea el código para responder a tu pregunta.

5. ```{image} ../../../../img/icons/save-now.es.png
   :alt: "Guarda tu trabajo"
   :class: imageRight
   ```

   ![Escribe tus ideas](../../../../img/icons/write-out-thoughts-mini.png)Escoge una innovación computacional que utiliza una gran cantidad de datos. Escribe sobre qué tipo de datos utiliza, de dónde proceden esos datos y cómo la aplicación los transforma para extraer información.
:::
