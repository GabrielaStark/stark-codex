---
name: sdd-task-execution
description: Use when executing a single task from an approved SDD tasks.md. Defines the one-task discipline, verification expectations, and completion report.
metadata:
  short-description: Ejecutar una tarea SDD
---

# SDD Task Execution — Constitucion

## Proposito

Ejecutar una sola tarea de un `tasks.md` aprobado manteniendo trazabilidad, verificacion y control humano.

## Reglas

- Una tarea por sesion.
- Leer requirements/design solo en las secciones relevantes.
- Cambios pequenos y enfocados.
- Tests o verificacion antes de marcar `[x]`.
- No tocar git salvo orden explicita.

## Checklist antes de marcar `[x]`

- [ ] La tarea seleccionada era la correcta.
- [ ] Se cumplieron todos los sub-pasos aplicables.
- [ ] Se cumplio el criterio de hecho.
- [ ] Se ejecutaron pruebas/comandos relevantes o se documento por que no.
- [ ] En mantenimiento, las invariantes referenciadas siguen protegidas.
- [ ] No se modificaron requirements/design sin volver al gate humano.

## Reporte final obligatorio

```markdown
Tarea ejecutada: [N. titulo]

Archivos modificados:
- ...

Verificacion:
- Comando: ...
- Resultado: ...

Notas:
- ...

Siguiente tarea sugerida:
- [N+1. titulo]
```

