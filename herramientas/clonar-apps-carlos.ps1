# Clona (o actualiza) las apps de Carlos Domínguez en Escritorio\apps-carlos.
# Uso, desde la carpeta skool-ia:   powershell -ExecutionPolicy Bypass -File herramientas\clonar-apps-carlos.ps1
# Solo descarga el código. Instalar cada app (cuentas, claves, deploy) se hace aparte, con su INSTALAR.md o README.

$apps = @(
  "whatsapp-saas",
  "vocero-crm-ajolote",
  "sofia-agente-voz",
  "levanta-muertos-s",
  "inventario-pro",
  "amigo-mission-control",
  "digital-business-card",
  "ffmpeg-merger-dopla",
  "taskview-community-carlos"
)

$destino = Join-Path ([Environment]::GetFolderPath("Desktop")) "apps-carlos"
New-Item -ItemType Directory -Force -Path $destino | Out-Null

foreach ($app in $apps) {
  $carpeta = Join-Path $destino $app
  if (Test-Path (Join-Path $carpeta ".git")) {
    Write-Host "Actualizando $app..." -ForegroundColor Cyan
    git -C $carpeta pull --ff-only
  } else {
    Write-Host "Descargando $app..." -ForegroundColor Green
    git clone "https://github.com/Carlos-Dominguez-faber/$app.git" $carpeta
  }
}

Write-Host ""
Write-Host "Listo. Las apps quedaron en: $destino" -ForegroundColor Green
