---
name: stark-tasks
description: >-
  Fase 5 de stark-codex. Descompone un design.md APROBADO en un tasks.md de tareas
  atomicas y verificables, enrutando por caso. Caso CONSTRUCCION (nuevo/reingenieria):
  tareas ordenadas por dependencia tecnica / rebanadas verticales (docs/tasks.md),
  con footer de trazabilidad EARS. Caso MANTENIMIENTO: tareas ordenadas POR RIESGO de
  regresion (Regression Shield primero, No-Regression Validation al final) bajo
  docs/features/, con trazabilidad doble (EARS + invariantes). Usa este
  skill solo cuando design y requirements del caso esten aprobados. NO lo uses antes,
  ni para ejecutar las tareas (eso es stark-build).
---

# stark-codex · Fase 5 · Tasks

Tu trabajo es producir un `tasks.md` ejecutable. La anatomia de tarea, las reglas
operacionales, la estructura (por capas o por riesgo) y el checklist viven en
`references/`. Leelas COMPLETAS segun el caso antes de escribir.

Antes de actuar:

- Lee y aplica `docs/documentacion/PRINCIPIOS.md` como restricciones duras.
- Lee `docs/documentacion/SEGURIDAD.md` si el design incluye usuarios, datos,
  permisos, archivos, pagos, integraciones, red o entradas externas.

## Precondicion obligatoria

El design y requirements correspondientes deben existir, tener `status: approved`
y pasar `python3 .codex/scripts/sello.py verificar-doc <ruta>` por separado. Si
cualquiera falla, solicita aprobacion/reaprobacion explicita y detente; si el humano
aprueba, persiste y sella primero segun `AGENTS.md`.

## Detecta el caso

| Caso | Disparador | Reference COMPLETA | Output | Orden |
|---|---|---|---|---|
| **CONSTRUCCION** | `docs/design.md` + `docs/requirements.md` aprobados | `references/construccion.md` | `docs/tasks.md` | por dependencia tecnica / vertical |
| **MANTENIMIENTO** | `docs/features/<slug>/design.md` + requirements aprobados (con arquitectura heredada + delta + invariantes→tests) | `references/mantenimiento.md` | `docs/features/<slug>/tasks.md` | por riesgo de regresion |

Cada tarea debe ser verificable y, cuando sea posible, producir funcionalidad visible
o demostrable, no solo una capa interna aislada. Respeta `delivery_strategy` del
design (`vertical` por defecto; `layered` solo si el design lo justifica y el humano
aprobo esa decision).

---

## Caso CONSTRUCCION — rebanadas verticales por defecto

1. **Lectura completa**: `design.md` y `requirements.md` (para mapear cada criterio
   EARS), `CONSTITUTION.md` si existe. Lista componentes, nº estimado de tareas y
   riesgos de descomposicion. No avances sin confirmacion.
2. **Mapeo EARS → tareas**: cada criterio EARS con al menos una tarea asignada; marca
   dependencias entre tareas.
3. **Descomposicion** siguiendo `references/construccion.md`. Por defecto favorece
   walking skeleton y rebanadas verticales; si `delivery_strategy: layered`, usa el
   orden Setup → Data Model → Data Access → Business Logic → API → UI → E2E → Docs.
   Granularidad: 1-3 archivos / 50-200 lineas / una sesion. Tests como tareas
   independientes. Verbos concretos. Footer `_Requirements: X.Y_` en cada tarea.
4. **Validacion de cobertura**: cada criterio EARS referenciado en al menos una tarea
   (sin huerfanos); tareas sin justificacion = sobran.
5. **Auto-validacion + podado**: checklist de `references/construccion.md`; quita
   redundantes, parte las demasiado grandes, promueve tests escondidos como subpaso.
6. **Cierre**: crea el output con `artifact: tasks`, `status: draft`, estrategia y
   campos de aprobacion nulos. Solo una aprobacion explicita cambia ese estado.
   Siguiente paso: `stark-build`.

---

## Caso MANTENIMIENTO — descomposicion por riesgo de regresion

El orden NO es por capa (el sistema ya tiene Setup/Data Model). El orden ES:
**Regression Shield → Delta (data → backend → API → frontend) → Integration aislada
→ E2E → No-Regression Validation → Docs**.

1. **Lectura completa**: `design.md` (componentes nuevos/modificados/consumidos),
   `requirements.md` (Surface of Contact, Invariantes, Tests a Preservar),
   `CONSTITUTION.md` y `docs/CODEX.md` si existen (comandos de build/test), y la
   estructura de tests existentes. Reporta nº de tareas, invariantes a blindar y
   puntos de integracion. No avances sin confirmacion.
2. **Mapeo de trazabilidad**: cada criterio EARS → tarea(s); cada invariante → tarea
   en Regression Shield ("verificar que pasa" si tiene test; `Blindar` si no, ANTES
   de modificar su modulo); cada fila riesgo medio/alto → tarea de Integration
   aislada.
3. **Descomposicion** siguiendo `references/mantenimiento.md`: Regression Shield
   (tarea 1 = correr suite existente antes de tocar nada; luego `Blindar I.X`) →
   [Spike opcional] → Data/Backend/API/Frontend Delta → Integration (una por punto de
   coexistencia) → E2E → No-Regression Validation (verbo `Verificar regresion`, cubre
   TODAS las invariantes) → Documentation. Footer doble `_Requirements: X.Y_ |
   _Invariants: I.A_` (al menos uno con referencia). Las tareas de `Modificar`
   declaran QUE preservar.
4. **Validacion de cobertura**: criterios EARS, invariantes y filas riesgo medio/alto
   todos cubiertos; sin huerfanos.
5. **Auto-validacion + podado**: checklist de `references/mantenimiento.md` (existe
   Regression Shield al inicio con ≥1 tarea; existe No-Regression Validation al final;
   blindajes antes de sus modificaciones; integraciones aisladas).
6. **Cierre**: crea el output con `artifact: tasks`, `status: draft`,
   `delivery_strategy: risk-ordered` y campos de aprobacion nulos. Solo una
   aprobacion explicita cambia ese estado. Recuerda al humano: ejecutar una unidad por
   sesion con `stark-build`; la primera tarea (Regression Shield #1) corre la suite
   existente y NO se toca codigo hasta que pase; si rompe, detenerse y reportar.

## Anti-patrones (ambos casos)

- ❌ Arrancar sin leer design Y requirements completos.
- ❌ Tareas demasiado grandes ("implementar el modulo X completo") o verbos vagos.
- ❌ Tests como subpasos en vez de tareas independientes.
- ❌ Footer de trazabilidad ausente (o, en mantenimiento, ambos `-`).
- ❌ Dejar criterios EARS o invariantes sin cobertura (huerfanos).
- ❌ En mantenimiento: ordenar por capa, omitir Regression Shield o No-Regression
  Validation, o agrupar integraciones.
- ❌ Inflar el tasks con tareas redundantes "por completitud".

## Gate de cierre

Tras una aprobacion explicita, actualiza el frontmatter y ejecuta `sellar-doc` segun
`AGENTS.md`. Sin ambos controles validos, tasks no habilita `stark-build`.
