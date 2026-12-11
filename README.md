# TwinCademy

Formación de **TwinCAT 3 en español**: lecciones con código ST, tests, audio y mapas mentales.
Proyecto independiente, sin relación con Beckhoff Automation. TwinCAT es una marca de Beckhoff.

Basado en la app de estudio de `_JVA_Adpublica`: misma PWA, adaptada a lecciones de automatización.

## La app (móvil y PC)
App web instalable (PWA) en `web/`. Funciona sin conexión.

- **Lecciones** con 5 pestañas: Resumen, Lección (con código ST resaltado), Test, Audio y Mapa mental.
- **Test** en modo práctica o examen, y **Repaso** con repetición espaciada (1, 3, 7, 14, 30 días).
- **Progreso** y **Ajustes** como en Adpublica (se guarda en cada dispositivo).

Probarla en el PC:
```
python src\exportar_web.py
python -m http.server 8000 -d dist
```
y abrir http://localhost:8000

Se publica sola en GitHub Pages con cada cambio en `main` (`.github/workflows/publicar.yml`), que además genera el audio con voz neuronal. Ver `docs/como_publicar.md`.

## Sin hablar: el guion pone la voz
Cada lección tiene un `guion.md` escrito para oírse. `generar_audio.py` lo convierte en MP3 (un fichero por sección `##`):
```
pip install edge-tts                 # solo la primera vez (voz gratuita de Microsoft)
python src\generar_audio.py          # usa OpenAI si existe OPENAI_API_KEY (voz más natural)
```
Esos MP3 sirven para la pestaña Audio y como **voz en off de los vídeos de YouTube**: graba la pantalla de TwinCAT siguiendo cada audio y únelos en el editor.
Si la voz pronuncia mal un término, añádelo a `PRONUNCIACION` en `src/generar_audio.py`.

## Lecciones
| Carpeta | Lección |
|---|---|
| `01_instalar_y_primer_programa` | Instalar TwinCAT 3 y tu primer programa (curso "TwinCAT 3 desde cero") |
| `02_variables_tipos_y_organizacion` | Variables, tipos de datos y organización del proyecto |
| `03_control_y_maquina_de_estados` | Instrucciones de control y primera máquina de estados |
| `04_temporizadores_contadores_flancos` | Temporizadores, contadores y flancos |
| `05_funciones_y_bloques_de_funcion` | Funciones y bloques de función |
| `06_tareas_y_entradas_salidas` | Tareas y entradas/salidas |
| `07_proyecto_cinta_transportadora` | Proyecto final: cinta transportadora completa |

Para crear una nueva, copia `data/temas/_plantilla/` y sigue su `LEEME.md`.

## Estructura
```
_JVA_TwinCademy/
├─ web/                     Código de la app (HTML, CSS, JS, iconos)
├─ data/temas/<lección>/
│   ├─ leccion.md            Lección para leer, con código ST
│   ├─ resumen.md            Puntos clave y chuleta
│   ├─ cuestionario.json     Test
│   ├─ mapa_mental.mmd       Mapa mental (Mermaid)
│   ├─ guion.md              Texto para la voz
│   └─ audio/                MP3 generados desde guion.md
└─ src/
   ├─ main.py               Test en consola
   ├─ banco.py              Carga y validación de preguntas
   ├─ ver_mapa.py           Mapa mental .mmd -> .html
   ├─ exportar_web.py       Construye la app en dist/
   └─ generar_audio.py      guion.md -> MP3
```

## Pendiente para los cursos de pago
GitHub Pages publica en abierto: sirve para el curso gratuito. Los cursos de pago necesitarán cuentas de usuario (Supabase o Firebase) o venderse en una plataforma externa.
