"""Paso 6: sube el Short a YouTube con la API oficial (YouTube Data API v3).

Primera vez: necesitás client_secret.json (ver README, sección "Conectar YouTube"). Se abre el navegador
para autorizar tu canal y se guarda token.json. Ninguno de los dos archivos se sube a GitHub.
Uso: python subir.py salida/<fecha> [--privado | --programar 2026-12-03T12:00:00-03:00]
"""
import argparse, json
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

AQUI = Path(__file__).resolve().parent
PERMISOS = ["https://www.googleapis.com/auth/youtube.upload"]

def credenciales():
    token = AQUI / "token.json"
    cred = Credentials.from_authorized_user_file(str(token), PERMISOS) if token.exists() else None
    if cred and cred.expired and cred.refresh_token:
        cred.refresh(Request())
    if not cred or not cred.valid:
        flujo = InstalledAppFlow.from_client_secrets_file(str(AQUI / "client_secret.json"), PERMISOS)
        cred = flujo.run_local_server(port=0)
    token.write_text(cred.to_json())
    return cred

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--privado", action="store_true", help="sube en privado para revisarlo antes")
    ap.add_argument("--programar", help="fecha y hora ISO para publicarlo (queda privado hasta entonces)")
    a = ap.parse_args()
    carpeta = Path(a.carpeta)
    g = json.loads((carpeta / "guion.json").read_text(encoding="utf-8"))
    creditos = (carpeta / "creditos.txt").read_text(encoding="utf-8") if (carpeta / "creditos.txt").exists() else ""
    descripcion = g["descripcion"] + ("\n\nImágenes:\n" + creditos if creditos.strip() else "")
    estado = {"privacyStatus": "private" if (a.privado or a.programar) else "public",
              "selfDeclaredMadeForKids": False,
              # Reportero animado (no realista) y voz sintética genérica: YouTube no exige la etiqueta
              # de contenido sintético. Si algún día usás un avatar realista, cambiá esto a True.
              "containsSyntheticMedia": False}
    if a.programar:
        estado["publishAt"] = a.programar
    cuerpo = {"snippet": {"title": g["titulo_video"][:100], "description": descripcion[:4900],
                          "tags": g.get("tags", ["noticias", "top 3", "shorts"]), "categoryId": "25",
                          "defaultLanguage": "es", "defaultAudioLanguage": "es"},
              "status": estado}
    yt = build("youtube", "v3", credentials=credenciales())
    pedido = yt.videos().insert(part="snippet,status", body=cuerpo,
                                media_body=MediaFileUpload(str(carpeta / "short.mp4"), chunksize=-1, resumable=True))
    respuesta = None
    while respuesta is None:
        _, respuesta = pedido.next_chunk()
    vid = respuesta["id"]
    (carpeta / "publicado.json").write_text(json.dumps({"id": vid, "url": f"https://youtube.com/shorts/{vid}",
                                                        "estado": estado}, indent=1))
    print(f"Subido: https://youtube.com/shorts/{vid} ({estado['privacyStatus']})")

if __name__ == "__main__":
    main()
