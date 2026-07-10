# stark-codex Tasks — Constitución

Este skill es la fuente de verdad para producir `docs/tasks.md` en cualquier proyecto que use este framework. El skill `stark-tasks` carga esta reference en el caso CONSTRUCCION (nuevo/reingenieria). Cualquier `tasks.md` producido debe cumplir TODAS las reglas de aquí.

## 1. Propósito del tasks.md

Es la **descomposición ejecutable** del `design.md` en unidades atómicas que el `stark-build` procesa una por una.

- **NO** es un Gantt.
- **NO** es un plan de proyecto con fechas.
- **NO** es una lista de épicas.
- **NO** es una bitácora de avance.

**SÍ** es una secuencia ordenada de tareas pequeñas, autocontenidas, verificables, atadas a criterios EARS del requirements.md.

**Diferencia con backlog agil**: `tasks.md` no administra fechas ni prioridad
comercial. Ordena una secuencia ejecutable por dependencias, pero agrupa el trabajo
en **rebanadas verticales verificables** para entregar comportamiento observable.

## 2. Anatomía obligatoria de una tarea

Cada tarea en `tasks.md` SIEMPRE tiene esta estructura:

```markdown
- [ ] N. [Verbo acción] [objeto concreto]
  - [Sub-paso 1: archivos a tocar / patrón a aplicar]
  - [Sub-paso 2]
  - [Sub-paso 3]
  - Criterio de hecho: [cómo se sabe que terminó]
  - _Requirements: X.Y, X.Z_
```

### Elementos por elemento

#### Checkbox `- [ ]`

- Obligatorio al inicio.
- Estado legible por Codex entre sesiones.
- `[ ]` pendiente, `[x]` completado.

#### Número secuencial `N.`

- Las tareas se ejecutan en orden.
- El número marca secuencia obligatoria.
- Paralelizables se marcan `3a`, `3b` (mismo número base, sufijo letra).

#### Verbo de acción

- Concreto y acotado. Lista permitida:
  - `Implementar` — código nuevo
  - `Crear` — archivo/recurso nuevo
  - `Modificar` — código existente
  - `Agregar` — extensión a algo existente
  - `Refactorizar` — reorganizar sin cambiar comportamiento
  - `Configurar` — setup de herramienta/dependencia
  - `Validar` — verificación cruzada
  - `Documentar` — escritura de docs
- ❌ Prohibidos: "Trabajar en", "Hacer", "Investigar" (excepto en spikes formales)

#### Sub-pasos

- El "cómo" mínimo.
- Bullets concretos: qué archivos tocar, qué patrón aplicar, qué referencias usar.
- NO es pseudocódigo. NO es implementación.
- Referencia explícitamente lo que ya existe (ej. "usar middleware existente `auth.ts`") para evitar reinvención.

#### Criterio de hecho

- Línea explícita que dice cómo se verifica completitud.
- Ejemplos: "el endpoint retorna 201 en caso éxito y 400 en caso inválido", "los tests `test_create_*` pasan", "lint clean".
- Sin esto, Codex marca `[x]` con código que no funciona.

#### Footer de trazabilidad

- Formato exacto: `_Requirements: X.Y, X.Z_`
- Lista los criterios EARS del `requirements.md` que esta tarea cumple.
- Tareas de setup pueden tener `_Requirements: -_` (no atan a EARS específico).
- Sin trazabilidad, no hay manera de saber si terminaste el feature o solo parte.

## 3. Las 4 reglas operacionales

### Regla 1: Una unidad de trabajo = una sesión de Codex

- Heurística: 1-3 archivos tocados, 50-200 líneas de código.
- Si una tarea no se termina en una conversación con el `stark-build`, está demasiado grande. Partirla.
- Tareas gigantes ("implementar el módulo completo") garantizan pérdida de contexto e inconsistencia.
- Por defecto, una unidad de trabajo es una tarea.
- Un lote pequeno solo se permite si el humano lo aprueba y las tareas son contiguas, simples, de bajo riesgo y verificables juntas.

### Regla 2: Rebanadas verticales por defecto

- Empieza con un walking skeleton: el recorrido ejecutable mas pequeno que cruza
  las piezas necesarias y produce una salida observable.
- Despues ordena capacidades por sus dependencias reales. Cada rebanada puede tocar
  datos, logica, interfaz y UI si eso es lo minimo para demostrar el criterio EARS.
- No crees infraestructura anticipada para rebanadas futuras.
- El orden por capas solo es valido si `design.md` declara
  `delivery_strategy: layered`, explica por que una rebanada vertical no es viable y
  esa decision fue aprobada por el humano.

### Regla 3: Criterio explícito de "hecho" en cada tarea

- Compila + lint clean + tests específicos pasan + criterio EARS verificable.
- Sin esto, completitud es subjetiva y Codex marca `[x]` prematuramente.

### Regla 4: Tests como tareas independientes, NO como sub-pasos

**MAL**:

```markdown
- [ ] 3. Implementar endpoint POST /api/expedientes
  - ...
  - Escribir tests
```

**BIEN**:

```markdown
- [ ] 3. Implementar endpoint POST /api/expedientes
  - ...
  - _Requirements: 1.1, 1.2_

- [ ] 4. Tests de integración para POST /api/expedientes
  - Caso éxito: payload válido + autenticado → 201
  - Caso error: campo faltante → 400 con error tipado
  - Caso error: sin sesión → 403
  - _Requirements: 1.1, 1.2_
```

Tests como sub-paso son lo primero que Codex recorta cuando va apurado. Como tarea independiente, son no negociables.

## 4. Estructura del archivo

```markdown
---
artifact: tasks
status: draft
approved_by: null
approved_at: null
delivery_strategy: vertical
---

# Tasks: [Nombre del feature o sistema]

## Walking Skeleton

- [ ] 1. [Configuración inicial del proyecto]
  - ...
  - _Requirements: -_

## Slice 1: [capacidad observable]

- [ ] 2. Implementar [recorrido minimo de la capacidad]
  - ...
  - Criterio de hecho: [resultado observable]
  - _Requirements: X.Y_

- [ ] 3. Probar [recorrido de la capacidad]
  - ...
  - Criterio de hecho: [pruebas enfocadas pasan]
  - _Requirements: X.Y_

## Slice N: [siguiente capacidad observable]

- [ ] N. ...

## System Validation

- [ ] N. Validar los flujos completos aprobados
  - ...
  - _Requirements: X.Y, X.Z, ..._

## Documentation

- [ ] N. ...
```

Los headers son por capacidad observable. Dentro de cada rebanada, las tareas
respetan dependencias tecnicas y mantienen tests como unidades independientes.

Si el design aprobado exige `delivery_strategy: layered`, se permite la estructura
Setup → Data Model → Data Access → Business Logic → API → UI → E2E → Docs. No uses
esta variante por costumbre.

## 5. Patrones útiles

### Tareas spike (investigación)

Cuando hay incertidumbre técnica genuina. Formato:

```markdown
- [ ] N. Spike: investigar [pregunta concreta]
  - Pregunta a responder: [una línea, sin ambigüedad]
  - Output esperado: mini-ADR agregado a design.md
  - Timebox: [horas máximo]
  - _Requirements: -_
```

Las spikes NO entregan código de producción. Solo investigación + decisión.

### Tareas de refactor preventivo

Cuando una tarea futura va a tocar código existente que está sucio:

```markdown
- [ ] N. Refactor preventivo: limpiar [módulo X] antes de tarea N+M
  - Extraer [Y] a su propio módulo
  - Renombrar [Z] a [nombre claro]
  - Sin cambio de comportamiento (tests existentes siguen pasando)
  - _Requirements: -_
```

### Tareas de validación intermedia

Al cerrar una rebanada de varias tareas o antes de una integracion riesgosa:

```markdown
- [ ] N. Validar integración tareas 1-5
  - Correr suite completa de tests hasta este punto
  - Verificar criterios EARS [X.Y, X.Z, ...] manualmente con caso de uso real
  - _Requirements: X.Y, X.Z_
```

Atrapa drift temprano.

### Tareas opcionales

Marcadas explícitamente para versión MVP:

```markdown
- [ ] N. (opcional) Agregar caching de [recurso]
  - ...
  - _Requirements: X.W_ (criterio de performance, no funcional)
```

Permite arrancar con MVP rápido y endurecer después.

## 6. Cómo se EJECUTA tasks.md

### Patrón correcto

1. Leer la siguiente tarea pendiente.
2. **Conversación nueva** con el `stark-build`, contexto mínimo enfocado (la unidad + design relevante + requirements relevantes).
3. El skill `stark-build` ejecuta SOLO esa unidad aprobada.
4. **El humano revisa el resultado** (no Codex).
5. Iterar dentro de esa conversación hasta que esté bien.
6. Marcar `[x]` solo si la unidad esta verificada; cerrar conversación.
7. Conversación nueva para la siguiente unidad.

### Anti-patrón fatal

Meter todo `tasks.md` al agente con "ejecuta todo". Rompe por:

- Pérdida de contexto a la mitad
- Decisiones inconsistentes entre tareas
- Propagación de errores sin revisión
- Imposibilidad de rollback granular

Una unidad de trabajo = una sesión = una revisión humana. Sin atajos. La unidad normal es una tarea; los lotes pequenos son excepciones aprobadas.

## 7. Anti-patrones que matan tasks.md

- ❌ **Tareas demasiado grandes**: Codex "completa" pero pierde contexto a la mitad.
- ❌ **Tests como sub-pasos**: se recortan bajo presión.
- ❌ **Capas por costumbre**: construir toda la persistencia antes de demostrar una
  capacidad produce inventario y decisiones especulativas.
- ❌ **Dependencias ignoradas**: una rebanada no autoriza ordenar tareas de forma que
  una consuma piezas que todavia no existen.
- ❌ **Tareas sin footer de trazabilidad**: no se puede auditar el cierre del feature.
- ❌ **Verbos vagos**: "Trabajar en X", "Hacer Y" → alcance abierto, completitud subjetiva.
- ❌ **Tareas redundantes "por completitud"**: Codex las mete y el humano no las poda. Resultado: pierdes horas en lo que no aporta.
- ❌ **Sin criterio de hecho**: Codex marca `[x]` con código que no funciona.

## 8. Checklist de auto-validación (OBLIGATORIO antes de cerrar)

### Estructura

- [ ] El frontmatter declara `artifact: tasks`, `status: draft` y la estrategia.
- [ ] Con estrategia `vertical`, el archivo esta organizado por walking skeleton y
  rebanadas observables.
- [ ] Con estrategia `layered`, el design aprobado contiene la justificacion.
- [ ] Numeración secuencial sin huecos.

### Por cada tarea

- [ ] Tiene checkbox `- [ ]` al inicio.
- [ ] Tiene verbo de acción concreto (Implementar/Crear/Modificar/etc.), NO vago.
- [ ] Tiene al menos un sub-paso concreto.
- [ ] Tiene línea explícita de "Criterio de hecho".
- [ ] Tiene footer `_Requirements: X.Y, ...` (puede ser `-` para setup).
- [ ] Es completable en una sesión (estimado: 1-3 archivos, 50-200 líneas).

### Orden y cobertura

- [ ] El orden respeta dependencias tecnicas dentro y entre rebanadas.
- [ ] Cada criterio EARS del requirements.md aparece referenciado en al menos una tarea.
- [ ] No hay criterios EARS huérfanos (sin tarea que los implemente).
- [ ] No hay tareas sin justificación en design.md o requirements.md.

### Tests

- [ ] Hay tareas de tests INDEPENDIENTES, no como sub-pasos.
- [ ] Cada rebanada tiene una tarea de pruebas independiente.
- [ ] Hay validacion de sistema para los flujos que realmente cruzan componentes.

### Disciplina

- [ ] Ninguna tarea menciona implementación detallada (eso queda para el `stark-build` en su sesión).
- [ ] Tareas paralelizables están marcadas explícitamente (`3a`, `3b`).
- [ ] Tareas opcionales están marcadas `(opcional)`.

## 9. Cuando el output NO está listo

Si después de la auto-validación queda CUALQUIER ítem sin marcar:

1. **NO entregues el tasks.md**.
2. Reporta al humano qué ítems fallaron.
3. Itera hasta que el checklist esté satisfecho.

Tasks.md mal hecho es la causa #1 de fallas en ejecución SDD. Una hora afinándolo ahorra cinco horas de errores durante el desarrollo.
