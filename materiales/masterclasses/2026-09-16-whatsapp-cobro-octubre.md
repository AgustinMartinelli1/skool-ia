Temas que hablamos de la sesión del 16 de septiembre:

Cómo prepararte para el cambio de cobro de WhatsApp del 1 de octubre, cómo decidir entre coexistencia y Cloud API según tu caso, cómo armar y disparar plantillas y agentes sin quemar el número ni caer en un baneo, y cómo resolver los cuellos de botella reales de conectar WhatsApp con GoHighLevel, n8n o tu propio CRM.

## Intervenciones

[00:00:00] Apertura – Bienvenida y nuevo formato
Joaco y Carlos abren la sesión anunciando el cambio de formato: en vez de "Vibecodeando en Acción" ahora es una masterclass. Bromas iniciales por problemas de audio y cámara de algunos asistentes.

[00:06:00] Carlos – Instagram y seguimiento de cuenta
Carlos invita a seguir su cuenta de Instagram (van por los 2000 seguidores, ya en 1883) y pide compartir el perfil en el chat.

[00:08:00] Carlos – Agenda de la sesión
Adelanta los temas: qué es coexistencia, cómo funciona la API de WhatsApp por dentro, casos reales de clientes propios y de otras personas, y qué hacer con el cobro de mensajes a partir del cambio de octubre (cobrarlo al cliente o absorberlo).

[00:13:00] Carlos – El bot no es el producto
El valor real está en todo lo que pasa después del mensaje: a dónde se guarda la conversación, si hay CRM, seguimiento, hand-off humano, cálculo de costos, reactivación de leads. Explica los tipos de conexión: WhatsApp personal (sin vía oficial), WhatsApp Business (admite bots solo con coexistencia; los mensajes enviados desde la app no cuestan), y WhatsApp Business API / Cloud API (para automatizar a gran escala; ejemplo Rappi, que usa Cloud API directo sin coexistencia). Coexistencia permite mantener tu número y usarlo también en el celular, conectado a un CRM o BSP (GoHighLevel, Wicloud, etc.). Todos los proveedores (GoHighLevel, Manychat, Kommo) pasan por Meta.

[00:19:00] Carlos – Cloud API vs. coexistencia: diferencias prácticas
En Cloud API el número queda dedicado, sin app de celular disponible (el número se desvincula del celular al pasar a Cloud API y ya no se puede recuperar para uso normal). En coexistencia el historial de chats se conserva solo hasta 6 meses atrás, y es únicamente para chats individuales, no grupos. Sin portafolio comercial verificado el volumen es bajo y limitado (20 mensajes fijos, depende del teléfono); con el portafolio verificado el volumen y la estabilidad suben mucho.

[00:23:00] Joaco – Ronda de preguntas: bot vs. agente
Joaco pausa para traer preguntas del chat. Primera: ¿cuál es la diferencia entre un chatbot y un agente?

[00:24:00] Carlos – Diferencia entre bot y agente
Solución: un bot da respuestas predeterminadas, no razona ni usa herramientas. Un agente sí puede llamar herramientas: buscar en un calendario, agendar, consultar una base de datos. Esa capacidad de usar herramientas es la diferencia principal.

[00:25:00] Miguel/Paola (preguntas) – Costos en WhatsApp Web y compra de número
Con coexistencia, responder desde WhatsApp Web no tiene costo (Carlos lo confirma). Sobre dónde comprar el número para Cloud API: depende de dónde va a vivir el agente; si es en GoHighLevel, conviene comprar el número ahí directamente en vez de en Twilio, para evitar confusiones.

[00:27:00] Carlos – Migrar un número a Cloud API lo deja inutilizable en la app
Si migras el número de tu negocio a Cloud API, el número queda inutilizable como WhatsApp normal (no vuelve a servir en la app de celular).

[00:29:00] Carlos – Qué cambia el 1 de octubre: la ventana de 24 horas
Hoy (hasta el 30 de septiembre) tienes 24 h desde el último mensaje del contacto para responder gratis y con texto libre (sin plantilla). Recomienda mandar un mensaje a la hora 22 si el contacto no respondió, para intentar mantener la ventana abierta — con cuidado si esas horas caen de madrugada (ej. 4 a.m.), porque no conviene mandar mensajes a esa hora solo por sostener la ventana. A partir del 1 de octubre la ventana de 24 h se mantiene, pero el texto libre dentro de ella deja de ser gratis: se convierte en "mensaje de servicio" con costo. Meta cobrará todos los mensajes enviados por API (Cloud API o coexistencia) desde esa fecha; el costo por mensaje depende del país (se ve más adelante con la calculadora).

[00:31:00] Carlos – Plantillas fuera de la ventana de 24 h
Fuera de la ventana solo se pueden mandar plantillas aprobadas: de marketing, de utilidad y de autenticación (códigos de verificación, como el código que llega por Whatsapp al iniciar sesión en algo). Los mensajes de utilidad son para cuando el cliente ya interactuó contigo: recordatorios, seguimientos, etc. Advierte no intentar engañar a Meta mandando plantillas de marketing disfrazadas de utilidad: te la rechazan y te ponen un strike a la cuenta.

[00:33:00] Carlos – Se cobra por mensaje entregado, no por mensaje enviado
El mensaje de servicio (y el de utilidad) se cobra por mensaje entregado, no por mensaje enviado: si lo mandas y no se entrega, no se cobra. Recomienda que antes de terminar la clase todos entren a su WABA (guagua) y verifiquen o pidan a sus clientes que tengan una tarjeta de crédito o débito agregada en su Whatsapp Business Account, para evitar problemas.

[00:34:00] Carlos – Tabla de precios por país
Muestra la tabla oficial de Meta en dólares por mensaje (verificada al día anterior; Meta ya cambió precios 2 veces en lo que va de septiembre). Colombia es el país más barato de Latinoamérica: 0.008 USD por mensaje. Argentina es de los más caros junto con Perú: 0.026 USD (40 veces más caro que Colombia). Chile: 0.0200 USD. Perú es el más caro: 0.300 USD. Resto de Latam: alrededor de 0.013 USD. España: 0.0200 USD. Estados Unidos y Canadá son muy baratos: 0.0034 USD. El precio que pagas depende de dónde está registrada tu cuenta/número, no de dónde está el cliente: si tu cuenta está en México, pagas la tarifa de México aunque tengas clientes en otros países.

[00:40:00] Carlos – Poner límites (candados) en los agentes
Recomienda optimizar los flujos y no mandar mensajes tipo "biblia" que un lead no va a leer. Sugiere poner candados/rate limits: definir cuántos mensajes puede responder el agente antes de derivar a un humano o apagarse, porque un solo lead que pregunta sin parar (sin límite) puede quemar toda la factura de mensajes del mes.

[00:44:00] Carlos – Demo en vivo de la calculadora de costos
Presenta la calculadora que preparó para estimar el gasto mensual en Whatsapp. Demo con un ejemplo de mezcla de clientes 60/40 entre Argentina y Chile: de 1080 respuestas al mes, las primeras 1000 son gratis, así que solo se pagan 80 — resultado de ejemplo: 1.89 USD al mes. La calculadora da escenario optimista, conservador y pesimista (útil porque casi nadie sabe su número exacto de mensajes). Se puede descargar el resultado en PDF o copiar el link del escenario para guardarlo o mostrárselo a un cliente.

[00:47:00] Carlos – Repaso de la ventana de 24 h y las plantillas
Repite el mecanismo: el cliente escribe, se abre la ventana de 24 h para responder libremente; a partir del 1 de octubre cada respuesta dentro de esa ventana se cobra como mensaje de servicio. Si pasan 24 h desde la última respuesta del cliente, la ventana se cierra y solo se puede reanudar la conversación con una plantilla aprobada. Una plantilla puede tardar hasta 72 h en aprobarse una vez enviada, es por idioma, puede o no llevar variables, pero no puede iniciar ni terminar con una variable. La tabla de precios por país cubre los principales; para los que no aparecen hay una tarifa general.

[00:50:00] Carlos – Meta prefiere la prospección con sus propios anuncios
Lo que Meta quiere empujar es que cada contacto en frío que consigas venga de una campaña o anuncio de Meta; no le gusta la prospección en frío con números conseguidos por fuera.

[00:53:00] Carlos – Recomendación de migración y preguntas rápidas
Recomienda hacer la migración a Cloud API si el negocio ya tiene listas de difusión, y desconectarse bien antes de intentar conectar con otro BSP. Ronda de preguntas del chat: Valentina pregunta si al hacer publicidad de mensajes a Whatsapp se puede conectar a coexistencia — sí, sin problema. Juan Salcedo pregunta si los mensajes enviados como respuesta a anuncios de clic-a-Whatsapp cuentan dentro del cupo de 1000 — sí cuentan, pero corren en la ventana de 72 h. Nicolás pregunta si mandar mensajes desde el propio celular en coexistencia (no desde el CRM) también se cobra — no, esos no se cobran, pero advierte revisar los términos de tu BSP: por ejemplo Kapso puede contar esos mensajes enviados por celular dentro del cupo mensual que te da su plan, aunque Meta no te los cobre a ti.

[00:57:00] Carlos – Tarjeta de pago propia en el WABA
Recomienda tener la tarjeta de pago en tu propio WABA (no la del cliente): es la opción más limpia y te quita el riesgo de terminar financiando a un cliente si su cuenta se descontrola y empieza a mandar muchísimos mensajes de golpe.

[00:58:00] Carlos – Por qué los agentes nativos de Meta no le sirven para la mayoría de sus clientes
Los agentes de Meta (integrados directo en Whatsapp) cuestan 2 USD por millón de tokens, unos 4-5 centavos de dólar por respuesta, mucho más caro que un mensaje normal (0.0085 en México, 0.008 en Colombia). Usan el LLM propio de Meta, no se puede conectar otro modelo. Están excluidos por completo de salud, finanzas y gobierno, y muy limitados en alcohol, apuestas y medicamentos. No permiten configurar derivación a un humano y no tienen function calling (no pueden llamar herramientas externas). Por eso no le sirven para más de la mitad de sus clientes (clínicas, dentistas, seguros); solo podrían competir para un negocio con un flujo muy simple y preguntas básicas — pero ahí vuelve al punto de que el bot no es el producto.

[01:00:00] Carlos – Sectores excluidos y el costo si todos usaran subcuentas propias
Para clínicas, dentales, finanzas y seguros (excluidos de los agentes de Meta) hay que usar un CRM o un producto propio, como el SaaS que maneja su equipo. Menciona que si todos sus clientes conectaran WhatsApp y él absorbiera el costo, solo de WhatsApp estarían hablando de 10,000 dólares. El precio mínimo de las subcuentas que dan es de 11 dólares; si alguien ve un precio distinto, que lo reporte en Skool etiquetándolo a él o a soporte para ajustarlo.

[01:02:00] Carlos – Caso real: 24 días sin poder mandar mensajes por Meta
Cuenta el caso de un cliente al que Meta le bloqueó el envío de mensajes 24 días: el Display Name (nombre que aparece en Whatsapp de la subcuenta) tenía una marca, pero el sitio web apuntaba a un dominio sin relación con esa marca. Meta no explica por qué rechaza o banea, solo deja de aprobar — lo compara con una pareja tóxica que te ignora y no te dice por qué. Meta ha recortado mucho personal y gran parte de la revisión de cuentas de Whatsapp/Facebook la hacen bots con muchos falsos positivos; por lo complicado que es lidiar con la vía oficial y su mal soporte, herramientas como Evolution API se volvieron populares como alternativa. Regla clave: el nombre del negocio, el sitio publicado, la verificación y la política de privacidad tienen que contar la misma historia (ser consistentes entre sí).

[01:05:00] Carlos – Límites de mensajes sin verificar y tareas automáticas al transferir a humano
Sin verificación el límite de mensajes es bajo; para subirlo hay que verificar la cuenta e ir mandando mensajes para que Meta vaya aumentando el límite poco a poco. La función de llamadas no está disponible sin verificar. Cuando se activa una transferencia a humano, si la subcuenta tiene las notificaciones activadas se crea una tarea dentro del contacto para que llegue la notificación (a la app del celular, a un Wide Label de Google, o directo en la plataforma donde se transfirió el lead), y así se pueda dar seguimiento.

[01:07:00] Demo – Configuración del agente conversacional en GoHighLevel
Muestra la configuración del agente: elegir el modelo de IA, personalizar variables para los prompts, habilitar la solicitud/transferencia a humano con un mensaje final tipo "con gusto te paso con una persona del equipo", y definir si el bot se reactiva después de cierto tiempo (por ejemplo 8 horas desde el último mensaje tras ser transferido a un humano). También se puede activar seguimiento automático: si el contacto deja de responder, se manda un primer seguimiento a los X minutos y se puede configurar un segundo seguimiento.

[01:09:00] Carlos – Limitación clave de GoHighLevel: el Conversation AI no tiene tool-calling
A diferencia de los agentes de voz de la misma plataforma (que sí tienen MCPs y APIs), el agente de conversación por chat/Whatsapp de GoHighLevel no permite conectar herramientas externas (MCP) ni llamar a otros flujos todavía, aunque es una de las funciones más pedidas y votadas por la comunidad de GoHighLevel. Por esa limitación, algunos terminan saliéndose de GoHighLevel para construir sus agentes en otro lado.

[01:10:00] Demo – Prueba en vivo del agente: consulta y transferencia a humano
Manda un mensaje de prueba ("me das el precio de una limpieza dental") y el agente responde que la limpieza dental profesional cuesta 900. Muestra que se puede configurar que la IA se apague automáticamente cuando un humano toma la conversación. Prueba después el disparador de transferencia a humano mandando "quiero hablar con tu gerente".

[01:12:00] Carlos – El costo del modelo de IA es aparte del costo de WhatsApp
No recomienda montar los agentes de Whatsapp directamente dentro de GoHighLevel: aparte del costo del mensaje de Whatsapp, GoHighLevel cobra por separado el uso del modelo de IA, y por default usa un modelo caro. Se puede cambiar a un modelo más barato (menciona uno chino) para bajar ese costo extra.

[01:16:00] Carlos – Troubleshooting: webhooks, echo y tokens
Repaso técnico rápido: hay que configurar tanto el webhook de envío como el de recepción, revisar la Graph API Explorer para probar llamadas directas, y activar el flag/scope de "echo" en Wicloud para que el sistema detecte los mensajes que él mismo mandó y no los procese como si vinieran del cliente. Sobre tokens vencidos, sugiere revisar la fecha de expiración y regenerarlos antes de que caduquen para no perder la conexión.

[01:20:00] Carlos – Los @usuario de Whatsapp rompen los flujos basados en número telefónico
Advierte una complicación nueva: cuando un contacto activa un nombre de usuario (@usuario) con privacidad en Whatsapp, los mensajes entrantes llegan sin mostrar el número de teléfono. Esto rompe automatizaciones armadas en n8n u otras herramientas que identifican al contacto por su número.

[01:26:00] Carlos – Caso real: 50 leads marcados como "esperando respuesta" sin que llegara el mensaje
Cuenta el caso de una agencia que mandó mensajes automáticos a 50 leads mientras su WABA se había quedado sin saldo: los mensajes nunca se entregaron, pero el pipeline los marcó igual como "esperando respuesta", dando una falsa sensación de que todo iba bien.

[01:30:00] Carlos – Cómo y por qué volverse Meta Tech Provider
Explica el proceso para volverse Tech Provider de Meta: se necesita comprobante de registro fiscal (como el RFC), crear una app en Meta Developers, y pasar el App Review grabando videos en inglés por cada permiso solicitado. Toma unos 14 días más el tiempo de revisión de la app (de 2 a 20 días) y es gratis. La ventaja es que desbloquea el Embedded Sign-up nativo (onboarding de clientes directo en tu propia plataforma, sin depender de GoHighLevel, Kapso o Wicloud) y acceso a una línea de soporte directa con Meta, aunque de nivel más básico.

[01:36:00] Joaco/Carlos – Pausa para ronda de preguntas acumuladas
Carlos hace una pausa antes de pasar al tema de no quemar números nuevos. Joaco confirma que hay varias preguntas pendientes en el chat para revisar rápido antes de seguir.

[01:38:00] Mauro (pregunta) – Conectar su propio CRM directo a Cloud API sin BSP
Mauro pregunta cómo conectar su CRM propio directamente a la Cloud API de Meta sin depender de un BSP como Wicloud o Capso, usando "la forja" (el recurso de conocimiento que comparte Carlos) para reestructurar su desarrollo actual, que hoy está montado sobre Wicloud y GoHighLevel.

[01:40:00] Carlos – Qué da la forja: comandos, skills y conocimiento del backend
Solución: la forja entrega los comandos, los skills y el conocimiento cargado sobre cómo funciona el backend y el front de la integración con Whatsapp — qué endpoints llamar, qué tocar y qué no, y qué documentación revisar. Sirve como guía con buenas prácticas y recomendaciones, pero cada quien tiene que adaptar su propio desarrollo (front o back) para desconectarse del BSP y conectar directo con la API oficial.

[01:41:00] Carlos – Ser Meta Tech Provider es gratis y da soporte directo
Repite que hacerse Tech Provider de Meta no cuesta nada, aunque el proceso es un poco engorroso; a cambio da acceso a una línea de soporte directa con Meta, de nivel más básico pero directa.

[01:42:00] Participante (pregunta) – ¿Riesgo de baneo por mandar a pagar fuera de Whatsapp?
Un asistente cuenta que ya le pasó: corre campañas hacia Whatsapp y cierra la venta mandando al lead a pagar con Stripe o Mercado Pago fuera de la app, y pregunta si eso implica riesgo de baneo.

[01:43:00] Carlos – El baneo no es por redirigir a pago, sino por usar conexiones no oficiales
Aclara que mandar a un lead a pagar fuera de Whatsapp no es motivo de baneo por sí solo. El riesgo real aparece cuando se usa una herramienta de conexión no oficial (como Evolution API) para responder esos mensajes de la campaña; eso es más probablemente lo que causó el baneo del asistente, no el hecho de sacar al cliente a pagar en otra plataforma.

[01:44:00] Carlos – Por qué GoHighLevel solo deja conectar un número por coexistencia
No está seguro si es una limitación negociada con Meta o simplemente cómo armaron su sistema de inbox (que no distingue bien entre dos líneas distintas para que "no se crucen"). Si usas una conexión oficial no debería haber riesgo de baneo, salvo que no sigas buenas prácticas — el tema que viene a continuación.

[01:44:00] Joaco (pregunta de Ángel) – ¿Qué plan B hay para un cliente ya baneado?
Ángel pregunta qué opciones quedan para un cliente al que ya le banearon la cuenta. Carlos responde: si está usando una conexión oficial, comprar otro número; con una cuenta verificada de la comunidad se pueden conectar números ilimitados.

[01:46:00] Carlos – Diferencia entre los "Flows" oficiales de Meta y los flujos del dashboard de agentes
Aclara una confusión de una pregunta del chat: los "Flows" no son los flujos que se configuran en el dashboard de agentes de Whatsapp que él enseña, sino una función propia de la API oficial — menús interactivos con botones (o texto libre que el sistema detecta) que llevan a un flujo predefinido, por ejemplo "hablar con un asesor", "pedir informes" o "dar seguimiento a tu paquete". Requieren cuenta verificada, se compran aparte, y no se cobran ni como mensaje de servicio ni como plantilla.

[01:47:00] Carlos – Cuidado con las respuestas automáticas de la app de Whatsapp Business
Advierte sobre las respuestas automáticas configurables dentro de la propia app de Whatsapp Business (ej. "gracias por contactarnos, nuestro horario es..."): si tienes un agente con derivación a humano activa, hay que cuidar que ese mensaje automático no se quede activo cuando debería responder el agente o una persona, para no generar confusión con el cliente.

[01:48:00] Carlos – Riesgo de dejar la respuesta automática activa junto con el agente
Cuenta que a un cliente le pasó: si activas la respuesta automática de la app de Whatsapp Business mientras el agente tiene la derivación a humano configurada, el sistema puede interpretar que ya intervino una persona y el agente se apaga o deja de responder, sin que nadie esté realmente atendiendo la conversación.

[01:49:00] Carlos – Qué modelo de IA usar según el caso (tool-calling vs. conversacional)
Solución: para agentes de Whatsapp con mucho tool-calling recomienda un modelo tipo Sonnet, de los mejores en relación calidad-precio para llamar herramientas; para algo más conversacional y con poco tool-calling, un modelo más barato tipo Haiku funciona bien. No le gustan los modelos de Gemini para agentes. Le parecen muy lentos modelos como GPT-5 para este uso, y no ve necesario un modelo tipo Opus para una conversación de apertura por Whatsapp; modelos como el 4.1 todavía son utilizables para agentes.

[01:52:00] Carlos – Ronda de preguntas sobre límites y funciones nativas de GoHighLevel
Si ya estás en GoHighLevel y solo necesitas escalar de conversación a un humano, te puedes quedar con sus agentes conversacionales nativos, aunque no lo recomienda para casos más complejos. Sobre si hay un límite de uso de IA compartido en la cuenta: sí, existe un límite de tokens que se consume en conjunto entre generación de imágenes, respuestas de correo, el uso de modelos como OpenAI o Claude dentro de workflows y el asistente de la plataforma. Sobre la integración nativa con WooCommerce: sirve para consultar clientes que ya compraron en la tienda, pero no queda claro si permite consultar stock o mandar un link de carrito abandonado.

[01:55:00] Carlos – No quemar el número: portafolio verificado y consistencia de marca
Retoma el tema de cómo no quemar un número nuevo. Recomienda tener un portafolio comercial verificado, un correo con dominio propio (no un @gmail), y que el nombre del sitio, el display name y los datos de verificación cuenten la misma historia — por ejemplo, dominio imperioagentico.com, contacto @imperioagentico, sin mezclar con otra información.

[01:57:00] Carlos – Calentar el número: no usarlo "recién comprado" y tener una salida configurada
Nunca conectar un número recién comprado sin calentarlo primero. Siempre hay que tener una salida configurada, por ejemplo un flujo que se ejecute cuando alguien responde "baja".

[01:58:00] Carlos – Cómo calentar un número: mensajes reales, no una prueba a un conocido
Qué no hacer al calentar: no mandarle un mensaje de prueba a un conocido pidiéndole que conteste como si fuera un cliente. Sí es válido usarlo para tener conversaciones reales desde la aplicación (o desde Whatsapp Web) con familiares y amigos, y que ambos se agreguen mutuamente como contacto — eso sube la "salud" del número, porque si no te tienen agregado no se muestra el nombre ni la foto del contacto en la conversación.

[02:00:00] Carlos – Nunca prometas "0 riesgo de bloqueo", mensajes ilimitados gratis ni plazos fijos con Meta
Aunque uses la vía oficial, el riesgo de bloqueo nunca es cero, solo disminuye bastante. Nunca hay que prometerle a un cliente "mensajes ilimitados gratis", que "el bot nunca se equivoca" ni un plazo fijo de aprobación con Meta (como "queda aprobado en 3 días"): Meta no da garantías ni plazos, así que no hay que fiarse ni comprometerse a un deadline.

[02:02:00] Carlos – Duda sin resolver: orden de prioridad de los 1000 mensajes gratis entre países
Reconoce que hay cosas que ni él ha podido confirmar en foros oficiales: por ejemplo, si un cliente tiene contactos de varios países (pone el ejemplo de 600 de Argentina y 400 de Chile en la calculadora), no está claro en qué orden Meta va aplicando los mensajes gratis del cupo mensual — si le da prioridad a los países más baratos o a los más caros. Pide que si alguien lo confirma, lo comparta en la comunidad.

[02:03:00] Carlos – Puentes por QR (conexiones no oficiales): riesgos y cobro doble
Sobre los "puentes" por código QR, es decir conexiones no oficiales: no respetan bien la ventana de 24 h, y en pruebas de producción hubo leads viejos que fueron rechazados. Advierte que las plataformas que usan un pool de mensajes compartido pueden cobrar doble; recomienda siempre revisar el comunicado propio de la plataforma que se esté usando.

[02:04:00] Carlos – El nuevo MSP oficial de Meta anunciado este mes
Comenta el Message Service Provider oficial que Meta anunció apenas este mes: al probarlo le apareció que su cuenta de Facebook (no la de Whatsapp) no tenía acceso todavía, porque lo acaban de anunciar y hay un rollout gradual. Comparte en el chat la URL para probarlo, conectable directo a Claude Code o Codex vía Cloud MCP Transport.

[02:05:00] Carlos – Qué permite el MSP oficial de Meta: consultar, registrar y hasta enviar mensajes desde Cloud Code
Explica qué va a permitir hacer el nuevo MSP oficial una vez se habilite en la cuenta: consultar números y WABAs, listar, registrar y verificar códigos, crear, editar y revisar el estado de las plantillas, crear y configurar webhooks, y hasta mandar mensajes de Whatsapp directamente desde Cloud Code. Aclara que los mensajes siguen costando igual — no se vuelven gratis — pero ya no dependes de estar atado a un solo BSP o CRM.

[02:06:00] Carlos – Las 3 tareas para hoy antes del 1 de octubre
Cierra el bloque con 3 pendientes concretos: asegurarse de tener un método de pago en el WABA; si se trabaja con agencias o clientes, tener listo el multiplicador y los contratos que digan claramente quién absorbe o paga qué; y tener a la mano la calculadora de costos con números reales para decidir si conviene mantener el agente o el flujo tal como está, o ajustarlo.

[02:08:00] Carlos – Con GoHighLevel: revisar el multiplicador y acortar los mensajes
Si se usa GoHighLevel, revisar el multiplicador de reselling y si está activado el "revealing" (desglose de costos al cliente). Recomienda acortar las respuestas del agente ("bajar las burbujas de voz", es decir cada mensaje) para ser más eficiente y tratar de mantenerse dentro del cupo de 1000 mensajes gratis, o que el excedente sea el mínimo posible.

[02:10:00] Demo – Whatsapp Doctor: skill de Cloud Code para diagnosticar tu WABA
Presenta "Whatsapp Doctor", un skill de Cloud Code que desarrolló para revisar el estado de una cuenta de Whatsapp: se le da el Business ID del portafolio y hace una especie de radiografía completa — si el token está por caducar o le faltan permisos, si hay alguna app enganchada a los webhooks del WABA, la calidad y el modo del número, si ya está en coexistencia, etc. También puede mandar mensajes de prueba a un número destino para verificar que el handshake con Meta funciona bien. Si se conecta el repositorio del CRM, analiza el código en busca de versiones viejas de la Graph API, mensajes duplicados, mal manejo de la ventana de 24 h o el teléfono usado como llave única, y dice si la integración está lista para el 1 de octubre o qué le falta.

[02:11:00] Carlos – Cómo sacar el token de Graph API para usar las herramientas
Explica el paso a paso para conseguir el token que piden estas herramientas: crear una aplicación en Meta for Developers, entrar al Graph API Explorer (developers.facebook.com/tools/explorer), generar un "user token" pidiendo únicamente los permisos de Whatsapp Business Management y Whatsapp Business Messaging, iniciar sesión en la ventana de Facebook que se abre para confirmar identidad, copiar el token y pegarlo en la herramienta junto con el ID del WABA (el número de teléfono es opcional, pero entre más información se dé, mejor el diagnóstico).

[02:12:00] Ricardo (pregunta) – Qué proceso seguir con o sin coexistencia
Ricardo cuenta que ya compró y activó un número, pero todavía no lo vincula a ninguna app, y pregunta qué proceso seguir a partir de ahí, con o sin coexistencia.

[02:13:00] Carlos – Cómo decidir entre coexistencia o no
Solución: depende de si necesitas intervención humana y de si quieres tener el control y ver las conversaciones directamente en tu celular. Si vas a automatizar todo lo posible y solo quieres poder derivar a un humano hacia otro número donde puedas intervenir, coexistencia te sirve. Si vas a conectar el número a un CRM que ya tiene su propio inbox y vas a trabajar todo desde ahí (como GoHighLevel), puede que no necesites coexistencia — depende de lo que se busque.

[02:14:00] Carlos – El catálogo de Whatsapp no es compatible con coexistencia
Responde una pregunta de Miguel: el catálogo de productos de Whatsapp no funciona en modo coexistencia.

[02:15:00] Félix (pregunta) – Agente para una peluquería: seguimiento a llamadas perdidas
Félix va a montar un agente de Whatsapp con un CRM propio para una peluquería, y pregunta si ante una llamada perdida al teléfono fijo del negocio se puede disparar automáticamente un seguimiento por Whatsapp.

[02:16:00] Carlos – Guardar el lead, etiquetarlo y disparar el flujo desde la etiqueta
Solución: cuando entra la llamada, se guarda el contacto (o se actualiza si ya existe) y se le agrega una etiqueta si no contestó; esa etiqueta dispara un flujo que hace que el agente de Whatsapp mande el mensaje de seguimiento. Confirma que en GoHighLevel también es posible: dentro de la configuración del flujo del agente de voz, cuando alguien marca y cae a buzón o no contesta, se puede mover el contacto a una etapa del embudo tipo "llamada perdida", y ese movimiento dispara la acción de que el agente de Whatsapp responda.

[02:17:00] Carlos – Usar API oficial con CRM propio implica hacer plantillas y pagar más por el envío
Confirma con Félix: si va a usar la API oficial fuera de la ventana de 24 h con su propio CRM, está obligado a usar plantillas aprobadas, y el envío sale más caro que un mensaje de servicio dentro de la ventana.

[02:19:00] Coi (pregunta) – Automatizar ventas de catálogo por Whatsapp sin sacar al cliente de la app
Coi vende diseños para estampar remeras (varios diseños, mismo nicho de "estampadores"). Quiere que la gente que llega desde un anuncio conteste 2 o 3 preguntas dentro de Whatsapp y sea enviada directo a comprar, idealmente sin salir de la app.

[02:20:00] Carlos – Catálogo con la API oficial y confirmación automática por webhook
Solución: con la API oficial se puede crear un catálogo (producto, precio, servicio) y calificar al lead dentro del mismo Whatsapp. Para automatizar la confirmación de compra, recomienda usar el webhook de Stripe "checkout.session.completed": en cuanto se completa el pago, se dispara una acción automática que manda la confirmación del pedido por Whatsapp, un correo de seguimiento, o un enlace para que el cliente agregue más información — todo se puede automatizar sin intervención manual.

[02:21:00] Carlos – Su propio ejemplo: pedir correo y usuario de GitHub al comprar
Cuenta cómo lo hace él cuando alguien compra "la forja" en su página vía Stripe: pide correo, nombre y usuario de GitHub. El webhook "checkout.session.completed" agrega automáticamente a ese usuario al repositorio privado de GitHub, toma el contacto (nombre y correo) y lo manda a GoHighLevel como contacto con una etiqueta.

[02:23:00] Carlos – Anuncios de clic a Whatsapp: 72 horas de conversación libre por la campaña pagada
Explica que al correr un anuncio de clic a Whatsapp, cuando la persona da clic se le abre Whatsapp y manda un mensaje "eco" (ej. "estoy interesado en esto"). Esa conversación tiene 72 horas para mandar mensajes libres y sin costo, porque ya se está pagando la campaña de Meta. Recomienda usar esa ventana para calificar al lead, y poner una etiqueta al agente para que, si alguien escribe después de esas 72 h, una persona intervenga manualmente.

[02:24:00] Carlos – Separar ventas de soporte para no inflar la facturación de mensajes
Responde a Coi: una vez concretada la venta, conviene decirle al cliente que para dudas de soporte o servicio al cliente escriba a otro número, en vez de seguir esa conversación dentro del mismo flujo de ventas — así no se sigue facturando esos mensajes como parte de la campaña.

[02:26:00] Carlos – Con BSPs como Kapso también se puede automatizar casi todo
Confirma que desde Kapso se puede hacer prácticamente todo lo visto en la sesión: llamar un webhook, una API, revisar stock, un Google Sheets, disparar un flujo de n8n, etc. — lo más común se puede hacer incluso sin salir de la misma plataforma, aunque hay funciones exclusivas de otros proveedores tipo "Tech Rider".

[02:27:00] Gustavo (pregunta) – Automatizaciones con la subcuenta de Imperio Agéntico y un chip Telcel en Tabasco
Gustavo se presenta: está en Tabasco, México, compró un chip de Telcel, entró a la comunidad porque quiere ser agencia y vender estos sistemas, y quiere armar su landing page para captar leads. Pregunta qué pasa si conecta el número de su cliente a GoHighLevel.

[02:28:00] Carlos – Cómo conectar el número del cliente en GoHighLevel: elegir coexistencia
Responde a Gustavo: para conectar el número de su cliente recomienda escoger la opción de coexistencia a través de Facebook, agregándolo a un portafolio comercial (todo el proceso que mostró en la presentación); eso permite ver las conversaciones tanto en la plataforma como en el celular al mismo tiempo.

[02:29:00] Carlos – Escalar a varios clientes requiere tu propia cuenta de agencia
Advierte que si se quiere vender el agente y conectarlo a Whatsapp para varios clientes, hace falta una cuenta de agencia (la básica de 97 dólares da 3 subcuentas). Sin eso, uno se queda administrando desde la cuenta gratuita de la comunidad, con logins distintos y sin ser el administrador directo de esas subcuentas.

[02:33:00] Emilio (caso) – Cuenta bloqueada por "triangulación" al compartir el admin con el cliente
Emilio cuenta que él y su cliente eran administradores de la misma cuenta de Meta al mismo tiempo sin coordinarse, y terminaron con la cuenta bloqueada por "triangulación"; tuvo que crear una cuenta nueva. Ahora, verificando el portafolio comercial, ya subió su RFC y un comprobante de domicilio (recibo de luz), pero la verificación va lenta.

[02:34:00] Carlos – La verificación del portafolio necesita RFC más un documento con tu nombre
Aclara: además de la constancia de situación fiscal, se necesita otro documento que confirme el nombre de la persona, como un recibo de luz o agua a su nombre.

[02:35:00] Emilio (caso) – Socio extranjero sin forma de acreditar identidad en México
Emilio explica que su socio es argentino y no tiene forma de acreditar su existencia legal en México (sin pasaporte ni nacionalidad), así que Emilio prestó su propia tarjeta de Mercado Libre para pagar y tienen un contador que paga los impuestos con el dinero del producto — pide asesoría sobre cómo manejar esto correctamente.

[02:37:00] Carlos – Riesgo de evadir categorías restringidas de Meta con otras palabras
Emilio cuenta que vende un producto que podría clasificar como médico (tecnología de "energía Tesla y Lakhovsky"), pero lo etiquetó como "tecnología" en su página para evitar sanciones de Cofepris. Carlos advierte: si el producto realmente cae en una categoría restringida (salud, vivienda, tabaco, alcohol, apuestas) y se intenta evadir con otras palabras para no ser detectado, no es que esté prohibido, pero sí se restringe el alcance; intentar evadirlo puede funcionar un tiempo, hasta que Meta lo detecte y termine baneando la cuenta.

[02:38:00] Emilio (pregunta) – Automatizar el flujo de Whatsapp hasta agendar una videollamada
Emilio ya tiene armado el dashboard del agente pero no lo ha conectado a las APIs. Su objetivo es automatizar la conversación que hoy responde manualmente su socio desde que el lead llega por un anuncio de clic a Whatsapp, hasta lograr agendar una videollamada donde se explica el producto en persona — así ellos pueden enfocarse en producción en vez de estar atendiendo el chat. Carlos pregunta si ya tiene un CRM o usa Google (Calendar) para agendar.

[02:41:00] Alan Gerry (pregunta) – ¿Se necesita permiso del cliente para mandar mensajes de promoción?
Alan cuenta que su base de datos son clientes de México y Estados Unidos (la mayoría en EE. UU.). Pregunta si, como entendió, mandar mensajes de promoción requiere pedir un permiso o aprobación explícita al cliente (algo como "sí, autorizo que me envíen promociones").

[02:42:00] Carlos – No es obligatorio, pero sí recomendable
Aclara que no es obligatorio pedir ese permiso explícito para mandar plantillas de marketing, aunque sí es una buena práctica tenerlo documentado.

[02:44:00] Carlos – Cómo se dispara una plantilla vía API: endpoint, idioma y variables
Explica que hay un endpoint específico para mandar a llamar una plantilla: se especifica el idioma, el nombre de la plantilla, y si lleva variables (nombre, fecha, monto, etc.) hay que mapear esas variables.

[02:44:00] Carlos – Si el número está conectado a GoHighLevel, no puedes disparar plantillas desde n8n directamente
Le señala a Alan un problema de arquitectura: si el número está conectado a GoHighLevel, los mensajes del cliente llegan a través de GoHighLevel, así que no puede simplemente mandar a llamar la plantilla desde n8n — primero tendría que resolver cómo sacar esos mensajes desde GoHighLevel hacia n8n.

[02:47:00] Carlos – El webhook de GoHighLevel solo espera respuesta un minuto
Advierte que si todo el procesamiento pasa por GoHighLevel hacia n8n y ahí hay muchas herramientas encadenadas (tool calling) o un LLM más lento, y el flujo completo tarda más de un minuto, va a dar error: GoHighLevel deja de escuchar ese webhook después de ese tiempo. Con un flujo simple y un LLM rápido y barato, en cambio, sí puede funcionar sin problema.

[02:47:00] Alan Gerry – Su propia arquitectura: retraso intencional y plataforma "Dentia" en vez de GoHighLevel
Cuenta que un cliente suyo prefiere que las respuestas tarden, así que usa una cola (mecanismo tipo "Ready") para esperar entre uno y minuto y medio y agrupar los mensajes, para que se sienta más humano. Explica que él no usa GoHighLevel ni Wicloud: arma su propia arquitectura con n8n jalando los mensajes y su propia base de datos, sobre una plataforma mexicana de agendamiento llamada "Dentia"; él solo construye la interfaz encima.

[02:49:00] Alan Gerry (pregunta) – A veces Sonnet arma mal un nodo del flujo de n8n
Pregunta si a Carlos le ha pasado que, usando Sonnet para construir flujos de n8n, algún nodo del workflow le aparezca marcado con un signo de interrogación por haber quedado mal armado — dice que a él le ha pasado varias veces.

[02:49:00] Carlos – No es el modelo: faltan los MCP y las Skills correctas
Responde que no cree que sea un problema del modelo, sino que probablemente falten el MCP y las Skills correctas para que el agente entienda cómo funciona n8n dentro de Claude Code. Menciona que él dio una clase específica sobre esto — crear flujos de n8n desde Claude Code — donde comparte un repositorio con la conexión al MCP oficial y todas las Skills necesarias.

[02:51:00] Maurice Ferraro (pregunta) – ¿Cómo calentar un número que ya conectó directo a la Cloud API?
Maurice cuenta que compró un número y lo metió directo a la Cloud API sin hacer antes el paso de mandar mensajes a la familia o ir agregando contactos poco a poco. Pregunta si puede calentarlo de alguna forma ya estando en la Cloud API, o si le convendría meterlo primero a Whatsapp normal, calentarlo mandando mensajes a la familia, y después desconectarlo para conectarlo a la Cloud API o a coexistencia.

[02:51:00] Carlos – Calentar el número importa para coexistencia, no tanto para la Cloud API
Le dice a Maurice que no desconecte ni reconecte nada, porque eso perjudica la salud del número. Explica que calentar el número es un tema más relevante cuando se usa coexistencia; con la Cloud API oficial no hay tanto de qué preocuparse si se siguen las buenas prácticas: portafolio comercial verificado, nombre para mostrar (display name) y foto configurados, etiquetar correctamente las plantillas de marketing (sin disfrazarlas de utilidad), evitar el spam, y tener un flujo de opt-in/opt-out para que la gente se pueda dar de baja. Con la API oficial y el portafolio verificado, ya no es necesario calentar el número.

[02:53:00] Joaco – Invitación a seguir a Carlos en Instagram y anuncio de rebrand en el classroom
Joaco cierra invitando de nuevo a seguir el Instagram de Carlos para llegar a los 2 000 seguidores, y anuncia que la grabación y los recursos de la sesión se van a compartir pronto. Comenta que están reordenando el classroom: crearon un módulo de "agéntico" para quienes se están integrando o quieren actualizar su ruta de aprendizaje, donde vivirán estas masterclasses ordenadas de la más reciente hacia atrás, sin un hilo conductor fijo, y que conviene consultar el módulo cuando necesiten profundizar en un tema.

[02:54:00] Joaco – Nuevo apartado de complementos para Codex y Claude Code, y se suma Javier a la comunidad
Anuncia un nuevo apartado de "complementos" en el classroom con recursos que aplican a cualquier arnés de código (Codex, Claude Code), adelanta que vienen más novedades relacionadas con Codex, y menciona que Javier se suma como parte del equipo de la comunidad. Introduce el tema de "la forja" (Forge) para quienes quieran saber de qué se trata.

[02:56:00] Cierre
Carlos agradece y cierra: dice que quedó muy buena la masterclass y que probablemente rompieron récord de duración con las 3 horas de sesión. Avisa que la grabación va a estar disponible junto con todos los recursos mencionados (la presentación, Whatsapp Doctor, la guía para revisar tu WABA), y que ya se verá qué tema se aborda la próxima semana. Invita a dejar comentarios en la comunidad, recuerda las sesiones de "Hola" de lunes y jueves con Joaco, de donde suelen salir ideas para próximas clases, y avisa que al día siguiente hay sesión de "Hola" por la mañana y sesión vespertina de soporte. Joaco se despide del equipo y Carlos agradece, cerrando la sesión.

## Resumen

Carlos Domínguez y Joaco Malig dieron esta masterclass —la primera con el nuevo formato de la comunidad, que deja atrás las sesiones de "Vibecodear en Acción"— centrada en el cambio de cobro de WhatsApp que entra en vigor el 1 de octubre. Carlos explicó a fondo la diferencia entre coexistencia (usar el número también desde el celular) y la Cloud API oficial (pensada para automatización total), cómo se calculan los costos por país y por tipo de plantilla, y qué hay que dejar listo antes de la fecha límite: método de pago en el portafolio comercial, plantillas bien etiquetadas y, para quienes revenden el servicio, definir quién absorbe el costo extra de los mensajes.

Buena parte de la sesión giró en torno a las limitaciones reales de GoHighLevel (su Conversation AI sin tool-calling, el límite de un solo número por coexistencia, la ventana de un minuto en sus webhooks) y a cómo evitar que una cuenta de WhatsApp se banee: no usar puentes por QR, no prometer "0 riesgo de bloqueo", calentar los números antes de conectarlos y mantener la marca y el portafolio verificados. Carlos presentó también sus propias herramientas —una calculadora de costos, Whatsapp Doctor (una skill de Claude Code para diagnosticar el estado de un WABA) y el nuevo MSP oficial de Meta con soporte para Claude Code— y compartió varios casos reales de clientes, desde cuentas bloqueadas por "triangulación" hasta números vetados por Meta durante semanas.

La segunda mitad de la sesión se abrió a preguntas del público, con casos concretos de agencias construyendo sus propios flujos: automatizar el seguimiento de llamadas perdidas en una peluquería, vender por catálogo sin sacar al cliente de WhatsApp, verificar portafolios con socios extranjeros, y decidir entre GoHighLevel, un BSP como Kapso o una arquitectura propia con n8n. Cerraron con anuncios de la comunidad: reorganización del classroom en módulos, un nuevo apartado de complementos para Codex y Claude Code, y la incorporación de Javier al equipo.
