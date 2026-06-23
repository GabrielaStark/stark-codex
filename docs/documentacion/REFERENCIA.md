# Referencia de stark-codex

## Conceptos

**Perfil**: archivo en `.codex/agents/` con rol, precondiciones, workflow y salidas.

**Comando**: archivo en `.codex/commands/` que implementa un `/stark-*` y enruta a perfiles/skills.

**Skill**: archivo en `.codex/skills/<skill>/SKILL.md` con reglas, formato y checklist.

**Template**: punto de partida en `templates/`.

**Gate**: aprobacion humana obligatoria entre fases.

**Checklist de seguridad**: reglas transversales en `docs/documentacion/SEGURIDAD.md`.

## Comandos

- `/stark-init`
- `/stark-requirements`
- `/stark-prototype`
- `/stark-design`
- `/stark-tasks`
- `/stark-build`
- `/stark-review`
- `/stark-audit`

Cuando el usuario escribe un comando, Codex debe leer `.codex/commands/<comando-sin-slash>.md` completo antes de actuar.

## Perfiles

### Construccion

- `analista-entrevistas`: `docs/inputs/` -> `docs/requirements.md`
- `arqueologo-codigo`: legacy + `docs/analysis/` -> `docs/requirements.md`
- `curador-modernizacion-legacy`: `docs/requirements.md` -> `docs/modernization.md` + requirements finales
- `prototipador-visual`: requirements aprobados -> `docs/prototype/`
- `disenador-arquitecto`: requirements aprobados -> `docs/design.md`
- `descompositor-tareas`: design aprobado -> `docs/tasks.md`

### Mantenimiento

- `analista-feature-mantenimiento`: intent + codigo -> requirements delta
- `disenador-delta-mantenimiento`: requirements delta -> design delta
- `descompositor-riesgo-mantenimiento`: design delta -> tasks ordenadas por riesgo

### Ejecucion

- `ejecutor-tarea-sdd`: ejecuta una unidad de trabajo aprobada y verifica resultado.

## Skills

- `sdd-requirements`
- `sdd-prototype`
- `sdd-design`
- `sdd-tasks`
- `sdd-requirements-mantenimiento`
- `sdd-design-delta`
- `sdd-tasks-risk`
- `sdd-modernization`
- `sdd-task-execution`
- `onboarding`
- `reglas-negocio`

## Invocacion recomendada

```text
Usa el perfil <perfil> para producir <artefacto>.
Lee .codex/agents/<perfil>.md completo y lee todos los skills declarados en su frontmatter antes de actuar.
```

## Artefactos por pipeline

### Greenfield

```text
docs/inputs/
docs/requirements.md
docs/prototype/       opcional
docs/design.md
docs/tasks.md
```

### Brownfield-rewrite

```text
docs/analysis/
docs/requirements.md
docs/modernization.md opcional
docs/prototype/       opcional
docs/design.md
docs/tasks.md
```

### Mantenimiento

```text
docs/CODEX.md
docs/BIG_PICTURE.md
docs/REGLAS_DE_NEGOCIO.md
docs/features/<feature>/intent.md
docs/features/<feature>/requirements.md
docs/features/<feature>/prototype/ opcional
docs/features/<feature>/design.md
docs/features/<feature>/tasks.md
```

## Reglas operativas

- Codex debe escribir artefactos al disco.
- Codex debe detenerse si falta un perfil o skill requerido.
- Codex debe pedir confirmacion cuando una fase exige gate.
- Codex no debe tocar git salvo orden explicita.
- En mantenimiento, ninguna modificacion de codigo existente ocurre antes del Regression Shield.

## Unidad de trabajo

La unidad normal de build es una tarea de `tasks.md`.

Puede usarse un lote pequeno solo si:

- el humano lo aprueba explicitamente;
- las tareas son contiguas;
- son simples, repetitivas o documentales;
- tienen bajo riesgo;
- comparten la misma verificacion;
- no tocan comportamiento critico.

Siempre van solas: Regression Shield, No-Regression Validation, auth, permisos, migraciones destructivas, pagos, integraciones riesgosas y logica de negocio critica.

## Gates y aprobaciones

Un gate esta aprobado solo cuando el humano lo dice explicitamente. Que un archivo exista no significa que este aprobado.

Frases validas:

- `Apruebo requirements.`
- `Apruebo el prototipo.`
- `Apruebo design.`
- `Apruebo tasks.`

Frases no validas:

- `se ve bien por ahora`
- `continua a ver que sale`
- `haz lo que falte`

Si la aprobacion es ambigua, Codex debe pedir confirmacion.

## Prototipos

El prototipo es una fase opcional entre requirements y design cuando hay UI relevante.

- Valida flujo visual, pantallas y copy operativo.
- No es codigo de produccion.
- No guarda datos reales.
- No decide el stack final.
- Si descubre una entidad, actor, permiso o flujo nuevo, vuelve a requirements.
- Si se usa, requiere aprobacion humana antes de design.

## Mantenimiento

Mantenimiento se usa cuando existe un sistema funcionando y se agrega una feature sin romper comportamiento actual.

- El scope vive en `docs/features/<feature>/intent.md`.
- Requirements documenta solo el delta, no todo el sistema.
- Surface of Contact lista modulos/endpoints/archivos tocados.
- Invariantes Preservadas declaran lo que no se debe romper.
- Tasks se ordena por riesgo: Regression Shield primero, No-Regression Validation al final.
- El sustrato `docs/CODEX.md`, `docs/BIG_PICTURE.md` y `docs/REGLAS_DE_NEGOCIO.md` es recomendado antes del primer feature.

## Troubleshooting rapido

- Si Codex no sigue un comando, pide: `Lee .codex/commands/stark-<fase>.md completo antes de actuar`.
- Si Codex salta a codigo, vuelve al gate actual y exige el artefacto de la fase.
- Si requirements crece demasiado, divide el feature.
- Si design contradice requirements, vuelve a requirements y revalida.
- Si tasks no tienen criterios de hecho, no estan listas.
- Si mantenimiento documenta todo el sistema, reduce el intent al delta y genera sustrato.
