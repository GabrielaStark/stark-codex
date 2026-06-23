---
description: Fase 2 · Levanta requirements y enruta al perfil correcto.
argument-hint: "[slug-feature en mantenimiento]"
---

Lee `docs/documentacion/PRINCIPIOS.md` y aplica sus reglas como restricciones duras.

Lee `docs/documentacion/SEGURIDAD.md` si el sistema toca usuarios, datos, permisos, archivos, pagos, integraciones, red o entradas externas.

Determina el caso de uso a partir de los argumentos, artefactos existentes y contexto del repo:

- **NUEVO**: usa el perfil `analista-entrevistas` para producir `docs/requirements.md`.
- **REINGENIERIA**: usa el perfil `arqueologo-codigo` para producir `docs/requirements.md`.
- **MANTENIMIENTO**: usa el perfil `analista-feature-mantenimiento` para producir `docs/features/<slug>/requirements.md`.

Para usar un perfil:

1. Lee `.codex/agents/<perfil>.md` completo.
2. Parsear su frontmatter.
3. Lee todos los skills declarados desde `.codex/skills/<skill>/SKILL.md`.
4. Ejecuta el workflow del perfil.
5. Escribe el artefacto al disco.
6. Ejecuta el checklist de auto-validacion del skill.

Gate humano: al terminar, no avances a prototipo ni design sin aprobacion explicita del requirements.
