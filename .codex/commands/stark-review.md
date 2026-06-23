---
description: Transversal · Revisa el diff actual contra los principios de stark-codex.
---

Lee `docs/documentacion/PRINCIPIOS.md` y aplica sus reglas como restricciones duras.

Lee `docs/documentacion/SEGURIDAD.md` y úsalo como checklist si el diff toca superficies sensibles.

Toma el diff actual con `git diff` y, si aplica, `git diff --staged`. Revisa solo lo que cambio.

Prioriza hallazgos de:

- Sobre-ingenieria.
- Abstraccion anticipada.
- Codigo muerto.
- Dependencias evitables.
- Riesgos de seguridad.
- Manejo incorrecto de errores.
- Divergencias contra requirements/design/tasks aprobados.

Entrega hallazgos accionables ordenados por severidad, con ubicacion `archivo:linea` y correccion sugerida.

No modifiques codigo sin aprobacion explicita.
