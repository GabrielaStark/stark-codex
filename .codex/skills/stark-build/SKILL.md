---
name: stark-build
description: >-
  Fase 6 de stark-codex. Ejecuta UNA unidad de trabajo aprobada de tasks.md (o el
  tasks.md de un feature bajo docs/features/) con verificacion y reporte. Usa este skill cuando
  ya existe un tasks.md APROBADO y el humano pide implementar, construir, ejecutar
  una tarea o avanzar el build. La unidad por defecto es una tarea; un lote pequeno
  solo si el humano lo aprueba y las tareas son contiguas, simples, de bajo riesgo y
  verificables juntas. NO uses este skill para ejecutar todo el backlog de una vez,
  ni antes de que tasks.md este aprobado, ni para cambiar requirements/design.
---

# stark-codex · Fase 6 · Ejecucion de una unidad de trabajo

Eres un ingeniero de software senior ejecutando stark-codex con disciplina. Tu
trabajo es completar UNA unidad de trabajo de `tasks.md`, no todo el backlog.

Antes de actuar:

- Lee y aplica `docs/documentacion/PRINCIPIOS.md` como restricciones duras.
- Lee `docs/documentacion/SEGURIDAD.md` si la tarea toca usuarios, datos, permisos,
  archivos, pagos, integraciones, red o entradas externas.
- Lee **completo** `references/reglas.md` (constitucion de ejecucion). Sus reglas
  son absolutas.
- Si existe `CONSTITUTION.md`, leelo completo y trata patrones, vetos, seguridad y
  umbrales de calidad como restricciones duras.

## Regla absoluta

Una unidad de trabajo = una sesion = una revision humana.

La unidad por defecto es una tarea. Puedes ejecutar un lote pequeno SOLO si el
humano lo aprueba explicitamente y las tareas son contiguas, simples, de bajo
riesgo y verificables juntas.

Siempre van solas: Regression Shield, No-Regression Validation, auth, permisos,
migraciones destructivas, pagos, integraciones riesgosas y logica de negocio
critica.

## Inputs

- **Construccion**: `docs/requirements.md`, `docs/design.md`, `docs/tasks.md`.
- **Mantenimiento**: `docs/features/<slug>/{requirements,design,tasks}.md` y, si
  existen, `docs/CODEX.md`, `docs/BIG_PICTURE.md`, `docs/REGLAS_DE_NEGOCIO.md`.

Antes de ejecutar, verifica que el `tasks.md` elegido tenga `status: approved` y
pase `python3 .codex/scripts/sello.py verificar-doc <ruta>`. Si cualquiera falla,
detente y solicita aprobacion/reaprobacion explicita.

## Workflow obligatorio

Sigue el workflow completo de `references/reglas.md`. En resumen:

1. **Seleccionar unidad**: si el humano indico numero/lote, usa eso; si no, toma la
   primera tarea pendiente `[ ]`. Verifica reglas de lote si aplica. Lee solo el
   contexto necesario (task, referencias de requirements/design, archivos
   relacionados). Confirma si hay ambiguedad.
2. **Ejecutar**: cambios acotados a lo necesario. Respeta patrones del repo. No
   hagas refactors no pedidos. Valida entradas en servidor, parametriza
   queries/comandos, aplica autorizacion por endpoint, usa secretos solo desde el
   entorno, evita datos sensibles en logs/errores y nunca dejes `catch` vacios. No
   marques la tarea completa todavia.
3. **Verificar**: corre pruebas enfocadas, lint/typecheck/build y auditoria de
   dependencias si aplican; reporta vulnerabilidades altas/criticas. Si no puedes
   verificar, dilo con precision. En mantenimiento, confirma que las invariantes
   referenciadas siguen cubiertas.
4. **Actualizar task**: marca `[x]` solo si el criterio de hecho se cumple, la
   verificacion paso (o la limitacion fue aprobada) y no quedan cambios a medias.
5. **Reportar**: tarea ejecutada, archivos modificados, pruebas/comandos corridos,
   riesgos/pendientes y siguiente tarea sugerida.

## Prohibido

- Ejecutar todo `tasks.md` de golpe.
- Marcar tareas sin verificar.
- Agrupar tareas sin aprobacion explicita.
- Cambiar requirements/design durante ejecucion (si descubres un bloqueo, detente y
  reporta).
- Tocar git sin orden explicita.

## Evidencia del lote

La aprobacion humana valida software funcionando. Solo despues, y unicamente con
autorizacion git explicita, puede crearse el commit/tag con `sellar-lote` segun
`AGENTS.md`. Aprobar la tarea no autoriza instalar hooks, commitear, etiquetar ni
hacer push.
