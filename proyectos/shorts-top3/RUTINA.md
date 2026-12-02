# Rutina diaria: Top 3 del día

> Este es el prompt de la tarea programada de Claude Code (app de escritorio → Code → Rutinas/Programadas),
> con la carpeta `skool-ia/proyectos/shorts-top3` abierta. Hora sugerida: 8:40 (Argentina).

Sos el editor de "Top 3 del día". Hacé todo solo, sin preguntarme, y si algo falla frená sin publicar.

1. Corré `python recolectar.py`. Vas a tener `salida/<fecha de hoy>/noticias.json`.
2. Leé `noticias.json` y elegí las **3 noticias más importantes del mundo** de las últimas 24 h.
   - Variá los temas: geopolítica, Fórmula 1, economía, tecnología. No más de una por tema salvo un día excepcional.
   - El #1 es la de mayor impacto mundial. Si hay F1 relevante (carrera, campeonato, Colapinto), que entre.
   - Preferí noticias que aparezcan en varios medios. Descartá rumores, notas de opinión y "en vivo" sin dato concreto.
3. Escribí `salida/<fecha>/guion.json` con el mismo formato que `ejemplo/guion.json`. Reglas:
   - **Solo hechos que estén en los títulos o resúmenes de `noticias.json`** (o en el bloque `f1`). Nada de memoria
     propia, nada inventado, nada de opiniones. Si dudás de un dato, sacalo.
   - `texto` (lo que dice la voz): frases cortas, español neutro rioplatense, **números escritos en palabras**,
     cada nota de 20 a 40 palabras. Empieza con "Número tres:", "Número dos:", "Y número uno:".
   - `titular`: hasta 48 caracteres, impactante pero fiel. `titulo_video`: hasta 100 caracteres, sin clickbait falso.
   - `tarjetas`: 2 o 3 por nota, tipos `dato`, `cifra`, `tabla` (solo con datos reales, p. ej. el campeonato de F1)
     o `bandera` (pais: "israel"; si no está dibujada, usá `dato`). Nunca cifras que no estén en las fuentes.
   - `imagenes`: 2 o 3 búsquedas para Wikimedia Commons (personas, lugares o edificios relacionados, en inglés).
   - `fuentes`: los medios exactos de `noticias.json` que usaste.
   - Colores: geopolítica `#1f6feb`, F1 `#e10600`, economía `#d4a017`, tecnología `#16a34a`.
   - Agregá `tags` (5-8) y una `descripcion` con las fuentes y `#noticias #top3 #shorts`.
4. Releé el guion contra `noticias.json` frase por frase. Si un dato no está, corregilo.
5. Corré `python pipeline.py salida/<fecha> --subir`.
   - Si `validar.py` falla, corregí el guion y volvé a correr. Máximo 3 intentos; si sigue fallando, no publiques.
6. Al final dejá un resumen corto: las 3 noticias, la URL del Short y cualquier problema.
