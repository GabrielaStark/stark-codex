---
artifact: tasks
status: draft
approved_by: null
approved_at: null
delivery_strategy: vertical
---

<!--
TEMPLATE: tasks.md
Framework: stark-codex

Reglas absolutas:
- Cada tarea: checkbox + número + verbo concreto + sub-pasos + criterio de hecho + footer
- Una tarea = una sesión de agente (1-3 archivos, 50-200 líneas)
- Rebanadas verticales verificables por defecto
- Orden por capas SOLO si design.md declara delivery_strategy: layered y esta aprobado
- Tests SIEMPRE como tareas independientes, NUNCA como sub-pasos
- Footer obligatorio: _Requirements: X.Y, ..._  (puede ser `-` para setup)
- Cada criterio EARS del requirements.md debe estar referenciado en al menos una tarea

Antes de cerrar este archivo, ejecutar el checklist de auto-validación
definido en .codex/skills/stark-tasks/references/construccion.md

Anatomía de tarea:
- [ ] N. [Verbo] [objeto concreto]
  - [Sub-paso 1: archivos a tocar / patrón a aplicar]
  - [Sub-paso 2]
  - Criterio de hecho: [cómo se sabe que terminó]
  - _Requirements: X.Y, X.Z_

Verbos permitidos: Implementar, Crear, Modificar, Agregar, Refactorizar,
                   Configurar, Validar, Documentar
-->

# Tasks: [Nombre del feature o sistema]

## Walking Skeleton

- [ ] 1. Crear el recorrido minimo ejecutable del sistema
  - Configurar solo la estructura y dependencias requeridas por el primer flujo
  - Conectar entrada, comportamiento minimo y salida observable sin datos ficticios ocultos
  - Criterio de hecho: el sistema arranca y el recorrido minimo se verifica de extremo a extremo
  - _Requirements: -_

## Slice 1: [Capacidad observable]

- [ ] 2. Implementar el recorrido minimo de [capacidad]
  - Tocar solo las piezas necesarias desde la entrada hasta la salida
  - Aplicar contratos y decisiones de design relevantes a [X.Y]
  - Incluir validacion y permisos definidos en Security Scope
  - Criterio de hecho: [actor] puede completar [resultado observable]
  - _Requirements: [X.Y]_

- [ ] 3. Probar el recorrido de [capacidad]
  - Cubrir caso feliz, error EARS y control de seguridad aplicable
  - Criterio de hecho: las pruebas enfocadas pasan y demuestran [X.Y]
  - _Requirements: [X.Y]_

## Slice 2: [Siguiente capacidad observable]

<!-- Repetir el par implementacion + tests por cada rebanada. -->

- [ ] N. Implementar [capacidad]
  - [Piezas minimas necesarias]
  - Criterio de hecho: [resultado observable]
  - _Requirements: [X.Z]_

- [ ] N+1. Probar [capacidad]
  - [Casos EARS relevantes]
  - Criterio de hecho: [comando o evidencia concreta]
  - _Requirements: [X.Z]_

## System Validation

- [ ] N. Validar los flujos completos aprobados
  - Ejecutar la suite relevante y los recorridos criticos de design §6
  - Criterio de hecho: todos los criterios EARS tienen evidencia y no hay regresiones conocidas
  - _Requirements: [X.Y, X.Z, ...]_

## Documentation

- [ ] N. Documentar uso del feature
  - Actualizar README con sección del nuevo feature
  - Documentar endpoints públicos (si aplica)
  - Agregar ejemplos de uso
  - Criterio de hecho: lector externo entiende qué hace el feature y cómo usarlo
  - _Requirements: -_

<!--
Patrones opcionales:

Spike (cuando hay incertidumbre técnica):
- [ ] N. Spike: investigar [pregunta concreta]
  - Pregunta a responder: [una línea]
  - Output esperado: mini-ADR agregado a design.md
  - Timebox: [horas máximo]
  - _Requirements: -_

Refactor preventivo:
- [ ] N. Refactor preventivo: limpiar [módulo X] antes de tarea N+M
  - Extraer [Y] a su propio módulo
  - Sin cambio de comportamiento (tests existentes siguen pasando)
  - _Requirements: -_

Validación intermedia:
- [ ] N. Validar integración tareas 1-N
  - Correr suite completa de tests hasta este punto
  - Verificar criterios EARS [X.Y, ...] manualmente con caso de uso real
  - _Requirements: [X.Y, X.Z]_

Tarea opcional (para MVP):
- [ ] N. (opcional) [Verbo] [acción]
  - ...
  - _Requirements: [no funcional]_

Tareas paralelizables (mismo número base, sufijo letra):
- [ ] 7a. Implementar [cosa A]
- [ ] 7b. Implementar [cosa B]
-->
