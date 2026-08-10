---
name: stark-review
description: >-
  Skill transversal de stark-codex. Revisa el diff actual (git diff y, si aplica,
  git diff --staged) contra los principios de stark-codex y el checklist de
  seguridad. Usa este skill cuando el humano pide revisar cambios pendientes,
  "revisa mi diff", "code review" o validacion antes de hacer commit. Revisa solo lo
  que cambio. NO modifica codigo sin aprobacion explicita; entrega hallazgos
  accionables.
---

# stark-codex · Transversal · Revision del diff

Antes de actuar:

- Lee y aplica `docs/documentacion/PRINCIPIOS.md` como restricciones duras.
- Lee `docs/documentacion/SEGURIDAD.md` y usalo como checklist si el diff toca
  superficies sensibles.

Toma el diff actual con `git diff` y, si aplica, `git diff --staged`. Revisa solo lo
que cambio.

Prioriza hallazgos de:

- Sobre-ingenieria y abstraccion anticipada.
- Codigo muerto.
- Dependencias evitables.
- Riesgos de seguridad.
- Manejo incorrecto de errores.
- Divergencias contra requirements/design/tasks aprobados.
- Violaciones de `CONSTITUTION.md`, si existe: patrones, vetos, seguridad y
  umbrales; son severidad alta.

En seguridad busca concretamente entradas sin validacion en servidor,
queries/comandos concatenados, autorizacion solo en UI, secretos versionados, datos
sensibles en logs/errores y `catch` vacios.

Entrega hallazgos accionables ordenados por severidad, con ubicacion `archivo:linea`
y correccion sugerida.

No modifiques codigo sin aprobacion explicita.
