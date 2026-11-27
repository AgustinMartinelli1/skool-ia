# Repos de Carlos Domínguez (profesor de Imperio Agéntico)

Perfil: https://github.com/Carlos-Dominguez-faber · 20 repos públicos, revisados el 27-nov-2026.
Sin secretos ni instaladores raros en lo que se copió.

## 1. Skills instalados en este repo (`.claude/skills/`)
| Skill | De dónde | Para qué |
|---|---|---|
| `crear-agente-imperio` | crear-agente-imperio | Agentes que corren solos en Cloudflare + OpenRouter |
| `whatsapp-meta-app-review` | vocero-crm-ajolote | Preparar y reenviar App Review de Meta (los que faltaban de las guías Tech Provider) |
| `whatsapp-saas-meta-infra` | vocero-crm-ajolote | Embedded Signup, webhooks, OAuth y Cloud API para un SaaS de WhatsApp |
| `design-contract`, `design-audit`, `ui-vocabulary` | criterio | Contrato de diseño para que la UI no parezca hecha por IA (scripts en `kits/criterio/`) |
| `forja-landing` | forja-landing | Landings cinematográficas con video hero y auditoría web |
| `segundo-cerebro`, `graph-scout` | segundo-cerebro-kit | Base de conocimiento que mantiene el agente (scripts en `kits/segundo-cerebro-kit/`) |
| `n8n-sdk-rules`, `n8n-coolify-fullstack`, `make-to-n8n` | n8n-automation-kit | Crear workflows n8n bien hechos, n8n en Coolify, migrar de Make |
| `karpathy-principles` | inventario-pro | Principios para que la IA programe con menos errores |

## 2. Kits copiados completos en `kits/` (son chicos y se aplican a un proyecto)
| Kit | Qué es |
|---|---|
| `criterio` | Contrato de diseño + gate ejecutable (`node scripts/gate.mjs`) |
| `segundo-cerebro-kit` | Patrón LLM Wiki de Karpathy, con 3 demos |
| `n8n-automation-kit` | MCPs, skills, subagente arquitecto y templates para n8n (`.mcp.json.example`: poner credenciales propias, nunca commitear) |
| `adversarial-review` | App de demo con 43 fallas + prompts de auditoría UI/UX/seguridad con un segundo modelo |
| `claude-code-tune-kit` | Ajustes de Claude Code (semáforo de contexto, modo conciso, hooks que bloquean comandos destructivos y secretos). **Toca la config global de Claude: instalar solo si se decide, con `instalar.ps1`** |
| `forja-landing` | Repo completo del skill |
| `forge-studio-lite` | Generador de carruseles de Instagram 1080×1080 (HTML + Playwright, local, gratis) |

## 3. Apps completas (no se copian: se clonan con `herramientas/clonar-apps-carlos.ps1`)
| App | Qué hace | Stack | Valor para un SaaS |
|---|---|---|---|
| `whatsapp-saas` | Inbox de WhatsApp con IA multi-cliente, instalación en 1 clic | Next.js, Supabase, Vercel, YCloud/Kapso, OpenRouter | **Base principal**: ya es un SaaS (ver `proyectos/whatsapp-saas/`) |
| `vocero-crm-ajolote` | CRM de WhatsApp open source con agente IA y laboratorio de autoevaluación (fork de kevinrivm/vocero-crm) | TypeScript, Spec Kit | CRM completo + skills de Meta |
| `sofia-agente-voz` | Recepcionista de voz IA: atiende llamadas, califica, agenda en GoHighLevel, reagenda ausencias | Python | Servicio vendible por cliente (instalación + mensualidad) |
| `levanta-muertos-s` | Convierte una conversación muerta en 3 mensajes para reactivar el lead | Next.js 16, InsForge, AI SDK + OpenRouter | Micro-SaaS listo |
| `inventario-pro` | Control de inventario estilo ERP ligero (+ 21 skills del framework "Forge") | Next.js 16, Supabase | Ejemplo del "Golden Path" Feature-First para armar SaaS |
| `amigo-mission-control` | Centro de comando IA: tareas, contenido, calendario, memoria | Next.js 16, Supabase | Template base Next.js + Supabase + Claude Code |
| `digital-business-card` | Tarjeta digital con QR, PWA y sincronización a CRM | Next.js 16, Supabase | Micro-producto vendible |
| `ffmpeg-merger-dopla` | Une videos con ffmpeg y guarda en Supabase Storage | Python | Pieza de backend para videos |
| `taskview-community-carlos` | Gestor de tareas/proyectos self-hosted (fork de Gimanh/taskview-community) | TypeScript | Referencia; 51 MB |

## 4. No se usan
`inversal-landing` y `virtual-staging-landing`: landings de productos de Carlos (solo referencia de diseño).
`revisar-datos-personales`: auditoría contra la ley de datos de **Chile** (21.719). No aplica a Argentina, pero sirve de modelo si hace falta una para la Ley 25.326.
