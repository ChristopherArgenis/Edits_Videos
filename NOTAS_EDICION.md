# Notas de edición con Claude (ffmpeg + HyperFrames)

Aprendizajes del flujo usado para producir videos institucionales a partir de un guion en Google Drive.

## Instalación (contenedor Linux)
- `ffmpeg` (ya suele venir instalado), `npm install -g hyperframes` (CLI v0.10.x).
- `pip install piper-tts faster-whisper soundfile pymupdf`.
- Voces Piper en español de México: `es_MX-claude-high` (mejor calidad) desde `huggingface.co/rhasspy/piper-voices`.
- El CDN de jsdelivr puede estar bloqueado: copiar `gsap.min.js` desde
  `$(npm root -g)/hyperframes/dist/vendor/npm/gsap@3.15.0/dist/` al proyecto y cargarlo localmente.

## Flujo
1. Leer el guion (docx en Drive) y listar el material de la carpeta.
2. El conector de Drive solo descarga archivos de **menos de 10 MB**: imágenes, audio corto y PDFs sí;
   los `.MOV` de iPhone no. Pedir al usuario versiones recortadas/comprimidas (<10 MB) o un enlace descargable.
3. De los PDFs (presentaciones/reportes) sacar material visual: `pdfimages -png` (fotos y gráficas embebidas)
   y `pdftoppm -r 230` (diapositivas completas).
4. Narración: `herramientas/tts_piper.py`. Ajustar pronunciación con un campo `tts` aparte del texto
   (p. ej. "Mac Kay" → "Mak Kéi", "NFC" → "ene, efe, ce", "Dashboard" → "dáshbord").
   Verificar con Whisper que se entiende.
5. Marcas por palabra con `herramientas/marcas_palabras.py` y usar una función `cue(escena, palabra, after)`
   para que cada gráfico aparezca cuando la voz lo menciona. **Cuidado**: buscar la palabra con `after=`
   cuando se repite (p. ej. "su", "tecnología").
6. Componer en HyperFrames: un `index.html` generado por script (Python) con escenas `<section class="clip">`,
   GSAP en un timeline pausado `window.__timelines["main"]`, `<audio>` por escena.
7. `npx hyperframes lint` / `check` → `snapshot --at ...` para revisar cuadros → `render`.

## Errores comunes detectados por `hyperframes check`
- Overlay de pantalla completa visible antes de su primer tween: darle `opacity:0` en CSS.
- No animar `letterSpacing` (se ve a saltos): usar `scale`/`opacity`.
- Fuentes del sistema sin `@font-face`: copiar los `.otf` al proyecto y declararlos.
- Choques de nombres de clase entre escenas (`.c1` en dos escenas distintas): usar prefijos por escena.
- Tramos estáticos largos: añadir un zoom lento por escena.
