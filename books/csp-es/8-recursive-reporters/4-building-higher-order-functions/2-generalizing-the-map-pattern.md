# Generalizar el modelo `mapear`

:::{learn}
**En esta página**, generalizarás el patrón del código que has estado explorando para conocer otros problemas en que este patrón de código puede aplicarse.
:::

Aquí hay una versión del código para cada bloque de la página anterior.

```{image} ../../../../img/8-recursive-reporters/plurals.es.png
:alt: "plurales (palabras){si(¿vacío?(palabras)){reportar(lista{})}sino{reportar(unir(elemento(1) de (palabras) (s) delante de (plurales(todas menos la primera(palabras))))}}"
:class: indent
```

:::{sidenote}
Tu bloque `palabra exagerada` puede verse muy diferente, pero aquí hay una versión:

![palabra exagerada (palabra){si(es (palabra) un (número)?){reportar(2*palabra)}; si(palabra=bueno){reportar(excelente)}; si(palabra=malo){reportar(terrible)}; si(palabra=me gusta){reportar(me encanta)}; si(palabra=no me gusta){reportar(lo odio)}; reportar(palabra)}](../../../../img/8-recursive-reporters/exaggerate-word.es.png)
:::

```{image} ../../../../img/8-recursive-reporters/squares.es.png
:alt: "raíz cuadrada(números){si(¿vacío?(números)){reportar(lista{})}sino{(elemento(1)de(números)*elemento(1)de(números)) delante de (raíz cuadrada(todos menos el primero(números))))}}"
:class: indent
```

```{image} ../../../../img/8-recursive-reporters/exaggerate-wordlist.es.png
:alt: "exagerar lista de palabras(palabras){si(¿vacío? (palabras)){reportar(lista vacía)}sino{reportar((exagerar palabra(elemento(1) de (palabras))) delante de (exagerar lista de palabras(todas menos la primera (palabras))))}}"
:class: indent
```

Los bloques `plurales`, `raíz cuadrada` y `lista de palabras exagerada` parecen casi idénticos. La única diferencia es la parte circular de arriba: la función particular que se aplica al `elemento 1 de` la lista de entrada. Aquí tienes una generalización del patrón:

```{image} ../../../../img/8-recursive-reporters/map-start.es.png
:alt: "definición de mapear sin la función de llamar: mapear (función) sobre (datos){si (¿vací? (datos)){reportar(lista vacío)} sino{reportar(() delante de (mapear(función) sobre(todos menos el primero (datos))))}}"
:class: indent
```

Pero, ¿qué ponemos en la primera ranura de entrada de `delante de`?

Hay dos pequeños detalles que tienes que aprender para terminar esta definición. La primera es que la entrada `función` tiene que ser un reportero. Ya sabe cómo configurar una entrada para que sea de un tipo específico. Establecer esto como reportero no es diferente:

```{image} ../../../../img/8-recursive-reporters/reporter-type.es.png
:alt: "declaración de tipo reportero"
:class: indent
```

La letra griega λ que aparece en el Editor de bloques junto a la palabra `función` en el óvalo naranja es un recordatorio de tipo, al igual que el ︙para las listas.

Ahora debes saber cómo aplicar la función al `elemento 1 de datos`. Busca el bloque `llamar` en la paleta Control y haz clic en su punta de flecha derecha para darle una segunda ranura de entrada. Luego complétalo así:

```{image} ../../../../img/8-recursive-reporters/map.es.png
:alt: "definición de mapear: mapear (función lambda) sobre (datos){si (¿vacío? (datos)){reportar(lista vacío)} sino{reportar((llamar(función) con entradas (elemento(1) de (datos))) delante de (mapear(función) sobre(todo menos el primero (datos))))}}"
:class: indent
```

¡Eso es todo! ¡Has escrito `mapear`, una función de orden superior!

El bloque `llamar` encuentra ranuras de entrada vacías en su entrada de función y las llena con los valores de entrada dados.

:::{take-note}
Las funciones de orden superior no son difíciles, una vez que comprendes la recursividad y cómo generalizar un procedimiento agregando una entrada. ¡No son nada del otro mundo de escribir! Y son muy potentes al usarlos.
:::

:::{for-you-to-do}
1. Reconstruye el bloque `exagerar` usando una llamada a `mapear`. ¿Qué le sucede a la función ayudante?

2. De vez en cuando surge un problema que no *exactamente* coincide con el modelo `mapear`, pero se parece. En ese caso, no puedes usar `mapear`, pero tu comprensión del patrón aún ayuda. He aquí un ejemplo:

   ```{image} ../../../../img/8-recursive-reporters/odds.es.png
   :alt: "elementos impares de (datos){si(¿vacío? (datos)){reportar(lista vacía)} sino{si(¿vacío? (todos menos el primero de (datos))){reportar(datos)} sino{ reportar((elemento(1) de (datos)) delante de (elementos impares de(todos menos el primero de (todos menos el primero de (datos)))))}}}"
   :class: indent
   ```

   Completa los espacios en blanco: este guion es como el patrón de mapear excepto por \_\_\_\_\_\_ (caso base) y \_\_\_\_\_ (en el caso recursivo).

3. Construye el bloque `emparejar`:

   ```{image} ../../../../img/8-recursive-reporters/pairup.es.png
   :alt: "emparejar(lista{salta, monte, video, juego}), reportar {saltamonte, montevideo, videojuego}"
   :class: indent
   ```
:::
