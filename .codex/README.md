# Comandos y perfiles de stark-codex

Esta carpeta contiene los comandos, perfiles y skills de stark-codex.

Los comandos `/stark-*` y los perfiles no son slash commands/subagentes nativos. Funcionan porque `AGENTS.md` en la raiz del repo le ordena a Codex leer el comando, el perfil completo y sus skills antes de actuar.

## Cómo usar un comando

```text
/stark-init nuevo
/stark-requirements
/stark-prototype
/stark-design
/stark-tasks
/stark-build
```

Codex debe:

1. Resolver `.codex/commands/stark-*.md`.
2. Leer el comando completo.
3. Usar los argumentos escritos despues del comando.
4. Enrutar al perfil o skill correspondiente.

## Comandos

- `/stark-init`
- `/stark-requirements`
- `/stark-prototype`
- `/stark-design`
- `/stark-tasks`
- `/stark-build`
- `/stark-review`
- `/stark-audit`

## Cómo usar un perfil manualmente

La ruta normal es usar `/stark-*`. Invoca perfiles directamente solo si quieres saltarte el enrutamiento del comando:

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
