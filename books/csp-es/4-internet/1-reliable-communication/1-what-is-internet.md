# ¿Que es Internet?

:::{learn}
**En esta práctica de laboratorio**, aprenderás cómo funciona Internet.

**En esta página**, aprenderás los conceptos básicos de qué es Internet, qué es lo más importante acerca de cómo funciona y qué significa almacenar información en "la nube".
:::

{ap-standard}`CSN-1.B.1 (minus "open"), CSN-1.D.1, CSN-1.D.2, CSN-1.D.3`

{anchor}`vocab-1`

:::{vocab}
:size: big

\: **La Internet**, **red informática**, **sistema informático**, **dispositivo informático** y **World Wide Web**

- **La Internet** es una red informática que utiliza protocolos abiertos para estandarizar la comunicación. Se requiere un *dispositivo informático* conectado a un dispositivo conectado a Internet para acceder a Internet.

  - {ap-standard}`CSN-1.A.1, CSN-1.A.2, CSN-1.A.3, CSN-1.A.4, CSN-1.B.1, CSN-1.B.2, CSN-1.D.1, CSN-1.D.3`

    Una **red informática** (*computer network*) es un *sistema informático* interconectado que es capaz de enviar o recibir datos.

  - Un **sistema informático** (*computing system*) es un grupo de *dispositivos informáticos* y programas que trabajan juntos para un propósito común.

  - Un **dispositivo informático** (*computing device*) es un objeto físico que puede ejecutar un programa, como computadoras, tabletas, teléfonos celulares y sensores inteligentes.

- **World Wide Web** es un sistema de páginas, programas y archivos vinculados que utiliza Internet.
:::

La gente habla como si "Internet" y "World Wide Web" fueran lo mismo, pero no lo son. *Internet* es una red de dispositivos informáticos independientes pero conectados repartidos por todo el mundo. *World Wide Web* es la colección de documentos de sitios web interrelacionados que puedes ver con un navegador web escribiendo una dirección como [https://snap.berkeley.edu/snap/snap.html](https://snap.berkeley.edu/snap/snap.html). La mayoría de las páginas web están escritas con HTML (Lenguaje de marcado de hipertexto) y su navegador las interpreta mediante HTTP (Protocolo de transferencia de hipertexto).

Internet es más general que World Wide Web. También admite correo electrónico, aplicaciones móviles, mensajes de texto (también conocido como SMS o servicio de mensajes cortos), transferencias de archivos y muchas otras formas en que se comunican las computadoras.

:::{for-you-to-do}
1. {ap-standard}`CSN-1.D (in #1)`

   {ap-standard}`CSN-1.D (in #1)`

   ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)![Escribe tus ideas](../../../../img/icons/write-out-thoughts.es.png)\
   ¿Cuál es la diferencia entre Internet y World Wide Web?
:::

{ap-standard}`IOC-1.B.1`

World Wide Web ha crecido mucho más allá de su propósito original, que era el intercambio rápido y fácil de información dentro de la comunidad científica. La expansión de la Web para incluir cosas como compras en línea y blogs personales fue una *consecuencia no deseada* de la tecnología.

{ap-standard}`CSN-1.B.1 ("open" part), CSN-1.E.1`

```{image} ../../../../img/4-internet/redundant-2.jpg
:alt: "Gráfico de una red con un emisor y un receptor en cada extremo, y múltiples conexiones entre varios nodos entre ellos"
:class: imageRight
:height: 250px
```

## ¿Cómo funciona Internet?

Internet es una red masiva de computadoras que facilitan la comunicación en todo el mundo. Funciona porque está diseñada para ser tolerante a fallas (capaz de funcionar incluso si falla parte de la red) y utiliza protocolos (un tipo de abstracción) para enrutar y transmitir datos:

- Internet es tolerante a fallas porque es una **red redundante**. Existen *múltiples vías* entre sus conexiones físicas para crear *redundancia*. Incluso si una ruta no está disponible, todavía hay otra forma de transmitir un mensaje del remitente al receptor (como se muestra a la derecha). El software en los puntos de conexión sabe cómo redirigir los datos si falla una conexión.
- Los datos se transmiten a través de **protocolos abiertos**. Los protocolos *estandarizan* la comunicación, por lo que todos los datos se envían según las mismas reglas para enviar y recibir datos. Estos protocolos son *abiertos* (disponibles para que los use cualquier persona) para garantizar que cualquiera pueda crear sistemas que se conecten a Internet.

Sin embargo, Internet no es solo una red de computadoras. Es una *red de redes*. Los puntos de conexión entre redes se denominan **enrutadores**, dispositivos de red que enrutan el tráfico entre subredes en Internet. La comprensión de la información ocurre en el equipo de destino.

:::{sidenote}
Imagen de [(Dientes de león digitales: La floración de la investigación en redes) Escuela de Ingeniería Jacobs de la UC San Diego (en inglés)](http://jacobsschool.ucsd.edu/news/news_releases/release.sfe?id=685).
:::

{anchor}`vocab-2`

:::{vocab}
:size: big

\: **Enrutador** y **proveedores de servicios de Internet (ISP)**

- Un **enrutador** (*router*) es una computadora que pasa información de una red a otra.

  Tu computadora probablemente usa un enrutador que está en algún lugar de tu hogar para conectarse a tu proveedor de servicios de Internet.

- Los **proveedores de servicios de Internet** (*Internet Services Providers* o ISPs, por sus siglas en inglés) son empresas que venden acceso a Internet a hogares e instituciones.

  Las computadoras conectadas a Internet y las conexiones entre ellas no pertenecen a ninguna organización. Diferentes proveedores proporcionan Internet a diferentes comunidades. Y, por lo general, dentro de una gran organización (como una universidad), las conexiones a Internet las proporciona la propia organización.
:::

[<img src="../../../../img/4-internet/network-of-networks.jpg" alt="Gráfico similar a un diente de león de Internet de la Escuela de Ingeniería Jacobs de la UC San Diego," class="indent noshadow" height="512">](http://jacobsschool.ucsd.edu/news/news_releases/release.sfe?id=685)

:::{for-you-to-do}
2. ```{image} ../../../../img/icons/talk-with-your-partner.es.png
   :alt: "Habla con tu compañero"
   :class: imageRight
   ```

   ¿Por qué el gráfico de Internet parece una maraña en el interior con fuegos artificiales en el exterior?

3. Analiza cómo se relaciona esta forma con la manera en que las personas se conectan a Internet (a través de un *proveedor de servicios de Internet*, etc.). Escribe una breve descripción y/o explícasela a otra persona.

4. {ap-standard}`CSN-1.A`

   ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png) ![Escribe tus ideas](../../../../img/icons/write-out-thoughts.es.png) Describe cómo se conectan los dispositivos informáticos en una red.
:::

## ¿Qué es la nube?

{anchor}`vocab-3`

:::{vocab}
:size: big

\: **Ancho de banda** y **la nube**

- {ap-standard}`CSN-1.A.7, CSN-1.A.8`

  El **ancho de banda** (*bandwidth*) es la cantidad máxima de datos que se pueden enviar en un tiempo fijo (para datos digitales, se mide en bits por segundo). Un ancho de banda más alto es mejor porque los datos viajarán más rápido.

- Almacenar datos en **la nube** (*the cloud*) significa almacenarlos en *algún lugar* en Internet, pero no sabes dónde. El proveedor de servicios en la nube (Google, Dropbox, Amazon, Snap!, etc.) administra la ubicación donde realmente se almacenan los datos.
:::

En los primeros días de Internet, el *ancho de banda* era lento, por lo que la gente no podía enviar videos (solo texto e imágenes pequeñas). En ese entonces, las computadoras eran enormes y caras, por lo que la gente iba a un centro de cómputos para hacer sus cálculos. Sin embargo, a medida que la tecnología se hizo más pequeña y más eficiente, estos centros se volvieron menos importantes porque las personas podían hacer cálculos en dispositivos informáticos personales.

Sin embargo, más recientemente, ciertos tipos de cómputos (como las búsquedas en la web y el reconocimiento de voz) requieren más poder de cómputo y, en cambio, estas tareas se envían a enormes "granjas de computadoras" donde decenas de miles de computadoras trabajan juntas en un problema. Estas granjas de computadoras, en conjunto, se conocen como *la nube*. Has estado usando la nube a lo largo de este curso: todos tus proyectos Snap! están almacenados en ella. Todavía usas la computadora en tu escritorio, pero algunos de los programas se ejecutan en la nube.

:::{endnote}
Cuando guardas tus proyectos de Snap! en tu cuenta, estos no se almacenan en tu computadora local, sino en la nube; por eso tienes que iniciar sesión para acceder a ellos. De manera similar, si usas Google Drive o Dropbox, todos esos archivos se almacenan en la nube. Y si usas un servicio de correo electrónico basado en la web (como Gmail o Yahoo), tus correos electrónicos también se almacenan en la nube.
:::

:::::{for-you-to-do}
5. {anchor}`self-check-1`

   ::::{self-check}
   ¿Cuál de las siguientes ***no*** es una ventaja de almacenar datos usando la *computación en la nube?*?

   :::{choice} Previene la pérdida de datos debido al mal funcionamiento de la computadora personal del usuario.
   Es una de las principales ventajas de la computación en la nube.
   :::

   :::{choice} Fácil de escalar desde el uso individual hasta la implementación por parte de grandes empresas.
   Es una de las principales ventajas de la computación en la nube.
   :::

   :::{choice} Tiene potencial para ser amigable con el medio ambiente debido a que muchos usuarios comparten eficientemente grandes sistemas y recursos.
   Es una de las principales ventajas potenciales de la computación en la nube.
   :::

   :::{choice} Seguridad y privacidad mejoradas con respecto al almacenamiento de datos en una computadora personal.
   :correct:

   Correcto. Con la computación en la nube, está confiando tus a otra persona.
   :::
   ::::
:::::
