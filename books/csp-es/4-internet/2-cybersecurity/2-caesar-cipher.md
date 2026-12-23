# Proyecto de cifrado César

:::{todo}
Brian, I added "initials part deux" as an ITIT on this page. See below. Is it too much for an ITIT? Should it be a TIF? I can't decide. If you like it, please add it to the solutions file and *only then* cut this comment. If you don't, please revise it or cut it. --MF, 7/4/20
:::

:::{learn}
**En esta página**, programarás un procedimiento de cifrado por turnos para cifrar/descifrar texto.
:::

Las computadoras almacenan los caracteres del teclado (letras mayúsculas y minúsculas, signos de puntuación, espacios, dígitos, símbolos, etc.) como números llamados Unicode. Esta tabla muestra el Unicode para algunos de los caracteres del teclado:

::::{div}
:class: unicode-tables

:::{div}
:class: bjc-table table-striped table-bordered table-condensed text-center unicode-table

| Código | Carácter | Código | Carácter | Código | Carácter |
| --- | --- | --- | --- | --- | --- |
| 32 | (espacio) | 48 | 0 | 64 | @ |
| 33 | ! | 49 | 1 | 65 | A |
| 34 | " | 50 | 2 | 66 | B |
| 35 | # | 51 | 3 | 67 | C |
| 36 | \$ | 52 | 4 | 68 | D |
| 37 | % | 53 | 5 | 69 | E |
| 38 | & | 54 | 6 | 70 | F |
| 39 | ' | 55 | 7 | 71 | G |
| 40 | ( | 56 | 8 | 72 | H |
| 41 | ) | 57 | 9 | 73 | I |
| 42 | \* | 58 | : | 74 | J |
| 43 | + | 59 | ; | 75 | K |
| 44 | , | 60 | \< | 76 | L |
| 45 | - | 61 | = | 77 | M |
| 46 | . | 62 | > | 78 | N |
| 47 | / | 63 | ? | 79 | O |
:::

:::{div}
:class: bjc-table table-striped table-bordered table-condensed text-center unicode-table

| Código | Carácter | Código | Carácter | Código | Carácter |
| --- | --- | --- | --- | --- | --- |
| 80 | P | 96 | \` | 112 | p |
| 81 | Q | 97 | a | 113 | q |
| 82 | R | 98 | b | 114 | r |
| 83 | S | 99 | c | 115 | s |
| 84 | T | 100 | d | 116 | t |
| 85 | U | 101 | e | 117 | u |
| 86 | V | 102 | f | 118 | v |
| 87 | W | 103 | g | 119 | w |
| 88 | X | 104 | h | 120 | x |
| 89 | Y | 105 | i | 121 | y |
| 90 | Z | 106 | j | 122 | z |
| 91 | \[ | 107 | k | 123 | { |
| 92 | \\ | 108 | l | 124 | \| |
| 93 | \] | 109 | m | 125 | } |
| 94 | ^ | 110 | n | 126 | \~ |
| 95 | \_ | 111 | o | 127 | `DEL` (Eliminar) |
:::
::::

El bloque `unicode de` reporta el número que se usa para un carácter en particular:

```{image} ../../../../img/4-internet/img_CaesarCipher/SnapUnicode1.es.png
:alt: "unicode de (a) reporta '97'"
:class: indent
```

El bloque `unicode como letra` reporta el carácter que representa un número Unicode determinado:

```{image} ../../../../img/4-internet/img_CaesarCipher/SnapUnicode2.es.png
:alt: "Unicode (65) como letra que reporta 'A'"
:class: indent
```

::::::{for-you-to-do}
1. Experimenta con los bloques `unicode de` y `unicode como letra`. Intenta cambiar una palabra a Unicode, dígaselo a un amigo y luego pídele que lo vuelva a convertir en una palabra.

2. En el papel, usa un cifrado de desplazamiento para cifrar y descifrar un mensaje corto para tener una idea de cómo funciona este cifrado.

3. Escribe un procedimiento de cifrado César que funcione para *cualquier texto de entrada* y *cualquier valor de cambio*.

   :::::{endnote}
   ::::{dropdown} ¿Por qué vemos caracteres como **= ? @ # ^ \* {** o **\~** ?
   Puedes suponer con seguridad que desplazar cualquier conjunto de caracteres de texto a una distancia razonable dará como resultado un conjunto de caracteres imprimibles, que pueden incluir caracteres no alfanuméricos (ni letras ni dígitos).

   Por ejemplo, si usamos un turno de 4 para cifrar:

   :::{div}
   :class: indent

   ***La invasión de Normandía es el 6 de junio de 1944.***
   :::

   se vuelve:

   :::{div}
   :class: indent

   ***Mrzewmsr\$sj\$Rsvqerh}\$mw\$sr\$:\$Nyri\$5=88***
   :::

   - ¿Qué carácter en el texto cifrado (la versión codificada) representa un espacio en el texto sin formato?
   - En este código, 1 se convierte en 5 y 4 se convierte en 8, mostrando claramente el cambio de 4. ¿En qué se convierte 9?
   ::::

   :::{dropdown} ¿Qué sucede si al texto descifrado le faltan algunas letras?
   Si copias tu mensaje encriptado con un método que no sea copiar y pegar (por ejemplo, escribiéndolo a mano o en un teléfono), algunos caracteres pueden desaparecer de tu mensaje. Esto se debe a que algunos de los caracteres Unicode después del 126 son caracteres de impresión que simbolizan cosas como "eliminar". Estos caracteres no se mostrarán en Snap!, por lo que no puedes copiarlos a mano, pero si usas copiar y pegar, Snap! sabe que están ahí. En el ejercicio A de Llevándolo más lejos, puedes desarrollar un método de encriptación que evite este problema.
   :::
   :::::

4. Ahora prueba tu trabajo. Acuerda con tu compañero un valor de cambio para el cifrado. Luego usa tu programa para encriptar un mensaje secreto y enviarlo por correo electrónico a tu compañero. Luego, deje que tu compañero descifre tu mensaje usando el programa para invertir el cambio.

   :::{endnote}
   Puedes extraer los mensajes cifrados de la interfaz de Snap! haciendo clic derecho en la variable que contiene el mensaje cifrado y seleccionando la opción "Exportar" que descargará un archivo de texto a su computadora que luego podrá copiar/pegar.

   ```{image} ../../../../img/4-internet/img_CaesarCipher/Export.es.png
   :alt: "opción de exportación"
   :class: indent
   :width: 350px
   ```
   :::
::::::

:::::{if-time}
5. Mejora tu bloque `iniciales` de tu proyecto U3L2-ListaDeContactos para que encuentre las iniciales de una persona con un nombre que contenga un guion como Alexandria Ocasio-Cortez.

   ```{image} ../../../../img/4-internet/initials-reporting-aoc.es.png
   :alt: "iniciales de (Alexandria Ocasio-Cortez) reporta AOC"
   :class: indent
   ```

   ::::{endnote}
   :::{dropdown} Haz clic para obtener algunos consejos sobre cómo mejorar tu bloque de iniciales.
   Hay varias formas de resolver este problema. Las dos formas siguientes requieren funciones de orden superior. (Puedes revisar las funciones de orden superior `mapa`, `mantener` y `combinar` en [Unidad 3 Laboratorio 2 Página 5: Transformar cada elemento de la lista](../../3-lists/2-contact-list/5-mapping-over-list.md#hofreview).)

   - Una forma es utilizar el bloque `unicode` para seleccionar todas las letras mayúsculas en lugar de dividir por saltos de palabra.

     - Si quieres usar Unicode, probablemente necesitarás construir o importar un bloque como `¿está entre?` de tu proyecto U2L4-BibliotecaMatemática para verificar qué valores Unicode son letras mayúsculas. (Aprendiste sobre exportar e importar bloques en [Unidad 2 Laboratorio 4 Página 2: Crear una biblioteca matemática](../../2-complexity/4-making-computers-do-math/2-math-predicates.md).)

   - Otra forma es usar el bloque `separar` para comprobar si hay guiones, así como para comprobar si hay espacios entre palabras.

     - Si deseas utilizar `separar`, ten en cuenta que la segunda entrada para `separar` puede ser el carácter que necesitas utilizar como separador de palabras. (Aprendiste sobre `separar` en [Unidad 3 Laboratorio 2 Página 5: Transformar cada elemento de la lista](../../3-lists/2-contact-list/5-mapping-over-list.md).)
   :::
   ::::
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Implementa una versión del cifrado César que no solo cambie los caracteres, sino que también los envuelva alrededor del alfabeto cuando se alcance el final del alfabeto. Es posible que necesites restringir tu alfabeto al conjunto de caracteres imprimibles que se muestra arriba en la tabla Unicode.
2. Investiga un poco sobre otros tipos de cifrados utilizados históricamente. Lee especialmente sobre el cifrado Vigenere, que se usó ampliamente para comunicar información confidencial durante la Segunda Guerra Mundial.
3. Crea tu propio esquema de cifrado/descifrado e impleméntelo en Snap!.
:::
::::
