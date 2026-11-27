---
name: descargar-videos-skool
description: Usar cuando el usuario quiera bajar videos de Skool para verlos offline, o cuando el script de descarga falle.
---

# Descargar videos de Skool

Script: `herramientas/descargar-videos/descargar.py` (instrucciones en el README de esa carpeta).

1. Debe correr en la computadora del usuario (usa su sesión de Skool). Si estás en la nube, pedile que lo corra él
   o conectá su compu.
2. Pasos: `pip install -r requirements.txt`, `python -m playwright install chromium`,
   `python descargar.py login`, `python descargar.py "<url del curso o lección>"`.
3. Si una lección da "sin video": correr con `--ver-navegador --solo-listar`, revisar qué embed usa la página
   y agregar el patrón a `PATRONES_VIDEO`.
4. Si yt-dlp da 403 en Mux: probablemente el token del m3u8 venció; volver a correr (se captura uno nuevo).
5. Si cambió la estructura de Skool (`__NEXT_DATA__`), ajustar `lecciones_del_curso`.
