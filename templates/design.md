---
artifact: design
status: draft
approved_by: null
approved_at: null
---

<!--
TEMPLATE: design.md
Framework: stark-codex

Reglas absolutas:
- CERO funciones completas de código (solo pseudocódigo si es necesario)
- Cada sección debe DECIDIR, no describir
- Errores tipados como enum, nunca strings libres
- ADRs SIEMPRE con consecuencias negativas
- Tabla de Traceability es obligatoria, no opcional
- Tan corto como permita decidir sin ambiguedad; si excede 800 lineas, partir el feature

Antes de cerrar este archivo, ejecutar el checklist de auto-validación
definido en .codex/skills/stark-design/references/construccion.md
-->

# Design: [Nombre del feature o sistema]

## 1. Overview

<!--
Un párrafo (5-8 líneas). Stack concreto con versiones, paradigma arquitectónico,
naturaleza del despliegue. Da el marco mental antes de detalles.

No copies un stack de ejemplo: registra solo tecnologias justificadas por requirements,
constraints del repo o capacidades de plataforma ya elegidas.
-->

[Resumen técnico ejecutivo.]

**Delivery strategy:** `vertical`

<!--
`vertical` es el default. Usar `layered` solo con justificacion explicita y
aprobacion humana; esta decision gobierna la estructura de tasks.md.
-->

## 2. Architecture

### Diagrama de componentes

```mermaid
graph TB
    ENTRY[Entrada] --> CORE[Capacidad principal]
    CORE --> PLATFORM[Plataforma o dependencia existente]
```

### Responsabilidades

<!--
Cada componente: responsabilidad principal Y qué NO hace.
El "qué no hace" evita acoplamientos que el LLM crearía por default.
-->

- **[Componente]**: [responsabilidad necesaria]. NO [responsabilidad fuera de scope].

<!-- No agregues capas que no aparezcan justificadas en el overview o los ADRs. -->

## 3. Data Model

<!--
Entidades, relaciones, restricciones, índices con justificación, políticas de cascade.
Codificar reglas de negocio en el schema cuando sea posible (CHECK, UNIQUE partial).
-->

### Entidad: [nombre]

```
[nombre_entidad] (
  id              uuid PK,
  campo_1         tipo NOT NULL,
  campo_2         tipo,
  foreign_id      uuid FK [otra_tabla](id) ON DELETE [CASCADE|RESTRICT|SET NULL],
  created_at      timestamptz NOT NULL DEFAULT now(),

  INDEX (campo_1) WHERE [condición]    -- justificación del índice
)
```

[Repetir para cada entidad.]

### Relaciones

<!-- Si las relaciones merecen un diagrama ER, agregarlo en Mermaid. -->

## 4. Interface Contracts

<!--
APIs y funciones críticas con firma completa.
Errores tipados como enum, NUNCA strings libres.
-->

### [Nombre del endpoint o función]

```
[METHOD] [path] o [funcion(args)]

Request:
  {
    campo: tipo,
    ...
  }

Response 200:
  {
    campo: tipo,
    ...
  }

Response 400: { error: "FIELD_REQUIRED" | "FIELD_INVALID" }
Response 401: { error: "UNAUTHENTICATED" }
Response 403: { error: "FORBIDDEN_ROLE" }
Response 500: { error: "INTERNAL_ERROR" }
```

## 5. Technical Decisions (ADRs)

<!--
Architecture Decision Records ligeros.
SOLO para decisiones no obvias. Cada ADR con sus 4 campos.
Consecuencias negativas OBLIGATORIAS.
-->

### ADR-001: [Título de la decisión]

- **Decisión**: [Qué se decidió, con especificidad técnica.]
- **Contexto**: [Por qué hubo que decidir esto, qué constraints existían.]
- **Consecuencias positivas**:
  - [Lo bueno 1]
  - [Lo bueno 2]
- **Consecuencias negativas**:
  - [El trade-off 1]
  - [El trade-off 2]

### ADR-002: [siguiente decisión...]

[...]

## 6. Critical Flows

<!--
Solo los 2-3 flujos más importantes. Camino feliz + al menos un camino de error.
NO todos los flujos del sistema.
-->

### Flujo: [nombre del flujo crítico]

```mermaid
sequenceDiagram
    Actor as Usuario
    UI as UI Layer
    API as API Layer
    SVC as Service Layer
    DB as DB

    Actor->>UI: acción
    UI->>API: invocar
    API->>SVC: procesar
    SVC->>DB: query
    DB-->>SVC: resultado
    SVC-->>API: respuesta
    API-->>UI: render
    UI-->>Actor: feedback
```

## 7. Error & Edge Case Strategy

<!--
Para cada categoría de error: ¿se reintenta? ¿cuántas veces? ¿se loguea?
¿se muestra al usuario? ¿se degrada el servicio?

Validación: cliente Y servidor. El servidor es la verdad.
-->

### Política de errores

- **[Categoria de error]**: [codigo tipado, visibilidad, logging y retry si aplica].
- **[Fallo no recuperable]**: [respuesta segura y estado resultante].

### Estados de degradación

- **[Dependencia no disponible]**: [comportamiento].

### Validación

- **Entrada**: [validacion en cada limite de confianza aplicable].
- **Autoridad**: [componente que decide; el servidor es la verdad cuando existe].

### Security Scope

[Decisiones concretas sobre autenticacion, autorizacion, datos, secretos, entradas e
integraciones. Si no aplica, declarar los limites exactos. No dejar vacio.]

## 8. Testing Strategy

<!--
Niveles claros: unit / integration / E2E. Conexión criterio EARS ↔ test.
-->

### Cobertura

- **Unit tests**: [reglas puras que merecen aislamiento].
- **Integration tests**: [fronteras reales cuya integracion debe comprobarse].
- **E2E tests**: [solo flujos criticos que requieren recorrido completo].

### Property-based testing

<!-- Si aplica: qué propiedades se verifican. -->

## 9. Traceability

<!--
TABLA OBLIGATORIA. Cada criterio EARS del requirements.md debe aparecer.
-->

| Requirement | EARS Criterion | Component    | Test      |
| ----------- | -------------- | ------------ | --------- |
| Req 1       | 1.1            | [componente] | [test_id] |
| Req 1       | 1.2            | [componente] | [test_id] |
| Req 2       | 2.1            | [componente] | [test_id] |
| ...         | ...            | ...          | ...       |

<!--
Verificación pre-cierre:
- ¿Cada criterio EARS del requirements.md aparece en esta tabla?
- ¿Cada componente del design aparece justificado en esta tabla?
- ¿Hay filas vacías en columna Component? → FALTA DISEÑO
- ¿Hay diseño que no aparece en la tabla? → SOBRA o falta requirement
-->
