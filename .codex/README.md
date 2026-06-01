# Perfiles SDD para Codex

Esta carpeta contiene la adaptación del framework SDD a Codex.

Los perfiles no son subagentes nativos. Funcionan porque `AGENTS.md` en la raiz del repo le ordena a Codex leer el perfil completo y sus skills antes de actuar.

## Cómo usar un perfil

Pídele a Codex que lea el perfil y su skill:

```text
Usa el perfil analista-entrevistas para producir docs/requirements.md.
Lee .codex/agents/analista-entrevistas.md completo y aplica los skills declarados en su frontmatter.
```

Codex debe:

1. Leer `.codex/agents/<perfil>.md`.
2. Leer cada skill listado en el frontmatter desde `.codex/skills/<skill>/SKILL.md`.
3. Seguir el workflow del perfil.
4. Escribir el artefacto al disco.
5. Ejecutar el checklist del skill antes de cerrar.

## Perfiles

- `analista-entrevistas`
- `arqueologo-codigo`
- `curador-modernizacion-legacy`
- `prototipador-visual`
- `disenador-arquitecto`
- `descompositor-tareas`
- `analista-feature-mantenimiento`
- `disenador-delta-mantenimiento`
- `descompositor-riesgo-mantenimiento`
- `ejecutor-tarea-sdd`

## Nota

Estos perfiles son instrucciones versionadas. El archivo `AGENTS.md` en la raíz explica cómo debe interpretarlos Codex.
