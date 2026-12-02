# Top 3 del día: Shorts de noticias hechos con HTML, automáticos

Todos los días junta noticias, elige las 3 más importantes del mundo, arma un Short animado en HTML
(collage, reportero animado "Tomi", subtítulos tipo karaoke, voz argentina) y lo sube a YouTube.

![captura](ejemplo/captura.png)

## Cómo funciona

| Paso | Archivo | Qué hace | Costo |
|---|---|---|---|
| 1 | `recolectar.py` | Noticias del día (Google News, BBC Mundo) + campeonato de F1 (Jolpica) | Gratis |
| 2 | Claude (rutina) | Elige el Top 3 y escribe `guion.json` siguiendo `RUTINA.md` | Incluido en tu plan |
| 2b | `validar.py` | Revisa el guion: largo, fuentes reales, números en palabras. Si falla, no se publica | Gratis |
| 3 | `imagenes.py` | Fotos con licencia libre de Wikimedia Commons, con crédito | Gratis |
| 4 | `voz.py` | Voz `es-AR-TomasNeural` (Edge TTS) + tiempo de cada palabra + boca del reportero | Gratis |
| 5 | `render.py` | La plantilla `plantilla/index.html` cuadro por cuadro → MP4 1080x1920 (~80 s de render) | Gratis |
| 6 | `subir.py` | Sube a YouTube con la API oficial | Gratis |

`pipeline.py` corre los pasos 2b a 6 seguidos.

## Instalar en tu PC (una vez)

En PowerShell, dentro de `skool-ia\proyectos\shorts-top3`:

```
python -m pip install -r requirements.txt
python -m playwright install chromium
```

(ffmpeg ya lo tenés instalado.)

Probar el video de ejemplo:

```
python recolectar.py
```

Después pedile a Claude Code que escriba el guion de hoy siguiendo `RUTINA.md`, y:

```
python pipeline.py salida\AAAA-MM-DD
```

El video queda en `salida\AAAA-MM-DD\short.mp4`.

## Conectar YouTube (una vez, ~15 minutos)

1. Entrá a https://console.cloud.google.com, creá un proyecto ("shorts-top3").
2. **APIs y servicios → Biblioteca** → buscá **YouTube Data API v3** → Habilitar.
3. **Pantalla de consentimiento de OAuth**: tipo Externo, nombre "shorts-top3", tu mail. En **Usuarios de prueba** agregá
   la cuenta de Google de tu canal. Después tocá **Publicar app** (pasarla a Producción): si queda en "Prueba",
   el permiso vence cada 7 días y la automatización se corta. Google va a mostrar "app no verificada": es tu propia app, se acepta.
4. **Credenciales → Crear credenciales → ID de cliente de OAuth → App de escritorio**. Descargá el JSON y guardalo
   como `client_secret.json` en esta carpeta (no se sube a GitHub).
5. Primera subida, en privado para probar: `python subir.py salida\AAAA-MM-DD --privado`. Se abre el navegador,
   elegís tu canal y autorizás. Queda `token.json` y las próximas veces no pregunta nada.
6. Fijate en YouTube Studio si el video quedó **bloqueado en privado**. Las apps sin auditar históricamente quedaban
   así (hay reportes de que en nov-2026 se levantó, sin confirmar). Si queda bloqueado: o lo publicás a mano cada día
   (1 clic), o pedís la auditoría en el formulario de la API de YouTube.

## Dejarlo automático

En la app de escritorio de Claude → **Code** → abrí la carpeta `shorts-top3` → **Rutinas / Programadas** → nueva
rutina diaria (ej. 8:40) con el texto de `RUTINA.md`. La PC tiene que estar prendida a esa hora.

## Reglas para que YouTube no lo castigue

- **Cada video tiene que ser distinto de verdad**: noticias nuevas cada día, tarjetas y titulares distintos. Lo que YouTube
  desmonetiza es la plantilla repetida casi igual ("contenido no auténtico"), no la IA.
- **1 Short por día**, no 5. Más volumen no ayuda y suma riesgo de spam.
- **Nada inventado**: solo datos de las fuentes. Una noticia falsa es desinformación y puede costar el canal.
- **Imágenes**: solo licencia libre con crédito (lo hace `imagenes.py`) o gráficos propios. Nunca fotos de agencias
  (Reuters, AP, Getty) ni imágenes oficiales de la F1: generan reclamos de copyright.
- **Música**: solo de la Biblioteca de audio de YouTube (`--musica archivo.mp3`).
- **Etiqueta de contenido sintético**: no hace falta con un reportero animado. Si un día usás un avatar realista, activala.
- Revisá las estadísticas cada semana y pedile a Claude que ajuste temas y estilo según lo que retiene más.

## Ideas para mejorar

- Más banderas y mapas dibujados en la plantilla (`banderaSVG`).
- Imágenes ilustradas con Higgsfield cuando Commons no tenga fotos (cuesta créditos).
- Música de fondo de la Biblioteca de audio.
- Publicar también en Instagram Reels y TikTok con un programador (Upload-Post, ~16 USD/mes).
