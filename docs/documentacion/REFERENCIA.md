# Referencia de stark-codex

## Conceptos

**Skill**: directorio en `.codex/skills/<nombre>/` con un `SKILL.md` (workflow +
enrutamiento) y, opcionalmente, `references/`. Es la unidad nativa de Codex. Una por
fase del pipeline.

**Reference**: archivo en `.codex/skills/<skill>/references/` con las reglas
canónicas, el formato y el checklist de una fase. El skill lo carga según el caso.

**Template**: punto de partida en `templates/`.

**Gate**: aprobación humana obligatoria entre fases.

**Checklist de seguridad**: reglas transversales en `docs/documentacion/SEGURIDAD.md`.

> Cómo se conectan estas piezas con el motor de Codex: ver
> [ARQUITECTURA_CODEX.md](ARQUITECTURA_CODEX.md).

## Skills

| Skill | Fase | Invocación |
|---|---|---|
| `stark-init` | 1 · setup | `$stark-init [caso] [feature]` |
| `stark-requirements` | 2 · requirements | `$stark-requirements [feature]` |
| `stark-prototype` | 3 · prototipo (opc.) | `$stark-prototype [feature]` |
| `stark-design` | 4 · design | `$stark-design [feature]` |
| `stark-tasks` | 5 · tasks | `$stark-tasks [feature]` |
| `stark-build` | 6 · build | `$stark-build [tarea]` |
| `stark-review` | transversal | `$stark-review` |
| `stark-audit` | transversal | `$stark-audit` |
| `onboarding` | sustrato | `$onboarding` |
| `reglas-negocio` | sustrato | `$reglas-negocio` |

También puedes invocarlos de forma implícita: describe la tarea y Codex elige el
skill por su `description`. Cada skill de fase detecta internamente el caso de uso
(nuevo / reingeniería / mantenimiento) y carga su reference correspondiente.

## Casos de uso y enrutamiento interno

### Construcción (nuevo)

- `stark-requirements` (caso NUEVO): `docs/inputs/` → `docs/requirements.md`
- `stark-prototype`: requirements aprobado → `docs/prototype/`
- `stark-design` (caso CONSTRUCCION): requirements aprobado → `docs/design.md`
- `stark-tasks` (caso CONSTRUCCION): design aprobado → `docs/tasks.md`

### Reingeniería (sistema nuevo basado en legacy)

- `stark-requirements` (caso REINGENIERIA): legacy + `docs/analysis/` →
  `docs/requirements.md`; opcionalmente produce `docs/modernization.md` y actualiza
  los requirements finales.
- luego prototipo / design / tasks de construcción.

### Mantenimiento

- `stark-requirements` (caso MANTENIMIENTO): `intent.md` + código → requirements delta
- `stark-design` (caso MANTENIMIENTO): requirements delta → design delta
- `stark-tasks` (caso MANTENIMIENTO): design delta → tasks ordenadas por riesgo

### Ejecución

- `stark-build`: ejecuta una unidad de trabajo aprobada y verifica el resultado.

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
- Codex debe detenerse si falta un skill o reference requerido.
- Codex debe pedir confirmación cuando una fase exige gate.
- Codex no debe tocar git salvo orden explícita.
- En mantenimiento, ninguna modificación de código existente ocurre antes del
  Regression Shield.

## Unidad de trabajo

La unidad normal de build es una tarea de `tasks.md`.

Puede usarse un lote pequeño solo si:

- el humano lo aprueba explícitamente;
- las tareas son contiguas;
- son simples, repetitivas o documentales;
- tienen bajo riesgo;
- comparten la misma verificación;
- no tocan comportamiento crítico.

Siempre van solas: Regression Shield, No-Regression Validation, auth, permisos,
migraciones destructivas, pagos, integraciones riesgosas y lógica de negocio crítica.

## Gates y aprobaciones

Un gate está aprobado solo cuando el humano lo dice explícitamente. Que un archivo
exista no significa que esté aprobado.

Frases válidas:

- `Apruebo requirements.`
- `Apruebo el prototipo.`
- `Apruebo design.`
- `Apruebo tasks.`

Frases no válidas:

- `se ve bien por ahora`
- `continua a ver que sale`
- `haz lo que falte`

Si la aprobación es ambigua, Codex debe pedir confirmación.

## Prototipos

El prototipo es una fase opcional entre requirements y design cuando hay UI relevante.

- Valida flujo visual, pantallas y copy operativo.
- No es código de producción.
- No guarda datos reales.
- No decide el stack final.
- Si descubre una entidad, actor, permiso o flujo nuevo, vuelve a requirements.
- Si se usa, requiere aprobación humana antes de design.

## Mantenimiento

Mantenimiento se usa cuando existe un sistema funcionando y se agrega una feature sin
romper comportamiento actual.

- El scope vive en `docs/features/<feature>/intent.md`.
- Requirements documenta solo el delta, no todo el sistema.
- Surface of Contact lista módulos/endpoints/archivos tocados.
- Invariantes Preservadas declaran lo que no se debe romper.
- Tasks se ordena por riesgo: Regression Shield primero, No-Regression Validation al
  final.
- El sustrato `docs/CODEX.md`, `docs/BIG_PICTURE.md` y `docs/REGLAS_DE_NEGOCIO.md` es
  recomendado antes del primer feature.

## Troubleshooting rápido

- Si Codex no toma un skill por su nombre, invócalo explícito con `$stark-<fase>` o
  describe la tarea para disparar la invocación implícita.
- Si Codex no aplica las reglas de formato, pídele: `Lee completa la reference del
  caso en .codex/skills/stark-<fase>/references/ antes de actuar`.
- Si Codex salta a código, vuelve al gate actual y exige el artefacto de la fase.
- Si requirements crece demasiado, divide el feature.
- Si design contradice requirements, vuelve a requirements y revalida.
- Si tasks no tienen criterios de hecho, no están listas.
- Si mantenimiento documenta todo el sistema, reduce el intent al delta y genera
  sustrato.
