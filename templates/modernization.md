# Modernization Decisions: [Nombre del sistema]

> Usar cuando vas a construir un sistema nuevo tomando un legacy como referencia.
> Este documento decide que se preserva, que se corrige, que se elimina y que se agrega.

## Objetivo

[Explica en 5-8 lineas que se esta modernizando y por que.]

## Fuentes Analizadas

- `docs/requirements.md` generado por el skill `stark-requirements` (caso reingenieria)
- `docs/inputs/...`
- Codigo legacy revisado

## Matriz de Decisiones

| ID | Comportamiento legacy | Decision | Razon | Impacto en requirements | Fuente |
|---|---|---|---|---|---|
| M001 | [comportamiento] | Preservar | [por que] | Req X.Y queda igual | `src/...` |
| M002 | [bug/deuda] | Corregir | [por que] | Req X.Y cambia | `src/...` |
| M003 | [funcion vieja] | Eliminar | [por que] | Out of Scope | `src/...` |
| M004 | [capacidad nueva] | Agregar | [por que] | Nuevo Requirement | `docs/inputs/...` |

## Removed Legacy Behaviors

- [Comportamiento que no se heredara]

## Corrected Legacy Behaviors

- [Comportamiento actual] -> [comportamiento final esperado]

## Open Questions

- [Pregunta pendiente, responsable, fecha objetivo]

