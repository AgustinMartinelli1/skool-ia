# Experimento: relator animado que habla (NO integrado)

Prueba para reemplazar al reportero SVG "Tomi" por un relator **2.5D que habla
con lip-sync real**. Está **a un costado**: no toca `plantilla/index.html` ni el
pipeline. Quedó pausado para seguirlo en otra PC.

## La idea
1. **Hoja de personaje** (una imagen con la misma cara en grilla, distintas bocas)
   generada con **Higgsfield** (modelo `seedream_5_5`, estilo 2.5D). Así la cara
   queda consistente entre todas las poses.
2. **Lip-sync por fonemas** con **Rhubarb Lip Sync**: analiza `voz.wav` y devuelve
   qué forma de boca va en cada momento (visemas A–H). Mucho mejor que mover la
   boca por volumen.
3. En HTML se arma el relator: una **base fija** (cuerpo + fondo quietos) y la
   **boca como capa** que se cambia según el visema de cada frame. Parpadeo aparte.

## Archivos
- `hoja-v2-escritorio.png` — **la buena**: medio cuerpo detrás de un escritorio de
  noticiero, grilla 3×3 con las 9 formas de boca (8 visemas + 1 con ojos cerrados
  para el parpadeo). Orden fila por fila: `A cerrada · B · C · D bien abierta ·
  E "O" · F "U" · G "F/V" · H "L" · parpadeo`.
- `hoja-v1-primer-plano.png` — primera versión (primer plano, sin escritorio).
- `visemas.json` — salida de Rhubarb sobre la `voz.wav` de la prueba (263 cambios
  de boca). Formato: `mouthCues` = lista de `{start, end, value}` con el visema.
- `render_relator.py` — arma el relator y renderiza un test (base fija + capa de
  boca **alineada** + parpadeo, y lo mezcla con el audio). Es el que funciona.
- `render_v1_circulo.py` — primer intento (avatar circular, swap por volumen).
  Quedó descartado: la boca se movía mal.
- `opciones-4-estilos.html` / `.png` — las 4 opciones de estilo que se mostraron
  al principio (Tomi repulido, flat premium, locutor+escritorio, silueta+ondas).

> Los **videos de prueba** (.mp4) no se guardan acá (no se commitean videos).
> Se compartieron en el chat.

## Qué hace falta para correrlo
- **Rhubarb Lip Sync** (gratis, un `.exe` suelto): en la PC de la prueba quedó en
  `C:\ytdlp\rhubarb\Rhubarb-Lip-Sync-1.13.0-Windows\rhubarb.exe`
  (descarga: https://github.com/DanielSWolf/rhubarb-lip-sync/releases). En otra PC
  hay que bajarlo de nuevo.
- **Higgsfield** (créditos) solo si querés generar una hoja nueva. La actual ya
  está acá, no hace falta volver a generarla.
- Python: `playwright` (chromium), `pillow`, `numpy` (ya están en el proyecto).

### Correr el test
Rhubarb sobre el audio (recognizer **fonético** = el que sirve para español):
```
"C:\ruta\rhubarb.exe" -r phonetic -f json --extendedShapes GHX -o visemas.json salida\prueba\voz.wav
```
Después `render_relator.py`. **Ojo:** ese script tiene rutas de la carpeta
temporal de la sesión anterior (`hoja2.png`, `visemas.json`, `voz.wav`, ffmpeg).
Hay que apuntarlas a los archivos de acá antes de correrlo.

## Lo que ya se resolvió
- La boca **patinaba al costado**: las columnas de la grilla venían corridas hasta
  11 px. Se arregla alineando cada celda a la base por **correlación de fase**
  (está en `render_relator.py`, función `shift_of`) antes de recortar la boca.

## Próximos pasos si se retoma
1. Decidir si este personaje va o se genera otro (otra cara, sin anteojos, etc.).
2. Afinar el lip-sync (Rhubarb fonético acierta la mayoría; alguna sílaba rápida
   se escapa). Se puede suavizar manteniendo cada visema un mínimo de frames.
3. **Integrar al pipeline**: guardar las 9 bocas como sprites, agregar el paso de
   Rhubarb después de `voz.py`, y reemplazar el SVG de `plantilla/index.html` por
   la base + capa de boca, manejada por `visemas.json`.
4. Ubicarlo en el video vertical 1080×1920 (idea: recuadro redondeado en la franja
   de abajo, medio cuerpo, con las fotos/tarjetas arriba).

## Movimiento más fluido (investigado dic-2026)
El swap de sprites da "saltitos". Para que el personaje se mueva **fluido** hay
tres caminos:

1. **Suavizado + boca anclada en HTML (ya hecho).** `render_relator_anclado.py`:
   - **Cara 100% fija** y **boca anclada por su centro real** (función
     `mouth_center`): detecta dónde está la boca en cada celda y la lleva siempre
     al mismo punto, así no "patina" al costado. Es lo que faltaba.
   - Funde las bocas (crossfade corto K=2) en vez de saltarlas. Gratis, sin
     instalar nada, dentro del pipeline.
   - **Parpadeo DESACTIVADO** a propósito: la celda de ojos cerrados tiene la
     cabeza en otra posición y al taparlos se **duplicaba el marco de los
     anteojos**. Un parpadeo glitcheado queda peor que sin parpadeo. Pendiente:
     hacerlo **procedural** (dibujar el párpado con la piel de la propia base, que
     sí calza) o dejarlo para SadTalker/Live2D, que lo hacen nativo.
   - Correlo igual que `render_relator.py` (ajustando las rutas de arriba).
2. **Animar la imagen con IA (video).** Le das la imagen + el audio y genera un
   video donde la cabeza, cejas y ojos se mueven solos:
   - **SadTalker** (https://github.com/OpenTalker/SadTalker) — **audio-driven**
     (ya tenés `voz.wav`), saca cabeza + expresiones + lip-sync. El que mejor
     encaja. Corre en **GPU** (RTX 4050 6GB está en el mínimo justo; hoy el
     PyTorch del proyecto es CPU, habría que instalar CUDA). Render lento pero
     gratis/local.
   - **LivePortrait** (https://github.com/KwaiVGI/LivePortrait) — mejor calidad de
     movimiento pero **video-driven** (necesita un video "actor") y usa InsightFace
     = **no comercial** → no sirve para monetizar. Solo referencia.
3. **Live2D (títere 2D en el navegador).** Riggear el dibujo en el **Cubism
   Editor** (cortar en partes y poner deformadores) y animarlo en web con
   **pixi-live2d-display** (https://github.com/guansss/pixi-live2d-display) + el
   fork con lip-sync `pixi-live2d-display-lipsyncpatch`. Suave y en HTML, pero el
   rigging es laburo de artista.

Recomendación: para un salto grande sin monetizar problemas → **SadTalker** (con
GPU seteada). Para quedarse en HTML con control total → **Live2D**. La mejora de
hoy (camino 1) ya está aplicada en `render_relator_anclado.py`.

## Alternativa que se descartó
Avatar 3D en el navegador (met4citizen/talkinghead + wass08/wawa-lipsync): más
vistoso pero mucho más laburo y el español complica los visemas. Y foto real
(HeyGen): cuesta por video y lleva etiqueta de contenido sintético en YouTube.
