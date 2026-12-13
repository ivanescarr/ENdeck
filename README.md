<p align="center"><img src="icon-192.png" width="96" alt="Icono de ENdeck"></p>

<h1 align="center">ENdeck</h1>

<p align="center">Aprende vocabulario y gramática de inglés con frases en contexto y repaso espaciado.</p>

<p align="center"><a href="https://ivanescarr.github.io/ENdeck/"><strong>Abrir la aplicación</strong></a></p>

<p align="center"><img src="docs/captura.png" width="300" alt="Tarjeta de vocabulario contestada en ENdeck"></p>

## Características

- **Vocabulario y gramática** en apartados separados, organizados en tres niveles.
- **Niveles**: Intermedio, Avanzado y Profesional; cada uno se desbloquea al completar el anterior.
- **Repaso espaciado**: cada acierto aleja el siguiente repaso (de 1 día hasta un año) y cada fallo lo devuelve al principio. Si se acumulan, van en tandas de 40 y se pausan las tarjetas nuevas.
- **Explicación tras responder**: traducción de la frase o regla gramatical, nunca antes.
- **Pronunciación** a velocidad normal o lenta, con una voz en inglés del dispositivo que se elige en **Progreso**.
- **Buscador de listas** por tema, con el número de palabras de cada una. También puedes pegar tus tarjetas.
- **Tarjetas fiables**: traducciones de diccionario y frases traducidas por personas, sin traducción automática.
- **Revisor automático**: [LanguageTool](https://languagetool.org) comprueba las frases del diccionario en GitHub Actions y las que pegas en la app.
- **Dictado**: escucha la frase, escríbela y comprueba palabra por palabra qué has fallado.
- **Resumen de sesión** con los fallos para repetirlos.
- **Control de tus tarjetas**: corrige un significado u oculta las que no quieras.
- **Estadísticas**: aciertos, racha, fallos frecuentes y repasos previstos.
- **Instalable** en el móvil, con funcionamiento sin conexión tras la primera carga.

## Instalación en el móvil

- **Android (Chrome):** menú > *Instalar aplicación* o *Añadir a pantalla de inicio*.
- **iPhone (Safari):** *Compartir* > *Añadir a pantalla de inicio*.

## Añadir tarjetas

En **Añadir** puedes buscar mazos o pegar tus tarjetas, una por línea:

```text
I need to [borrow] it. | tomar prestado | Necesito que me lo prestes.
She ___ tea. | drinks | drink,drinking,drank | Presente simple: se añade -s con she.
```

El primer formato es de vocabulario y el segundo de gramática (frase, respuesta, opciones incorrectas y explicación).

## Despliegue

Es un sitio estático. Se publica con GitHub Pages desde la rama `main`. También puede importarse en [Vercel](https://vercel.com/new) sin configurar ningún comando de compilación.

## Privacidad

El progreso se guarda en el navegador de cada dispositivo y se puede exportar e importar desde **Progreso**. Al buscar listas, el tema puede enviarse a los servicios indicados abajo. Las frases que pegas se envían a LanguageTool para revisarlas.

## Desarrollo

HTML, CSS y JavaScript sin dependencias ni compilación.

```bash
python3 -m http.server 8000
```

Después abre <http://localhost:8000>.

## Datos y servicios

| Fuente | Uso |
|---|---|
| [Wiktionary](https://en.wiktionary.org/) | Listas por categoría y traducciones |
| [Tatoeba](https://tatoeba.org/) | Frases de ejemplo traducidas por personas |
| [FrequencyWords](https://github.com/hermitdave/FrequencyWords) | Orden por frecuencia |
| [geekworm](https://github.com/geekworm/most-frequent-technology-english-words), [awesome-developer-dictionary](https://github.com/ephraimduncan/awesome-developer-dictionary) y [dwyl](https://github.com/dwyl/technical-glossary) | Listas técnicas |
| [MyMemory](https://mymemory.translated.net/doc/spec.php) | Traducir al inglés el tema buscado |

El diccionario incluido (`data/dic.json`) se regenera con `tools/build_dictionary.py` y tiene [su propia licencia](data/LICENSE.md).

## Licencia

[MIT](LICENSE) © 2026 Iván Escribano
