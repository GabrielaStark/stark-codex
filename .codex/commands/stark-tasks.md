---
description: Fase 5 · Descompone design en tasks ejecutables.
argument-hint: "[slug-feature en mantenimiento]"
---

Lee `docs/documentacion/PRINCIPIOS.md` y aplica sus reglas como restricciones duras.

Lee `docs/documentacion/SEGURIDAD.md` si el design incluye usuarios, datos, permisos, archivos, pagos, integraciones, red o entradas externas.

Precondicion: el design correspondiente debe estar aprobado por el humano. Si no lo esta, detente y pide aprobacion.

Enruta segun el caso:

- **NUEVO / REINGENIERIA**: usa el perfil `descompositor-tareas` para producir `docs/tasks.md`.
- **MANTENIMIENTO**: usa el perfil `descompositor-riesgo-mantenimiento` para producir `docs/features/<slug>/tasks.md`.

Construccion debe priorizar walking skeleton y rebanadas verticales salvo que `delivery_strategy: layered` indique otra cosa.

Mantenimiento debe ordenar por riesgo: Regression Shield primero y No-Regression Validation al final.

Cada tarea debe ser verificable. Cuando sea posible, debe producir una funcionalidad visible o demostrable, no solo una capa interna aislada.

Gate humano: `tasks.md` requiere aprobacion antes de `/stark-build`.
