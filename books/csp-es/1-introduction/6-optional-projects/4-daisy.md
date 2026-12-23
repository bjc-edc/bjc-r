# Diseño margarita

:::{learn}
**En este proyecto**, vas a escribir código para dibujar el diseño geométrico que aparece abajo, explorar sus variaciones y usarlo para dibujar diseños más complejos.

```{image} ../../../../img/1-introduction/Daisy_img/Daisy.png
:alt: "margarita"
:class: indent noshadow
:width: 242px
```
:::

:::::{for-you-to-do}
1. Reflexiona sobre cómo se creó este diseño. ¿Cuáles son los bloques de construcción fundamentales? ¿Cómo se organizan estos?

   ::::{endnote}
   Puedes ver la animación para tomar algunas ideas.

   :::{dropdown} la animación
   ```{image} ../../../../img/1-introduction/Daisy_img/DaisyAnimation.es.gif
   :alt: "Animación que muestra la creación del diseño margarita mediante la rotación de un círculo"
   :class: center indent
   :height: 400px
   ```
   :::
   ::::

2. Todo el diseño se compone de círculos. Entonces, lo primero que debes hacer es escribir código que creará un círculo. Para hacer esto, crea un bloque personalizado `dibujar círculo` utilizando la opción "Crear un bloque" del menú "Variables". Pista: Un polígono regular con 30 lados o más es una buena aproximación para un círculo.

3. Ahora que sabes dibujar un círculo, puedes generar el diseño de la margarita girando un poco tu personaje al final de cada círculo dibujado. En el diseño de arriba hay 24 círculos. ¿Cuánto debe girar el personaje cada vez que se dibuja un círculo para hacer un ciclo completo de 360° cuando todos los círculos están dibujados? Crea un bloque personalizado `dibujar margarita` para hacer esto.
:::::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Extiende tu código para que pueda crear los siguientes patrones.

   ```{image} ../../../../img/1-introduction/Daisy_img/DoubleDaisy.png
   :alt: "Dos margaritas"
   :class: indent
   :width: 240px
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/TrioDaisy.png
   :alt: "Triangulo de margaritas"
   :width: 240px
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/TripleDaisy.png
   :alt: "Tres margaritas"
   :class: indent
   :width: 240px
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/SixDaisy.png
   :alt: "Hexágono de margaritas"
   :width: 240px
   ```

2. Considera las siguientes variaciones en el color y el grosor del lápiz para el diseño margarita. Ten en cuenta que en el primer diseño, el color cambia dentro de cada círculo, mientras que en el segundo diseño, el grosor del lápiz cambia dentro de cada círculo. Estudia el código y explora sus propias variaciones.

   ```{image} ../../../../img/1-introduction/Daisy_img/penColor.es.png
   :alt: "Fija el color del lápiz en (abs de (dirección)/3.6)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/ColoredDaisy.png
   :alt: "Variación de color en margaritas"
   :class: indent
   :height: 250px
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/penSize.es.png
   :alt: "Fijar el tamaño del lápiz en (abs de ((dirección+180)/30)"
   :class: indent
   ```

   ```{image} ../../../../img/1-introduction/Daisy_img/VariedThicknessDaisy.png
   :alt: "Variación del grosor del lápiz en margaritas"
   :class: indent
   :height: 250px
   ```

3. Crea tus propias variaciones del diseño margarita y compártelas con tus compañeros de clase.
:::
::::
