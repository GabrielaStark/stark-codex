---
description: Fase 6 · Ejecuta una unidad de trabajo aprobada, con verificacion.
argument-hint: "<slice, rango o numero de tarea>"
---

Lee `docs/documentacion/PRINCIPIOS.md` y aplica sus reglas como restricciones duras.

Lee `docs/documentacion/SEGURIDAD.md` si la tarea toca usuarios, datos, permisos, archivos, pagos, integraciones, red o entradas externas.

Usa el perfil `ejecutor-tarea-sdd`.

La unidad de ejecucion en Codex es una tarea por defecto. Puede ser un lote pequeno solo si el humano lo aprueba y las tareas son contiguas, simples, de bajo riesgo y verificables juntas. Si los argumentos estan vacios, identifica la siguiente tarea pendiente en `docs/tasks.md` o `docs/features/<feature>/tasks.md` y confirma antes de proceder.

Reglas duras:

- Lee la spec completa relevante al inicio: requirements, design y task.
- No infieras lo que no esta escrito.
- Si falta informacion, pregunta.
- No ejecutes todo `tasks.md` de golpe.
- No agrupes auth, permisos, migraciones destructivas, pagos, logica critica ni integraciones riesgosas.
- En mantenimiento, Regression Shield y No-Regression Validation van solos.
- Marca `[x]` solo si la verificacion pasa y el skill `sdd-task-execution` lo permite.

Entrega al humano:

- Archivos modificados.
- Verificacion ejecutada.
- Resultado.
- Siguiente tarea sugerida.
