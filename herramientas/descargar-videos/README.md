# Descargar videos de Skool

Guarda los videos del classroom en `videos/` (esa carpeta **no** se sube a GitHub: pesa demasiado).

## Instalación (una vez por computadora)

Necesitás Python 3.10+ y ffmpeg.

- Windows: `winget install Python.Python.3.12` y `winget install Gyan.FFmpeg`
- Mac: `brew install python ffmpeg`

```bash
cd herramientas/descargar-videos
pip install -r requirements.txt
python -m playwright install chromium
```

## Uso

1. Iniciar sesión (una vez por computadora; se abre un navegador):
   ```bash
   python descargar.py login
   ```
2. Copiá la URL del curso o de una lección desde el Classroom de Skool y:
   ```bash
   python descargar.py "https://www.skool.com/GRUPO/classroom/CURSO"
   ```
   - Curso entero → `videos/<curso>/01 - <lección>.mp4`, `02 - ...`
   - Una lección (`...?md=xxxx`) → solo esa.
   - `--solo-listar` para ver qué encontraría sin descargar.
   - `--ver-navegador` si algo falla y querés ver qué pasa.

Si lo cortás, al volver a correrlo saltea lo que ya está descargado.

## Qué tipo de videos soporta

Videos nativos de Skool (Mux), Loom, YouTube, Vimeo y Wistia.

## Si falla

- "La sesión expiró": corré `python descargar.py login` otra vez.
- "sin video": corré con `--ver-navegador` y pasale el error a Claude.
- Actualizá yt-dlp seguido: `pip install -U yt-dlp`.

Usalo solo para ver offline el contenido al que tenés acceso; no lo redistribuyas.
