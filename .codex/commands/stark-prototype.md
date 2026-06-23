---
description: Fase 3 · Mockup interactivo para validar UI con cliente.
argument-hint: "[slug-feature en mantenimiento]"
---

Lee `docs/documentacion/PRINCIPIOS.md` y aplica sus reglas como restricciones duras.

Lee `docs/documentacion/SEGURIDAD.md` y aplica las reglas de prototipo si la maqueta muestra datos, permisos, pagos, archivos, credenciales o flujos sensibles.

El prototipo es opcional y transversal. Detecta el modo:

- **Construccion / reingenieria**: usa `docs/requirements.md` aprobado y produce `docs/prototype/`.
- **Mantenimiento**: usa `docs/features/<slug>/requirements.md` aprobado y produce `docs/features/<slug>/prototype/`.
- **Standalone**: si el prototipo es el encargo principal, pide o consolida un requirements ligero antes de generar la maqueta.

Usa el perfil `prototipador-visual`:

1. Lee `.codex/agents/prototipador-visual.md`.
2. Lee los skills declarados, especialmente `.codex/skills/sdd-prototype/SKILL.md`.
3. Genera el mockup no funcional en disco.

Reglas duras del prototipo:

- No es codigo de produccion.
- No guarda datos reales.
- Usa datos falsos o placeholders.
- No decide el stack final.
- No agrega requirements nuevos silenciosamente.
- Debe incluir una nota visible de que es maqueta no funcional cuando aplique.

Si el feedback del cliente implica nueva entidad, actor, permiso o flujo estructural, detente y vuelve a `/stark-requirements`. El prototipo refleja requirements; no inventa el modelo.

Gate humano: el prototipo debe aprobarse antes de `/stark-design`.
