"""Paso 2c (opcional): segundo revisor del guion con Gemini Pro.

A diferencia de validar.py (que es un chequeo mecánico y FRENA el pipeline),
este paso le pide a Gemini un juicio de editor: ¿los datos son plausibles y
están respaldados por las fuentes? ¿hay algo inventado? ¿el gancho es honesto?
Es ADVISORIO: deja un revision.txt para que lo leas y decidas. No frena nada
(salvo que lo corras con --estricto y Gemini marque algo para "frenar").

Uso:
  python revisar.py salida/<fecha>                  → revision.txt + revision.json
  python revisar.py salida/<fecha> --estricto        → además sale con error 1 si hay que frenar
  python revisar.py --listar-modelos                 → muestra los modelos que tu key puede usar

La API key sale de la variable de entorno GEMINI_API_KEY o del archivo
gemini_key.txt en esta carpeta (gitignoreado). El modelo sale de --modelo,
de la variable GEMINI_MODELO, o por defecto "gemini-pro-latest".
"""
import argparse, json, os, sys
from pathlib import Path

try:  # Windows: la consola por defecto es cp1252 y no puede imprimir ✓ → ni emojis
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

AQUI = Path(__file__).resolve().parent
# Los modelos 2.5-pro/2.5-flash quedaron cerrados para cuentas nuevas y los gemini-4
# tienen cuota gratis muy baja. gemini-3.5-flash anda bien en la capa gratis.
# Cambialo con --modelo o la variable GEMINI_MODELO (ver modelos: --listar-modelos).
MODELO_DEFECTO = os.environ.get("GEMINI_MODELO", "gemini-3.5-flash")


def leer_key():
    """Busca la API key en el entorno o en gemini_key.txt. Devuelve None si no hay."""
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    archivo = AQUI / "gemini_key.txt"
    if archivo.exists():
        return archivo.read_text(encoding="utf-8").strip()
    return None


def cliente(key):
    try:
        from google import genai
    except ImportError:
        sys.exit("Falta el paquete google-genai. Instalá: python -m pip install -r requirements.txt")
    return genai.Client(api_key=key)


def listar_modelos(cli):
    print("Modelos disponibles para tu key (usá el nombre con --modelo):")
    for m in cli.models.list():
        acciones = getattr(m, "supported_actions", None) or getattr(m, "supported_generation_methods", [])
        if not acciones or "generateContent" in acciones:
            print(f"  - {m.name.replace('models/', '')}")


def armar_prompt(guion, noticias):
    partes = [
        "Sos un editor de noticias riguroso. Revisás el guion de un Short de YouTube "
        "de 'Top 3 del día' antes de producirlo. El guion ya pasó un chequeo mecánico "
        "(largo, formato); vos aportás el CRITERIO periodístico.",
        "",
        "Revisá y marcá CUALQUIER problema de:",
        "1) Datos o cifras que suenen inventados, dudosos o no respaldados por las fuentes.",
        "2) Afirmaciones que las fuentes listadas no sostienen (riesgo de desinformación).",
        "3) Gancho/titular deshonesto o clickbait que prometa algo que la nota no da.",
        "4) Errores de ortografía, nombres propios mal escritos o números mal dichos en palabras.",
        "5) Sesgo o tono que pueda generar reclamos.",
        "",
        "Guion a revisar (JSON):",
        json.dumps(guion, ensure_ascii=False, indent=1),
    ]
    if noticias:
        partes += [
            "",
            "Noticias crudas del día de las que salió el guion (para contrastar):",
            json.dumps(noticias, ensure_ascii=False)[:12000],
        ]
    partes += [
        "",
        "Respondé SOLO con un JSON con esta forma exacta:",
        '{"veredicto": "ok" | "revisar" | "frenar",',
        ' "resumen": "una frase",',
        ' "problemas": [{"nota": 3|2|1|"general", "gravedad": "alta"|"media"|"baja", "detalle": "...", "sugerencia": "..."}],',
        ' "mejoras": ["sugerencia breve", "..."]}',
        'veredicto "frenar" solo si hay riesgo real de desinformación o copyright. '
        '"revisar" si hay cosas para pulir. "ok" si está listo.',
    ]
    return "\n".join(partes)


def pedir_revision(cli, modelo, prompt, reintentos=2):
    import time
    from google.genai.errors import APIError
    cfg = {"response_mime_type": "application/json", "temperature": 0.2}
    resp = None
    for intento in range(reintentos + 1):
        try:
            resp = cli.models.generate_content(model=modelo, contents=prompt, config=cfg)
            break
        except APIError as e:
            msg = str(e)
            if "not found" in msg.lower() or "404" in msg or "NOT_FOUND" in msg:
                print(f"! El modelo '{modelo}' no existe o tu key no lo tiene.")
                print("  Corré: python revisar.py --listar-modelos   y pasá uno con --modelo")
                return None
            # 503 (alta demanda) o 429 (cuota): reintenta unas veces antes de rendirse
            if intento < reintentos and ("503" in msg or "UNAVAILABLE" in msg or "429" in msg):
                espera = 3 * (intento + 1)
                print(f"! Gemini ocupado ({msg[:60]}...). Reintento en {espera}s...")
                time.sleep(espera)
                continue
            print(f"! Gemini devolvió un error: {msg}")
            return None
    if resp is None:
        return None
    txt = (resp.text or "").strip()
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        # A veces viene envuelto en ```json ... ```
        txt = txt.strip("`")
        if txt.lower().startswith("json"):
            txt = txt[4:]
        try:
            return json.loads(txt)
        except json.JSONDecodeError:
            print("! No pude interpretar la respuesta de Gemini como JSON. Respuesta cruda:")
            print(txt[:800])
            return None


def escribir_reporte(carpeta, rev, modelo):
    (carpeta / "revision.json").write_text(json.dumps(rev, ensure_ascii=False, indent=1), encoding="utf-8")
    icono = {"ok": "✓ OK", "revisar": "● REVISAR", "frenar": "✗ FRENAR"}.get(rev.get("veredicto"), "?")
    lineas = [f"Revisión de Gemini ({modelo})", f"Veredicto: {icono}", f"Resumen: {rev.get('resumen', '')}", ""]
    problemas = rev.get("problemas") or []
    if problemas:
        lineas.append("Problemas:")
        for p in problemas:
            lineas.append(f"  [{p.get('gravedad', '?')}] nota {p.get('nota', '?')}: {p.get('detalle', '')}")
            if p.get("sugerencia"):
                lineas.append(f"      → {p['sugerencia']}")
    else:
        lineas.append("Problemas: ninguno.")
    mejoras = rev.get("mejoras") or []
    if mejoras:
        lineas.append("")
        lineas.append("Mejoras sugeridas:")
        lineas += [f"  - {m}" for m in mejoras]
    texto = "\n".join(lineas) + "\n"
    (carpeta / "revision.txt").write_text(texto, encoding="utf-8")
    print(texto)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta", nargs="?", help="salida/<fecha>")
    ap.add_argument("--modelo", default=MODELO_DEFECTO)
    ap.add_argument("--estricto", action="store_true", help="salir con error 1 si el veredicto es 'frenar'")
    ap.add_argument("--listar-modelos", action="store_true")
    a = ap.parse_args()

    key = leer_key()
    if not key:
        print("Sin GEMINI_API_KEY (ni gemini_key.txt): salteo la revisión de Gemini.")
        print("  Ver README para obtener la key. Esto NO frena el pipeline.")
        return  # exit 0: no bloquea nada
    cli = cliente(key)

    if a.listar_modelos:
        listar_modelos(cli)
        return
    if not a.carpeta:
        sys.exit("Falta la carpeta. Uso: python revisar.py salida/<fecha>")

    carpeta = Path(a.carpeta)
    guion = json.loads((carpeta / "guion.json").read_text(encoding="utf-8"))
    nf = carpeta / "noticias.json"
    noticias = json.loads(nf.read_text(encoding="utf-8")) if nf.exists() else None

    print(f"Revisando el guion con {a.modelo}...")
    rev = pedir_revision(cli, a.modelo, armar_prompt(guion, noticias))
    if rev is None:
        print("  (no se pudo revisar; el pipeline sigue igual)")
        return  # advisorio: no bloquea
    escribir_reporte(carpeta, rev, a.modelo)
    if a.estricto and rev.get("veredicto") == "frenar":
        sys.exit("Gemini marcó el guion para FRENAR (--estricto). Revisá revision.txt antes de publicar.")


if __name__ == "__main__":
    main()
