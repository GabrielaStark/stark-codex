# AGENTS.md — Framework SDD para Codex

Este repo es un template para trabajar con Codex usando SDD.

## Regla central

Codex no debe saltar directo a codigo cuando el usuario esta usando este framework.

Orden normal:

1. `requirements.md`
2. prototipo visual opcional si hay UI
3. `design.md`
4. `tasks.md`
5. una tarea por sesion

## Perfiles

Los perfiles viven en `.codex/agents/`. En Codex NO son subagentes nativos: son instrucciones versionadas que este `AGENTS.md` convierte en protocolo operativo.

Cuando el usuario pida un perfil por nombre, Codex debe:

1. Resolver el archivo `.codex/agents/<perfil>.md`.
2. Leer el archivo completo antes de actuar.
3. Parsear el frontmatter YAML del perfil.
4. Leer completo cada skill listado en `skills:` desde `.codex/skills/<skill>/SKILL.md`.
5. Ejecutar el workflow del perfil como rol activo de esta conversacion.
6. Escribir los artefactos al disco. No basta con responder en chat.
7. Ejecutar el checklist de auto-validacion del skill antes de cerrar.

Si el perfil o algun skill declarado no existe, detenerse y reportar el path faltante.

Frase de invocacion recomendada:

```text
Usa el perfil <perfil> para producir <artefacto>. Lee el perfil completo y sus skills antes de actuar.
```

Codex no debe tratar `description:` como instrucciones suficientes. El `description:` solo ayuda a descubrir el perfil; la fuente de verdad es el cuerpo completo del perfil mas sus skills.

## Skills

Los skills viven en `.codex/skills/<skill>/SKILL.md`.

Cuando el usuario pida una skill por nombre, Codex debe leer ese `SKILL.md` completo y ejecutar sus instrucciones. Si una skill genera artefactos (`docs/CODEX.md`, `docs/BIG_PICTURE.md`, `docs/REGLAS_DE_NEGOCIO.md`, etc.), debe escribirlos al disco.

Los skills declarados en el frontmatter de un perfil son obligatorios. No son opcionales ni decorativos.

### Sistema nuevo

- `analista-entrevistas`: `docs/inputs/` -> `docs/requirements.md`
- `prototipador-visual`: `docs/requirements.md` -> `docs/prototype/`
- `disenador-arquitecto`: `docs/requirements.md` -> `docs/design.md`
- `descompositor-tareas`: `docs/design.md` -> `docs/tasks.md`

### Sistema nuevo basado en legacy

- `arqueologo-codigo`: legacy + `docs/analysis/` -> `docs/requirements.md` del sistema actual
- `curador-modernizacion-legacy`: decide preservar/corregir/eliminar/agregar -> `docs/modernization.md` + requirements finales
- luego usa prototipo/design/tasks de construccion

### Mantenimiento legacy

- `analista-feature-mantenimiento`: `docs/features/<feature>/intent.md` + codigo -> requirements delta
- `prototipador-visual`: requirements delta -> `docs/features/<feature>/prototype/` si hay UI
- `disenador-delta-mantenimiento`: requirements delta -> design delta
- `descompositor-riesgo-mantenimiento`: design delta -> tasks por riesgo

### Ejecucion

- `ejecutor-tarea-sdd`: ejecuta una tarea de `tasks.md` o `docs/features/<feature>/tasks.md`

## Skills auxiliares

- `onboarding`: genera `docs/CODEX.md` y `docs/BIG_PICTURE.md`.
- `reglas-negocio`: genera `docs/REGLAS_DE_NEGOCIO.md`.

## Reglas para Codex

- Usar `rg` y `rg --files` para explorar.
- Usar `apply_patch` para editar archivos manualmente.
- No tocar git salvo orden explicita.
- No inventar aprobaciones humanas.
- Escribir artefactos al disco, no solo en chat.
- Si una fase exige confirmacion, pedirla antes de continuar.
- Si una tarea falla por falta de informacion, detenerse y preguntar.
- Si el perfil exige revisar por secciones, no entregar todo el artefacto de golpe salvo que el usuario lo pida explicitamente.
- Si el usuario pide "continua" despues de una pausa, releer el artefacto parcial en disco y continuar desde ahi.
- Para imagenes locales, usar la capacidad de vision disponible (`view_image` si existe) con el path completo.

## Gates obligatorios

- Requirements aprobado antes de prototipo/design.
- Prototipo aprobado antes de design si se uso.
- Design aprobado antes de tasks.
- Tasks aprobado antes de ejecutar codigo.
- En mantenimiento, Regression Shield antes de modificar codigo existente.
