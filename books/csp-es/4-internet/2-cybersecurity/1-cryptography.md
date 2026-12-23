# Criptografía

:::{learn}
**En esta práctica de laboratorio**, aprenderás sobre los riesgos de seguridad en Internet y cómo se pueden codificar los datos para protegerlos.

**En esta página**, experimentarás con diferentes formas de codificar y decodificar un mensaje y aprenderás un método simple de encriptación simétrica.
:::

:::{for-you-to-do}
1. Escribe un mensaje secreto para enviar a un compañero. Inventa alguna forma de codificar el mensaje. Luego entrega el mensaje *codificado* a tu compañero.
2. Tu compañero te dará un mensaje codificado. Cuando lo recibas, intenta decodificarlo. ¿Qué estrategias estás usando para decodificarlo?
3. ![Hablen con otra pareja](../../../../img/icons/talk-with-another-pair-mini.png)Con otra pareja de estudiantes, comparen los métodos que usaron para codificar sus mensajes. ¿Alguien pudo descifrar su mensaje? ¿Cómo?
:::

{anchor}`vocab-1`

:::{vocab}
:size: full

\: **Cifrado** y **descifrado**

{ap-standard}`IOC-2.B.5`

- **El cifrado** (*encryption*) es el proceso de codificación de datos para evitar el acceso no autorizado.
- **El descifrado** (*decryption*) es el proceso de decodificación de los datos.
:::

Es posible que hayas utilizado un *cifrado de sustitución* para codificar tu mensaje, sustituyendo cada letra del alfabeto con alguna otra letra. Puedes sustituir las letras en cualquier orden, así:

:::{div}
:class: indent fixedwidth

ABCDEFGHIJKLMNOPQRSTUVWXYZ
:::

:::{div}
:class: indent fixedwidth

PQVFUBZOTHWYELIXRNAMGDSCKJ<img src="../../../../img/4-internet/this-is-the-key.jpg" alt="Esta es la clave." class="noshadow nopad">
:::

Eso se llama un *cifrado de sustitución simple*.

Una forma más fácil es cambiar las letras en orden. Por ejemplo, este es un cambio de 3:

:::{div}
:class: indent fixedwidth

ABCDEFGHIJKLMNOPQRSTUVWXYZ
:::

:::{div}
:class: indent fixedwidth

DEFGHIJKLMNOPQRSTUVWXYZABC<img src="../../../../img/4-internet/this-is-the-key.jpg" alt="Esta es la clave." class="noshadow nopad">
:::

Es un tipo especial de cifrado de sustitución simple llamado *Cifrado César* (llamado así por Julio César) o *cifrado por desplazamiento*.

{anchor}`vocab-2`

:::{vocab}
:size: full

\: **Cifrado simétrico**

{ap-standard}`IOC-2.B.5`

Los cifrados de sustitución son ejemplos de **cifrado simétrico** (*symmetric decryption*) porque utilizan la *misma clave* tanto para el cifrado como para el descifrado.
:::

::::{endnote}
Existen métodos más complicados de encriptación simétrica, pero siempre usan la misma clave en ambos extremos. ¿Cómo se ha utilizado el cifrado simétrico?

:::{dropdown} ¿Cómo se ha utilizado el cifrado simétrico?
Hasta la década de 1970, el cifrado simétrico era todo lo que tenía la gente, pero usaban algoritmos mucho más complicados que los cifrados de sustitución. En estos días, los cifrados de sustitución simples se usan como acertijos en las revistas, pero romper el cifrado Enigma alemán en la Segunda Guerra Mundial, sobre el cual aprenderás en la Unidad 5, requirió un edificio lleno de matemáticos y equipos informáticos.
:::
::::

:::{for-you-to-do}
4. ![Habla con tu compañero](../../../../img/icons/talk-with-your-partner.es.png)La persona que recibe tu mensaje tiene que saber decodificarlo. Describe un algoritmo para decodificar un mensaje que se creó con un cifrado César (desplazamiento).
:::

:::{if-time}
5. Si interceptaste un mensaje que se creó con un cifrado de sustitución simple, ¿cómo podrías decodificarlo sin conocer la clave?
6. ¿Cuáles son algunas formas en que el remitente y el receptor podrían hacer que el cifrado sea más seguro que un simple cifrado de sustitución?
:::

::::{take-it-further}
:::{div}
:class: list-upper-alpha

1. Un cifrado de sustitución simple es relativamente fácil de descifrar porque algunas letras se usan con más frecuencia que otras.

   - Lee acerca de Al-Kindi, el filósofo y matemático árabe que describió por primera vez el método de análisis de frecuencia para descifrar códigos, en "Breaking Substitution Ciphers" ("Descifrar cifrados de sustitución") ([*Blown to Bits*, páginas 169-173](../../../../docs/blown-to-bits/blown-to-bits.pdf)).
   - Este método sigue siendo útil hoy en día, incluso con mejores herramientas de criptografía: [Cómo una técnica de piratería informática de 1200 años de antigüedad ya puede descifrar las bóvedas cifradas del mañana (Forbes, 3/9/15) (en inglés)](http://www.forbes.com/sites/thomasbrewster/2015/09/03/microsoft-dumb-attacks-cracks-next-gen-cryptography/).

2. Lee "Secret Keys and One-Time Pads" ("Claves secretas y blocs de notas de un solo uso") ([*Blown to Bits*, páginas 169-173](../../../../docs/blown-to-bits/blown-to-bits.pdf)) para aprender sobre los cifrados y los métodos de Vigenère utilizados durante la Segunda Guerra Mundial y la Guerra Fría.
:::
::::
