---
name: produccion-video
description: Preparar grabaciones y editar videos de negocios con cámara, capturas reales, demos e insertos para Reels y Shorts. Usar cuando el usuario pida guiones, planes de rodaje, inventario, montaje, correcciones o control de calidad de videos de negocios.
---

# video

Trabajá en español argentino, con tono profesional y descontracturado. Conservá la voz y el sentido de la persona protagonista. Separá siempre lo implementado, lo probado y lo posible; no inventes métricas, resultados, integraciones ni funcionalidades.

## Elegí el modo

- **Preparar grabación:** objetivo y público, gancho, guion natural, tabla por actos, lista de planos/capturas, textos en pantalla y CTA. Leé [preparar.md](references/preparar.md).
- **Editar material:** primero inventariá y revisá los archivos; después proponé o ejecutá una secuencia coherente priorizando la voz original. Leé [editar.md](references/editar.md).
- **Corregir un punto:** cambiá solo lo pedido y conservá el resto del montaje, diseño y audio.

## Contrato visual y de seguridad

- Usá las pautas de marca que facilite el usuario; si faltan, pedilas o señalá el supuesto. Consultá [marca-video.md](references/marca-video.md).

- Salida predeterminada: MP4 vertical 1080x1920, 9:16, salvo que el pedido o la fuente indiquen otra cosa.
- Usá los recursos y colores provistos por el usuario; no rediseñes la marca sin autorización. Componé para móvil con márgenes seguros.
- Textos breves, legibles y con contraste. Los insertos deben explicar etapas, entradas/salidas, decisiones o comparaciones; no decorar.
- Nunca dejes visibles OBS, editores, escritorio ajeno, pestañas, barra de direcciones, notificaciones, credenciales, tokens o datos personales. Revisá especialmente transiciones, comienzos y finales.
- Preferí procesamiento local y FFmpeg. Usá HyperFrames para motion cuando esté disponible, siguiendo su skill. No uses APIs pagas, avatares, reemplazo de voz, publicación ni envíos sin autorización explícita.

## Evidencia y entrega

Usá las etiquetas **Inventariado**, **Editado**, **Revisado** y **Exportado** con precisión. Antes de entregar, leé [qa.md](references/qa.md), verificá resolución, proporción, reproducción, audio, legibilidad, encuadres y sincronización. No digas "revisado completo" si solo viste una muestra. Conservá originales y exportá una versión identificable junto con los editables necesarios.

## Recursos reutilizables

- Plantillas de briefing y montaje: [plantillas-video.md](references/plantillas-video.md).
- Inventario técnico local: `scripts/inventory_media.py`. Ejecutá `python scripts/inventory_media.py <carpeta>`; usa `ffprobe` si está disponible y no modifica archivos.

## Ejemplos de pedidos

- "Prepará un Reel sobre esta implementación de n8n para dueños de pymes."
- "Inventariá estos clips y armá una primera secuencia vertical sin inventar resultados."
- "Corregí la aparición de OBS en el segundo 16 sin rehacer el resto del video."
