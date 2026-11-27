# Agente de WhatsApp (SaaS) – curso "Dashboard Agentes de Whatsapp" (Imperio Agéntico)

Código del curso: https://github.com/Carlos-Dominguez-faber/whatsapp-saas
Se clona **fuera** de este repo (es otro repo git y genera `.env.local` con secretos):
`Escritorio\whatsapp-saas`.

## Qué es
Inbox de WhatsApp con IA, multi-cliente (un "workspace" por cliente). Next.js + Supabase + Vercel.

## Cuentas necesarias
| Cuenta | Para qué |
|---|---|
| Supabase | Base de datos, login, storage, crons (pg_cron) |
| Vercel | Hosting de la app |
| YCloud (o Kapso en EE. UU.) | Número de WhatsApp |
| OpenRouter | Modelo de IA (pago por uso) |

## Instalación (resumen de INSTALAR.md)
1. `node -v` (v20+) y `node scripts/setup.mjs doctor`
2. `npm install`
3. Supabase: crear proyecto, guardar la contraseña de la DB y copiar URL + anon key + service_role key → `setup.mjs env`
4. `supabase login` + `setup.mjs db-push` (migraciones)
5. Vercel: `vercel login`, `vercel link`, `setup.mjs vercel-env`, `vercel --prod`, `set-app-url`, redeploy
6. Token de Supabase Management → `setup.mjs site-url` (cierra el registro público)
7. `scripts/seed-admin.mjs` → super admin
8. `setup.mjs cron-apply` → crons buffer-flush, automations, classify-topics
9. Entrar a `/login`, crear workspace y conectar WhatsApp en Settings → Integraciones
10. Probar mandando un WhatsApp: responde en ~1 minuto

## Estado
- [ ] Instalado
- [ ] URL de producción:
- [ ] Primer workspace creado
