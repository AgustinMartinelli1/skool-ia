/**
 * Fragment: notificar al alumno vía Slack (Incoming Webhook).
 *
 * OPCIÓN del stack de Imperio — alternativa a Pushover, útil si el alumno
 * ya usa Slack en su negocio (avisar a un canal de equipo, por ejemplo).
 *
 * Setup (1 vez): el alumno crea un Incoming Webhook en
 *   https://api.slack.com/messaging/webhooks
 * y guarda la URL como secret `SLACK_WEBHOOK_URL`.
 *
 * Funciona en Cloudflare Workers (fetch nativo, sin SDK).
 */

export type NotifyResult = { sent: boolean; error?: string };

export async function notifySlack(opts: {
  /** Incoming Webhook URL — empieza con https://hooks.slack.com/services/... */
  webhookUrl: string;
  title: string;
  message: string;
  /** Link opcional que se muestra como botón / contexto */
  url?: string;
}): Promise<NotifyResult> {
  const { webhookUrl, title, message, url } = opts;

  if (!webhookUrl) {
    return { sent: false, error: "Slack webhook URL faltante — skip" };
  }

  // Bloques simples de Slack (Block Kit). Suficiente para un aviso de agente.
  const blocks: any[] = [
    {
      type: "header",
      text: { type: "plain_text", text: title.slice(0, 150), emoji: true },
    },
    {
      type: "section",
      text: { type: "mrkdwn", text: message.slice(0, 3000) },
    },
  ];

  if (url) {
    blocks.push({
      type: "context",
      elements: [{ type: "mrkdwn", text: `<${url}|Ver más>` }],
    });
  }

  try {
    const resp = await fetch(webhookUrl, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: `${title} — ${message.slice(0, 200)}`, blocks }),
    });

    if (!resp.ok) {
      const errText = await resp.text();
      return { sent: false, error: `Slack ${resp.status}: ${errText.slice(0, 200)}` };
    }
    return { sent: true };
  } catch (err) {
    return { sent: false, error: err instanceof Error ? err.message : String(err) };
  }
}
