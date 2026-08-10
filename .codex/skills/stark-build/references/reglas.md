# stark-codex Task Execution — Constitucion

## Proposito

Ejecutar una unidad de trabajo de un `tasks.md` aprobado y sellado manteniendo
trazabilidad, verificacion y control humano.

## Reglas

- Una unidad de trabajo por sesion.
- Por defecto, una unidad = una tarea.
- Un lote pequeno solo se permite si el humano lo aprueba y las tareas son contiguas, simples, de bajo riesgo y verificables juntas.
- Regression Shield, No-Regression Validation, auth, permisos, migraciones destructivas, pagos, integraciones riesgosas y logica de negocio critica siempre van solos.
- Leer requirements y design completos una vez al inicio, ademas del contexto de la
  tarea. No inferir lo que no esta escrito.
- Cambios pequenos y enfocados.
- Tests o verificacion antes de marcar `[x]`.
- No tocar git salvo orden explicita.
- Leer `CONSTITUTION.md` si existe y no contradecirla silenciosamente.
- La entrega debe funcionar y ser demostrable; compilar no sustituye el gate humano.

## Checklist antes de marcar `[x]`

- [ ] La unidad seleccionada era la correcta.
- [ ] Se cumplieron todos los sub-pasos aplicables.
- [ ] Se cumplio el criterio de hecho.
- [ ] Se ejecutaron pruebas/comandos relevantes o se documento por que no.
- [ ] Se cumplieron los umbrales de `CONSTITUTION.md`, si existe.
- [ ] Se revisaron seguridad y dependencias en la superficie tocada.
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
