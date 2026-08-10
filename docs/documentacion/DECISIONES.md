# Decisiones de stark-codex

Este registro explica elecciones del framework que no deben quedar repartidas entre
manuales. Las reglas operativas viven en `AGENTS.md` y en las references de cada
skill; aqui solo queda el porqué.

| ID | Decisión | Motivo |
|---|---|---|
| D-01 | Una fase = un skill nativo de Codex | Evita simular comandos o subagentes y mantiene una sola receta por fase. |
| D-02 | Las reglas detalladas viven en `references/`; los templates son esqueletos | Evita duplicación y deriva entre documentación y artefactos. |
| D-03 | El gate exige frontmatter aprobado y receipt sha256 válido | Conserva estado legible y añade evidencia contra cambios posteriores. |
| D-04 | Aprobar contenido no autoriza git | Commits, tags, hooks y pushes son efectos distintos y requieren permiso explícito. |
| D-05 | Build ejecuta una tarea por defecto | Mantiene la revisión granular; un lote pequeño sigue siendo una excepción humana. |
| D-06 | Mantenimiento conserva requirements, design y tasks separados | Evita que un delta mal clasificado salte decisiones o blindajes. |
| D-07 | Reglas heredadas declaran procedencia | Un posible defecto `en-duda` no puede convertirse silenciosamente en invariante. |
| D-08 | El prototipo publica solo `public/` | Impide exponer contexto, feedback, instrucciones de deploy o credenciales. |
| D-09 | El framework es herramienta local en proyectos consumidores | Specs, receipts, constitución, código y evidencia son el producto versionable. |

## Compatibilidad con stark

stark-codex porta la intención y los controles de stark usando primitivas nativas de
Codex. Una diferencia deliberada debe registrarse aquí; no se resuelve copiando
artefactos específicos de otro agente ni manteniendo dos fuentes de verdad.
