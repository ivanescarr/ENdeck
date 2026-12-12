<p align="center"><img src="icon-192.png" width="96" alt="Icono de ENdeck"></p>

<h1 align="center">ENdeck</h1>

<p align="center">Aprende vocabulario y gramática de inglés con frases en contexto y repaso espaciado.</p>

<p align="center"><a href="https://ivanescarr.github.io/ENdeck/"><strong>Abrir la aplicación</strong></a></p>

<p align="center"><img src="docs/captura.png" width="300" alt="Tarjeta de vocabulario contestada en ENdeck"></p>

## Características

- **Vocabulario y gramática** en apartados separados, con 8 lecciones y 96 tarjetas incluidas.
- **Repaso espaciado**: cada acierto aleja el siguiente repaso y cada fallo lo devuelve al principio.
- **Explicación tras responder**: traducción de la frase o regla gramatical, nunca antes.
- **Pronunciación** a velocidad normal o lenta, con una voz en inglés del dispositivo que se elige en **Progreso**.
- **Mazos propios**: desde APIs externas o pegando tus tarjetas.
- **Estadísticas**: aciertos, racha, fallos frecuentes y repasos previstos.
- **Instalable** en el móvil, con funcionamiento sin conexión tras la primera carga.

## Instalación en el móvil

- **Android (Chrome):** menú > *Instalar aplicación* o *Añadir a pantalla de inicio*.
- **iPhone (Safari):** *Compartir* > *Añadir a pantalla de inicio*.

## Añadir tarjetas

En **Añadir** puedes buscar palabras por tema o pegar tus tarjetas, una por línea:

```text
I need to [borrow] it. | tomar prestado | Necesito que me lo prestes.
She ___ tea. | drinks | drink,drinking,drank | Presente simple: se añade -s con she.
```

El primer formato es de vocabulario y el segundo de gramática (frase, respuesta, opciones incorrectas y explicación).

## Privacidad

El progreso se guarda en el navegador de cada dispositivo y se puede exportar e importar desde **Progreso**. Al crear un mazo desde internet, el tema, las palabras y las frases de ejemplo se envían a los servicios indicados abajo.

## Desarrollo

HTML, CSS y JavaScript sin dependencias ni compilación.

```bash
python3 -m http.server 8000
```

Después abre <http://localhost:8000>.

## Servicios externos

| Servicio | Uso |
|---|---|
| [Datamuse](https://www.datamuse.com/api/) | Palabras relacionadas con un tema |
| [Free Dictionary API](https://dictionaryapi.dev/) | Definiciones y frases de ejemplo |
| [MyMemory](https://mymemory.translated.net/doc/spec.php) | Traducción automática |

Las traducciones automáticas pueden contener errores. Cada servicio tiene sus propias condiciones de uso.

## Licencia

[MIT](LICENSE) © 2026 Iván Escribano
