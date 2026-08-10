---
name: stark-audit
description: >-
  Skill transversal de stark-codex. Audita el repositorio COMPLETO (no solo el diff)
  contra los principios de stark-codex, la metodologia y el checklist de seguridad.
  Usa este skill cuando el humano pide auditar el proyecto, "revisa todo el repo",
  detectar sobre-ingenieria sistemica, specs faltantes, gates omitidos o deuda
  metodologica. NO modifica nada sin aprobacion explicita; entrega un informe
  priorizado.
---

# stark-codex · Transversal · Auditoria del repositorio

Antes de actuar:

- Lee y aplica `docs/documentacion/PRINCIPIOS.md` como restricciones duras.
- Lee `docs/documentacion/SEGURIDAD.md` y usalo como checklist transversal.

Audita todo el repositorio, no solo el diff.

Evalua:

- Sobre-ingenieria sistemica.
- Codigo muerto.
- Despliegue ritualizado.
- Documentacion con relleno.
- Specs faltantes o inconsistentes.
- Gates omitidos.
- Tareas ejecutadas sin trazabilidad.
- Riesgos de seguridad y datos.
- Violaciones de `CONSTITUTION.md`, si existe; son severidad alta por defecto.

Entrega un informe priorizado. Para cada hallazgo indica severidad, ubicacion y
recorte/correccion sugerida.

No modifiques nada sin aprobacion explicita.
