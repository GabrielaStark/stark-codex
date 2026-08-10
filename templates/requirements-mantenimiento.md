---
artifact: requirements
status: draft
approved_by: null
approved_at: null
---

<!--
TEMPLATE: requirements.md de mantenimiento — esqueleto de referencia.
FUENTE ÚNICA de estructura, reglas y checklist: .codex/skills/stark-requirements/references/mantenimiento.md
Este artefacto lo genera el skill `stark-requirements`.
-->

# Requirements: [Nombre del feature]

> Feature de mantenimiento sobre `<nombre-sistema>`. Describe **el delta**, no el sistema completo.
> Estado: PENDIENTE  <!-- al aprobar, el gate corre sello.py: estampa "Aprobado por..." aquí y genera el receipt (sha256) en docs/.stark/receipts/ -->

## Contexto

## Surface of Contact

| Elemento del sistema | Tipo | Qué se hace | Riesgo |
|---|---|---|---|

## Invariantes Preservadas

1. **I.1** (`estado`) — [comportamiento en lenguaje testeable]. <!-- source: archivo:líneas -->

## Decisiones sobre hallazgos en-duda

| Hallazgo | Decisión | Quién decidió | Fecha |
|---|---|---|---|
<!-- Decisión ∈ {preservar por alcance, corregir dentro del cambio, diferir} -->

## Requirements (del delta)

## Non-Functional Requirements (del delta)

## Security Scope

<!-- Auth, permisos, datos sensibles, entradas externas e integraciones tocadas
por el delta. Si no aplica, declarar explícitamente por qué. -->

## Behavior Replaced

## Tests Existentes a Preservar

## Out of Scope (del feature)

## Open Questions

## Glossary
