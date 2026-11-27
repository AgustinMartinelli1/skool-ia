# 01 — Por qué todo se ve igual

Abre cinco proyectos generados con IA en el último año. Vas a encontrar lo mismo: fondo blanco o gris muy claro, tipografía Inter, un acento morado o índigo, hero centrado con un botón, tres tarjetas con ícono abajo, esquinas redondeadas en todo y una sombra apenas visible.

No es casualidad ni pereza del modelo. Es estadística.

## El modelo no elige, promedia

Un LLM que escribe UI no tiene gusto. Tiene una distribución. Cuando le pides "una landing moderna y bonita", le estás pidiendo que muestree del centro de todo lo que vio durante el entrenamiento. El centro de ese corpus son tutoriales de Tailwind, plantillas de starter kits y demos de librerías de componentes. El ensayo de prg.sh lo dice con una frase que vale toda la clase: lo que recibes es *la mediana de cada tutorial de Tailwind CSS raspado de GitHub entre 2019 y 2024. Y esa mediana es morada.*

La anécdota que lo remata es de Adam Wathan, creador de Tailwind, en agosto de 2025: se disculpó públicamente por haber hecho que cada botón de **Tailwind UI** fuera `bg-indigo-500` cinco años atrás, "llevando a que toda UI generada por IA en la tierra también sea índigo".

Ojo con la precisión, porque te la van a corregir: es **Tailwind UI**, la librería de componentes de pago, no los defaults de Tailwind CSS core. Y la atribución causal es la tesis del autor de prg.sh, no un dato documentado por Tailwind. Preséntala como explicación plausible, no como hecho.

## La lista de tells

Estos siete están verbatim en prg.sh, bajo el encabezado "The hallmarks of AI slop":

- Tipografía Inter o Roboto (nunca algo con personalidad)
- Acentos morados o índigo
- Hero centrado con un botón de CTA
- Tres features en cajas abajo, cada una con su ícono
- Fondo blanco o gris claro
- Esquinas redondeadas en todo
- Sombras sutiles (exactamente 0.1 de opacidad)

Y lo que falta, según la misma fuente: jerarquía visual más allá de "texto más grande = encabezado", indicadores de campo obligatorio, validación de inputs.

Según 925studios —que es marketing de contenidos de una agencia con interés comercial en el tema, no investigación independiente— hay valores numéricos repetidos: `border-radius` uniforme de 16px en todo, padding idéntico de 24px, gradiente morado-a-azul en heroes, botones y fondos.

## El problema no es shadcn

La otra mitad del fenómeno es shadcn/ui. Dos posts lo documentan bien: Bhuwan Garbuja describe el layout arquetípico de dashboard —sidebar a la izquierda, tabla de datos al centro, grupo de botones arriba a la derecha, toast que entra desde la esquina inferior— y "The shadcn trap" da los defaults exactos: Inter en sus tamaños de fábrica, radio de 8px en todo, neutrales slate o zinc, acento índigo apagado, borde de 1px en slate-200. Su veredicto: *competente y olvidable.*

shadcn no es feo. El problema es que **nadie toca los defaults**, y las herramientas de IA (v0, Bolt, Lovable, Cursor) lo adoptaron como salida por defecto. Tan consenso se volvió el problema que en diciembre de 2025 shadcn lanzó `npx shadcn create`, que ahora te pregunta color base, radio, fuente e íconos al instalar, más cinco estilos visuales nuevos.

## El copy también es genérico

Es el tell que tu audiencia reconoce más rápido, porque no requiere ojo de diseñador. Según 925studios: "Build the future of work", "Your all-in-one platform", "Scale without limits", el hedging ("may help you", "can potentially") y los superlativos vacíos ("best-in-class", "cutting-edge"). Y las imágenes: el grupo diverso mirando una laptop en una oficina imposiblemente bien iluminada.

## La conclusión operativa

El agente no falla por falta de capacidad. Falla porque no le diste nada que lo saque del centro de la distribución. "Que se vea moderno" no es una restricción: es permiso para promediar.

Un contrato sí es una restricción. Si tu archivo dice que el acento es `#E0A458` con el nombre "Ámbar de fragua", que hay máximo tres valores de radio, que el rango de matiz HSL 235–285 está prohibido y que la tipografía display nunca se usa en párrafos, el modelo ya no puede promediar. Tiene que decidir dentro de tus límites.

Eso es todo lo que hace `criterio`. No te da buen gusto. Te da un lugar donde escribir el que ya tienes, en un formato que una máquina puede verificar.

→ Sigue con [02 — Los 6 ejes](02-los-6-ejes.md).
