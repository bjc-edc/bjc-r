# Redundancia de red

:::{learn}
**En esta página**, aprenderás cómo el diseño de Internet es redundante (más de una ruta de aquí a allá) para garantizar la confiabilidad.
:::

{ap-standard}`CSN-1.B.5, CSN-1.B.7, CSN-1.E.3, CSN-1.E.4, CSN-1.E.5, CSN-1.E.6, CSN-1.E.7`

{anchor}`vocab-1`

:::{vocab}
:size: big

\: **Ruta**, **enrutamiento**, **escalabilidad**, **redundancia** y **tolerancia a fallas**

{ap-standard}`CSN-1.A.5, CSN-1.A.6, CSN-1.B.6, CSN-1.E.2, CSN-1.E.5`

- Una **ruta** (*path*) es una secuencia de dispositivos informáticos conectados directamente que conectan un emisor con un receptor.
- El **enrutamiento** (*routing*) es el proceso de encontrar una ruta desde el remitente hasta el receptor.
- La **escalabilidad** (*scalability*) es la capacidad de Internet para seguir funcionando a medida que crece.
- La **redundancia** (*redundancy*) es la inclusión de elementos de respaldo en caso de que una parte falle.
- La **tolerancia a fallas** (*fault tolerance*) es la capacidad de un sistema para solucionar problemas.
:::

:::{at-work}
```{image} ../../../../img/atwork/Thomas_David_Petite.jpeg
:alt: "foto de Thomas Petite"
:class: noshadow imageRight
:height: 200px
```

Thomas (David) Petite (nacido en 1956) es miembro de la Tribu Fond du Lac de los Chippewa del Lago Superior. David es conocido por su trabajo en dispositivos habilitados para conexiones inalámbricas. Es uno de los primeros inventores de las redes inalámbricas ad hoc, un tipo de red inalámbrica temporal y descentralizada que permite que todos los teléfonos móviles funcionen hoy en día. Sus inventos también fueron una fuerza impulsora detrás del desarrollo de lo que ahora se conoce como la "Red Inteligente", la cual monitorea y aprovecha el poder de los dispositivos habilitados para conexiones inalámbricas en una ubicación específica.

[Aprender más](https://en.wikipedia.org/wiki/Thomas_David_Petite)
:::

Dada la enorme cantidad de dispositivos en Internet y la realidad de que las piezas de un sistema complejo fallan en momentos inesperados (y a menudo en grupos de vecinos como toda una ciudad), Internet tuvo que diseñarse para ser *confiable*. Esto se logra construyendo muchas conexiones *redundantes* en los sistemas físicos de Internet. De esa forma, si falla parte de Internet, los datos pueden redirigirse a través de una *ruta* diferente. Y estos cambios en la ruta pueden ocurrir en tránsito porque el *enrutamiento* en Internet es dinámico; no se especifica de antemano. La creación de dicha redundancia puede requerir recursos adicionales (como computadoras y cables adicionales), pero también aumenta la *tolerancia a fallas* de Internet (capacidad para solucionar problemas) y ayuda a que Internet *escale* (se expanda) a más dispositivos y personas.

:::{for-you-to-do}
1. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) Describe lo que ocurre en esta animación.

   ```{image} ../../../../img/4-internet/redundancy.gif
   :alt: "Una red de nodos unidos por aristas, con un nodo emisor y un nodo receptor. El emisor es capaz de enviar un mensaje al receptor incluso cuando un nodo intermedio está dañado en la red, ya que el mensaje puede atravesar una ruta alternativa resaltando la redundancia de la red."
   :class: indent
   ```
:::

En la animación, un rayo golpea uno de los nodos. Hay muchas razones por las que un nodo puede fallar, como fallas en el suministro eléctrico, agotamiento del chip, etc. La otra cosa que puede suceder es que todos los nodos estén bien, pero las líneas verdes que unen los nodos, que representan las conexiones, podrían fallar (p. ej., un cable podría cortarse o desconectarse, ya sea accidentalmente o a propósito).

:::::{for-you-to-do}
2. {anchor}`self-check-1`

   ::::{self-check}
   ```{image} ../../../../img/4-internet/redundant-2.jpg
   :alt: "Gráfico de una red con un emisor y un receptor en cada extremo, y múltiples conexiones entre varios nodos entre ellos"
   :class: imageRight
   :height: 250px
   ```

   En este modelo de red, ¿cuál es el número *mínimo* de nodos (puntos de conexión) que pueden dejar de funcionar antes de que el emisor y el receptor no puedan comunicarse? (Aparte del remitente o el receptor, por supuesto).

   :::{choice} 1
   No hay nodos que sean vitales para el sistema. Elige cualquier nodo para que deje de funcionar, pero pueda encontrar otro camino.
   :::

   :::{choice} 2
   :correct:

   ¡Correcto! Si el nodo con seis conexiones cae y también cualquiera de los dos a su izquierda, el emisor y el receptor no pueden comunicarse.
   :::

   :::{choice} 3
   Intenta encontrar una cantidad menor de nodos que al dejar de funcionar interrumpan la comunicación.
   :::

   :::{choice} 4
   Intenta encontrar una cantidad menor de nodos que al dejar de funcionar interrumpan la comunicación.
   :::

   :::{choice} 5
   Intenta encontrar una cantidad menor de nodos que al dejar de funcionar interrumpan la comunicación.
   :::
   ::::

   {anchor}`self-check-2`

   ::::{self-check}
   ```{image} ../../../../img/4-internet/redundant-2.jpg
   :alt: "Gráfico de una red con un emisor y un receptor en cada extremo, y múltiples conexiones entre varios nodos entre ellos"
   :class: imageRight
   :height: 250px
   ```

   En el mismo modelo de red, ¿cuál es el número *máximo* de nodos que pueden fallar y aun así permitir que el remitente y el receptor se comuniquen?

   :::{choice} 10
   Dibuja un camino del remitente al receptor que aún funcione.
   :::

   :::{choice} 9
   Dibuja un camino del remitente al receptor que aún funcione.
   :::

   :::{choice} 8
   :correct:

   ¡Correcto! Si los cuatro nodos de la derecha y *también* los cuatro nodos de la izquierda fallan, los dos nodos restantes en el medio aún permitirán que el remitente y el receptor se comuniquen.
   :::

   :::{choice} 7
   Intenta encontrar una mayor cantidad de nodos que puedan dejar de funcionar sin impedir la comunicación.
   :::

   :::{choice} 6
   Intenta encontrar una mayor cantidad de nodos que puedan dejar de funcionar sin interrumpir la comunicación.
   :::
   ::::

3. {ap-standard}`CSN-1.E`

   ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)![Escribe tus ideas](../../../../img/icons/write-out-thoughts.es.png)

   1. Describe los beneficios de la tolerancia a fallas. ¿Qué tipo de problemas podrían surgir con la conexión de millones de dispositivos en todo el planeta que hacen necesario que Internet sea tolerante a fallas?
   2. ¿Qué características de Internet lo hacen tolerante a fallas?
   3. ¿De qué manera puede fallar Internet?
:::::
