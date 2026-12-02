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
| 2c | `revisar.py` | Segunda opinión de Gemini: ¿datos respaldados? ¿nada inventado? ¿gancho honesto? → `revision.txt` | Tu Gemini (opcional) |
| 3 | `imagenes.py` | Fotos con licencia libre de Wikimedia Commons, con crédito | Gratis |
| 4 | `voz.py` | Voz + tiempo de cada palabra + boca del reportero. Motor Edge (gratis, es-AR) o ElevenLabs (`--motor elevenlabs`, expresiva) | Gratis / ElevenLabs |
| 5 | `render.py` | La plantilla `plantilla/index.html` cuadro por cuadro → MP4 1080x1920 (~80 s de render) | Gratis |
| 6 | `subir.py` | Sube a YouTube con la API oficial | Gratis |

`pipeline.py` corre los pasos 2b a 6 seguidos (el 2c es opcional: si no configuraste Gemini, se saltea solo).

## Segundo revisor con Gemini (opcional)

`validar.py` chequea el formato; `revisar.py` le suma el **criterio** de Gemini: lee el guion
(y las noticias crudas si están) y marca datos dudosos, cosas sin respaldo en las fuentes o ganchos
deshonestos. Es **advisorio**: escribe `revision.txt` para que lo leas y decidas; no frena el pipeline
(salvo que lo corras con `--estricto` y Gemini marque "frenar").

**Importante:** la suscripción de la app de Gemini NO sirve acá. Hace falta una **API key** gratuita:

1. Entrá a https://aistudio.google.com → **Get API key** → creá una. (Tiene capa gratis con límites; de sobra para 1 video por día.)
2. Guardala de una de estas dos formas, acá en `shorts-top3`:
   - En un archivo `gemini_key.txt` (ya está gitignoreado), con la key sola adentro, **o**
   - Como variable de entorno. En PowerShell, para dejarla fija:
     ```
     setx GEMINI_API_KEY "tu-key-aca"
     ```
     (cerrá y abrí la terminal para que tome.)
3. Instalá la librería (ya está en `requirements.txt`): `python -m pip install -r requirements.txt`
4. Averiguá qué modelo puede usar tu key y elegí uno Pro:
   ```
   python revisar.py --listar-modelos
   ```
   Pasalo con `--modelo` o dejándolo fijo con `setx GEMINI_MODELO "nombre-del-modelo"`.
   Por defecto usa `gemini-3.5-flash` (los `2.5-pro`/`2.5-flash` quedaron cerrados para cuentas
   nuevas, y los `gemini-4` tienen cuota gratis muy baja). Si un día da 503, reintenta solo.

Probarlo suelto sobre una carpeta ya armada:

```
python revisar.py salida\AAAA-MM-DD
```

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

## Voz: Edge (gratis) o ElevenLabs (expresiva)

Por defecto `voz.py` usa **Edge TTS** (gratis, voz argentina `es-AR-TomasNeural`). Para una voz
mucho más expresiva, podés usar **ElevenLabs** con `--motor elevenlabs` (de pago, ~5 USD/mes el plan
Starter; con un video por día sobra). Mantiene los subtítulos sincronizados porque usa el endpoint
"con timestamps".

Configurar (una vez):

1. Creá cuenta en https://elevenlabs.io → **My Account → API Keys** → copiá la key.
   Para **monetizar** necesitás un plan pago (el gratis no da licencia comercial). El plan **Starter**
   (~5 USD/mes) alcanza de sobra.
2. Guardá la key en PowerShell: `setx ELEVENLABS_API_KEY "tu-key"` (cerrá y reabrí la terminal).
3. Elegí/cloná una voz. Para acento **argentino real**, lo mejor es **clonar** una voz: en ElevenLabs
   subís 15-20 s de alguien argentino (Voices → Add Voice → Instant Voice Clone). Después:
   ```
   python voz.py --motor elevenlabs --listar-voces
   ```
   Copiá el `voice_id` de la voz que quieras y fijalo: `setx ELEVENLABS_VOZ_ID "el-id"`.
4. Para usarla en el pipeline, corré `voz.py` (o el pipeline) con `--motor elevenlabs`. El modelo por
   defecto es `eleven_multilingual_v2` (cambialo con `--modelo-eleven` o `ELEVENLABS_MODELO`).

```
python voz.py salida\AAAA-MM-DD --motor elevenlabs
```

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
