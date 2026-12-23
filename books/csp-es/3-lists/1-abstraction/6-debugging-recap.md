# Depuración en resumen

:::{learn}
**En esta página**, revisarás lo que has aprendido sobre la depuración en Snap!.
:::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Depuración**

La **depuración** (*debugging*) es el arte de identificar errores en los programas informáticos y corregirlos.
:::

## Consejos

:::{at-work}
```{image} ../../../../img/atwork/Grace_Hopper.jpg
:alt: "fotografía de Grace Hopper"
:class: noshadow imageRight
:height: 200px
```

Grace Hopper (1906-1992) fue una contralmirante de la Marina de los Estados Unidos y pionera de la programación informática. Es mejor conocida por sus contribuciones pioneras a la programación de computadoras, el desarrollo de software y el diseño e implementación de lenguajes de programación.

[60 Minutos: Grace Hopper](https://www.youtube.com/watch?v=1LR6NPpFxw4)

Uno de los primeros casos de "depuración" fue cuando una polilla real quedó atrapada dentro de una computadora con la que Grace Hopper estaba trabajando en 1947. Aquí hay una página de su cuaderno con la polilla pegada.

![Foto del primer caso actual de error encontrado, lugar: Mark II Aiken Relay Calculator, Harvard, 1947](../../../../img/2-complexity/Debugging/first-computer-bug.jpg)
:::

- **Trata de escribir un código elegante.** Si estás escribiendo una prueba de capitales de estado, necesitarás almacenar cada estado y capital en tu programa, pero si estás escribiendo una prueba de multiplicación, puedes hacer que la computadora calcule las respuestas. Aprovecha la estructura natural del problema que estás resolviendo.

- {ap-standard}`AAP-2.B.7`

  **Usa la abstracción** para ocultar la complejidad. Aísla algunos detalles en un bloque personalizado y haz que funcione correctamente. Luego usa esa abstracción como si estuviera integrada en Snap!. La abstracción te permite construir y probar partes de tu código por separado; hace que tu código sea más legible. Si no puedes ver un guion completo en tu pantalla de inmediato, es hora de detenerse y organizar tu código.

- **No elimines tu proyecto y comiences de nuevo.** Esto suena obvio cuando lo ves escrito, pero los estudiantes de programación a veces se enojan con sus errores. Recuerda que si tienes un programa con 20 bloques y uno de los 20 tiene un error, entonces tu programa es 95% correcto.

- Cómo encontrar un error:

  - **Reproduce el problema** para estar seguro de que sabes cómo recrearlo. Esto te ayudará a saber cuándo lo has arreglado.
  - **Aísla la pieza de código que produce el error.** Prueba partes de tu código por separado para saber qué funciona y qué no.
  - **Identifica la causa específica del error** dentro de ese código. *¿Por qué* ese código está haciendo algo incorrecto?
  - **Siempre prueba tu código con diferentes entradas.** Busca casos extremos: ¿Qué sucede si la entrada es realmente grande, cero, negativa o un decimal? ¿Qué pasa si el usuario escribe algo que no esperas? ¿Qué ocurre si el usuario hace clic en otro lugar?

- **No agregues código para evitar un error.** De hecho, no edites ningún código con errores (excepto para agregar código de depuración temporal) hasta que comprendas el problema; luego *elimina* el error. Piensa: "Depura por resta, no por suma".

- **No seas duro contigo mismo.** *Todo el mundo* tiene errores en sus programas; es parte de la programación.

- **Si funciona, es correcto.** No es necesario que le preguntes a tu profesor "¿Es esto correcto?" La computadora te dirá si tu solución es correcta; puede que haya más de una solución.

- **Mantente abierto a nuevas ideas.** Especialmente si aprendiste a programar antes de este curso, algunas de las ideas de este curso pueden parecerte extrañas, como el uso de funciones de orden superior en lugar de bucles. Uno de los objetivos de BJC es presentarte diferentes formas de organizar un programa que acortan el código y reducen la aparición de errores.

- **¡Ama tus errores!** Plantean un rompecabezas interesante. A veces, su comportamiento incorrecto sugiere otro proyecto:

  ```{image} ../../../../img/2-complexity/love-bug.png
  :alt: "errores en giros con triángulos que se transforman en una estrella por medio de la repetición"
  :class: indent noshadow
  :width: 460px
  ```

:::{for-you-to-do}
```{image} ../../../../img/icons/talk-with-your-partner.es.png
:alt: "Habla con tu compañero"
:class: imageRight
```

1. ¿Cuál de estos consejos te habría ayudado a depurar uno de tus proyectos? Elige uno y dialoga sobre tu experiencia con tu compañero.
2. Elige uno de estos consejos que no tenga sentido para ti e intenta averiguar por qué lo incluimos.
:::

## Herramientas de depuración y organización de Snap!

- :::{sidenote}
  :size: big

  Aprendiste sobre

  - `Pausar todo` en [Unidad 1 Laboratorio 3, Página 5: Usar el `molinete` para crear un `polígono`](../../1-introduction/3-drawing/5-remix-your-pinwheel.md)
  - `Decir` en [Unidad 1 Laboratorio 3, Página 2: Ángulos y giros](../../1-introduction/3-drawing/2-exploring-snap-drawing-motion.md)
  - **Pasos visibles** en [Unidad 1 Laboratorio 3, Página 1: Explorar el movimiento](../../1-introduction/3-drawing/1-exploring-motion.md)
  - **Mostrar variables** en [Unidad 2 Laboratorio 1, Página 3 Depuración y ampliación del juego de adivinanzas](../../2-complexity/1-variables-games/3-debugging-extending.md)
  - **Comentar en Snap!** en [Unidad 1 Laboratorio 3 Página 3: Bloques con entradas](../../1-introduction/3-drawing/3-blocks-with-inputs.md)
  - **Organización del código** en [Unidad 1 Laboratorio 3, Página 4: Modificar tu molinete](../../1-introduction/3-drawing/4-modify-your-pinwheel.md)
  :::

  ![pausar todo](../../../../img/2-complexity/Debugging/pause-all-block.es.png) Coloca pausas en tu código para que puedas recorrer el código a tu propio ritmo.

- ![decir por](../../../../img/2-complexity/Debugging/say-for-secs-block.es.png) Puede brindarte información sobre el estado de tu programa mientras se está ejecutando.

- **Pasos visibles** (<img src="../../../../img/2-complexity/visible-stepping.png" alt="Botón de pasos visibles con dos huellas" class="nopadtb">) te permite controlar la rapidez con la que Snap! recorre los bloques de tu código.

- Formas de mostrar los valores de variables y atributos de un objeto:

  - **Al hacer clic en un reportero** se mostrará el valor de una variable o atributo de un objeto.
  - **Marcando la casilla junto a una variable en la paleta** (<img src="../../../../img/2-complexity/var-check.es.png" alt="Casilla de variable marcada" width="82">) también mostrará el valor de esa variable o atributo del objeto.
  - **![mostrar variable](../../../../img/blocks/show-variable.es.png)** te permite hacer el equivalente a marcar la casilla de las variables de secuencia de comandos, las cuales no están en la paleta.

- **Los comentarios** te permiten documentar tu programa.

- La opción **"Bloques no utilizados..."** en el menú de Archivo de Snap! eliminará los bloques que ya no necesitas. Esto suele ser útil cuando has cargado una biblioteca, pero solo necesitas uno o dos bloques de esta.

- La opción **"limpiar"** en el menú del botón derecho (o control-clic en una Mac) del fondo del área de secuencias de comandos reubicará las secuencias de comandos en la página para que no se superpongan.

- {ap-standard}`AAP-1.A.2`

  **Snap! te permite usar más de una palabra en el nombre de un bloque o variable**. Algunos programadores intentan ahorrar tiempo nombrando todas sus variables {var}`x`, pero si se olvidan y llaman a una *segunda* variable {var}`x`, esto puede generar errores. Para que tus programas sean más fáciles de entender y depurar, puedes usar nombres significativos, como {var}`posición horizontal`, en su lugar.
