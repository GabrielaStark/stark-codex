---
artifact: design
status: draft
approved_by: null
approved_at: null
---

<!--
TEMPLATE: design.md delta — esqueleto de referencia.
FUENTE ÚNICA de estructura, reglas y checklist: .codex/skills/stark-design/references/mantenimiento.md
Este artefacto lo genera el skill `stark-design`.
-->

# Design Delta: [Nombre del feature]

> La arquitectura existente es inmutable: se referencia, no se rediseña.

> Estado: PENDIENTE  <!-- al aprobar, el gate corre sello.py: estampa "Aprobado por..." aquí y genera el receipt (sha256) en docs/.stark/receipts/ -->

## 1. Overview del Delta

## 2. Architecture

### 2.1 Arquitectura Heredada (inmutable)

### 2.2 Delta Architecture

<!-- Mermaid con clases new / modified / existing -->

## 3. Data Model Delta

## 4. Interface Contracts Delta

## 5. Technical Decisions (ADRs del delta)

### ADR-D001: [Título]

### Decisiones heredadas que se mantienen

## 6. Critical Flows Afectados

### Coexistencia con flujos existentes

## 7. Error & Edge Case Strategy del Delta

### Security Scope

<!-- Controles del delta sin rediseñar la seguridad heredada. -->

## 8. Testing Strategy (delta + regresión)

## 9. Traceability

<!-- Tabla doble: criterios EARS del delta + invariantes preservadas -->
