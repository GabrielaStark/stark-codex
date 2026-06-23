---
name: sdd-modernization
description: Use when transforming legacy archaeology into final requirements for a new modernized system. Defines docs/modernization.md and the preserve/correct/remove/add decision matrix.
metadata:
  short-description: Curar decisiones de modernizacion legacy
---

# stark-codex Modernization — Constitucion

Este skill gobierna la fase entre `arqueologo-codigo` y `disenador-arquitecto` cuando se va a construir un sistema nuevo tomando un legacy como referencia.

## Proposito

Evitar dos errores:

- Copiar bugs del legacy como si fueran reglas de negocio.
- Perder reglas reales porque estaban enterradas en codigo viejo.

## Artefacto obligatorio

`docs/modernization.md`

```markdown
# Modernization Decisions: [Sistema]

## Objetivo

[Que sistema nuevo se va a construir y por que se moderniza.]

## Fuentes Analizadas

- `docs/requirements.md` generado por arqueologo-codigo
- `docs/inputs/...` si aplica
- Codigo legacy revisado

## Matriz de Decisiones

| ID | Comportamiento legacy | Decision | Razon | Impacto en requirements | Fuente |
|---|---|---|---|---|---|
| M001 | ... | Preservar | ... | Req 1.1 queda igual | `src/...` |
| M002 | ... | Corregir | Es bug validado | Req 2.1 cambia | `src/...` |
| M003 | ... | Eliminar | Fuera de scope v1 | Out of Scope | `src/...` |
| M004 | ... | Agregar | Pedido nuevo | Nuevo Req 5 | `docs/inputs/...` |

## Removed Legacy Behaviors

[Lista de comportamientos que NO se heredaran.]

## Corrected Legacy Behaviors

[Lista de bugs/deuda que se implementaran distinto.]

## Open Questions

[Decisiones pendientes, con responsable.]
```

## Decisiones permitidas

- `Preservar`: se conserva igual.
- `Corregir`: existe en legacy, pero el sistema nuevo lo hara distinto.
- `Eliminar`: no se hereda.
- `Agregar`: comportamiento nuevo.
- `Pendiente`: necesita decision humana y no puede ocultarse.

## Checklist

- [ ] Todo comportamiento legacy relevante tiene decision.
- [ ] Toda anomalia del arqueologo fue preservada/corregida/eliminada o quedo en Open Questions.
- [ ] Todo criterio `low` o `medium` fue resuelto o quedo en Open Questions.
- [ ] `docs/requirements.md` final ya no describe bugs que se decidio corregir.
- [ ] Lo eliminado esta en `Removed Legacy Behaviors` u `Out of Scope`.
- [ ] Lo agregado tiene Requirement y Acceptance Criteria EARS.
