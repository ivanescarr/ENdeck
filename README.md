<p align="center"><img src="icon-192.png" width="96" alt="Icono de ENdeck"></p>

<h1 align="center">ENdeck</h1>

<p align="center">Aprende vocabulario y gramática de inglés con frases en contexto y repaso espaciado.</p>

<p align="center"><a href="https://ivanescarr.github.io/ENdeck/"><strong>Abrir la aplicación</strong></a></p>

<p align="center">
  <img src="docs/captura.png" width="300" alt="Portada de vocabulario de ENdeck">
  <img src="docs/gramatica.png" width="300" alt="Bloques de gramática por tiempo verbal">
</p>

## Características

- **Vocabulario y gramática** en apartados separados, con 326 ejercicios de gramática y un diccionario de unas 5200 palabras en contexto.
- **Tres niveles**: Intermedio, Avanzado y Profesional.
- **Gramática por tiempos verbales**, con bloques que después los mezclan.
- **Repaso espaciado** y **explicación solo después de responder**.
- **Pronunciación** a velocidad normal o lenta, con una voz en inglés del dispositivo que se elige en **Progreso**.
- **Buscador de listas** por tema, con el número de palabras de cada una. También puedes pegar tus tarjetas.
- **Tarjetas fiables**: traducciones de diccionario y frases traducidas por personas, sin traducción automática.
- **Revisor automático**: [LanguageTool](https://languagetool.org) comprueba las frases del diccionario en GitHub Actions y las que pegas en la app.
- **Dictado**: escucha la frase, escríbela y comprueba palabra por palabra qué has fallado.
- **Resumen de sesión** con los fallos para repetirlos.
- **Control de tus tarjetas**: corrige un significado u oculta las que no quieras.
- **Estadísticas**: aciertos, racha, fallos frecuentes y repasos previstos.
- **Instalable** en el móvil, con funcionamiento sin conexión tras la primera carga.

## Cómo se estudia

### Niveles

| Nivel | Tiempos verbales | Otros temas |
|---|---|---|
| **Intermedio** | Present simple, Present continuous, Past simple, Past continuous, Futuro con will, Futuro con going to, Present perfect | Cantidad, Artículos, Preguntas y respuestas, Pasiva, Modales, Condicionales, Gerundio o infinitivo |
| **Avanzado** | Present perfect continuous, Past perfect, Used to y would, Future continuous, Future perfect | Condicionales mixtos, Estilo indirecto, Pasiva avanzada, Deducción y reproche, Verbos con -ing o to, Relativos, Wish y preferencias |
| **Profesional** | Past perfect continuous, Future perfect continuous, Futuro en el pasado, Tiempos para narrar | Inversión enfática, Subjuntivo y formalidad, Estructuras de énfasis, Conectores formales, Participios y reducciones, Phrasal verbs profesionales, Colocaciones de trabajo |

Cada nivel tiene tres tipos de bloque:

1. **Por tiempo verbal**: un bloque para practicar cada tiempo por separado.
2. **Otros temas**: estructuras como la pasiva, los condicionales o los artículos.
3. **Tiempos mezclados**: combinan los tiempos del nivel para aprender a elegir entre ellos. Desde Avanzado incluyen también tiempos de niveles anteriores. Comparten tarjetas y progreso con los bloques sueltos.

Vocabulario y gramática avanzan por separado. El siguiente nivel se abre cuando se han visto todas las tarjetas del actual y se ha aprendido el 80 %. Antes de eso se puede consultar qué contiene.

### Buscador de listas

Busca mientras escribes y va mostrando resultados según llegan. Combina varias fuentes y, si una falla, las demás siguen funcionando:

1. **El diccionario de la app** (sin conexión): palabras cuya traducción o frase contiene el tema.
2. **Palabras relacionadas** (Datamuse, gratuita y sin clave), traducidas con el diccionario.
3. **Categorías de Wiktionary** del tema y de sus palabras más relacionadas.
4. **Listas de GitHub** de tecnología.

Si hay pocos resultados, propone temas relacionados para probar.

### Explicaciones al pulsar

Tras responder, la frase se puede pulsar. En gramática cada trozo (verbo, preposición, complemento) tiene su explicación; en vocabulario, cada palabra con significado o glosario. Si no pulsas nada, solo ves la explicación principal. Los datos están precalculados (`data/explain.json`, `data/glossary.json`), así que funciona sin conexión.
Las explicaciones las genera un agente especializado cuyas instrucciones están en `tools/agente_explicaciones.md`, las revisa un segundo agente independiente y `tools/validar_explicaciones.py` comprueba el formato.

### Repaso espaciado

Cada acierto en su día de repaso aleja el siguiente:

**1 día → 3 → 16 → 35 → 90 → 180 → 365**

- Una tarjeta fallada reaparece en la misma sesión hasta que se acierta y vuelve a empezar la secuencia.
- Cuando el siguiente repaso de una palabra llega a 3 días, hay que escribirla en lugar de elegirla.
- Si hay más de 40 repasos pendientes, salen en tandas de 40 (los más atrasados primero) y se pausan las tarjetas nuevas.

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

### Estructura

| Ruta | Contenido |
|---|---|
| `index.html` | La aplicación completa |
| `sw.js`, `manifest.webmanifest` | Instalación y uso sin conexión |
| `data/` | Diccionario y gramática generados |
| `tools/build_dictionary.py` | Genera `data/dic.json` |
| `tools/tenses.py`, `tools/levels_grammar.py` | Contenido de gramática; generan `data/grammar.json` |
| `tools/review.py` | Revisor de frases del diccionario |
| `tools/agente_explicaciones.md`, `tools/validar_explicaciones.py` | Agente de explicaciones por trozo y su validador |

Para añadir o corregir ejercicios de gramática, edita los archivos de `tools/` y ejecuta:

```bash
python3 tools/levels_grammar.py
```

El diccionario incluido (`data/dic.json`) se regenera con `tools/build_dictionary.py` y tiene [su propia licencia](data/LICENSE.md).

## Licencia

[MIT](LICENSE) © 2026 Iván Escribano
