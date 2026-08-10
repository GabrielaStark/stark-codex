# Referencia de stark-codex

Este archivo es una consulta operativa. Para aprender el flujo desde cero, usa
[QUICKSTART.md](QUICKSTART.md). Para instrucciones globales, config, skills, MCP,
plugins y subagentes, usa [HERRAMIENTAS_CODEX.md](HERRAMIENTAS_CODEX.md).

## Conceptos

**Skill**: directorio con un `SKILL.md` (workflow + enrutamiento) y, opcionalmente,
`references/`, scripts y assets. Es la unidad de workflow de Codex. Este template
los conserva en `.codex/skills/`; consulta la nota de compatibilidad de rutas en
[ARQUITECTURA_CODEX.md](ARQUITECTURA_CODEX.md#rutas-y-compatibilidad).

**Reference**: archivo en `.codex/skills/<skill>/references/` con las reglas
canónicas, el formato y el checklist de una fase. El skill lo carga según el caso.

**Template**: punto de partida en `templates/`.

**Gate**: aprobación humana obligatoria entre fases, persistida en frontmatter y un
receipt sha256 del artefacto aprobado.

**Constitution**: decisiones inmutables del proyecto en `CONSTITUTION.md`; se crea
opcionalmente desde `templates/CONSTITUTION.md` y solo el humano la edita.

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

## STARK frente a permisos de Codex

| Decisión | La controla | Ejemplo |
|---|---|---|
| aprobar contenido de una spec | gate de STARK | `Apruebo design` |
| permitir una acción técnica | sandbox/aprobaciones de Codex | permitir red o escritura externa |
| elegir el workflow | skill | `$stark-tasks` |
| conectar una herramienta externa | MCP/plugin | GitHub, Figma, documentación |

Autorizar un comando no aprueba una spec. Aprobar una spec tampoco concede acceso a
red, secretos o rutas externas.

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

Tras la frase explícita, Codex actualiza el artefacto correspondiente:

```yaml
status: approved
approved_by: human
approved_at: 2026-07-10T12:00:00-06:00
```

Luego ejecuta:

```bash
python3 .codex/scripts/sello.py sellar-doc <ruta> --por "<nombre>"
python3 .codex/scripts/sello.py verificar-doc <ruta>
```

Las fases posteriores exigen el estado y el receipt valido. Si el artefacto cambia,
se re-aprueba y re-sella con `--re-sellar`.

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

La guia completa esta en [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

- Si el framework parece incompleto, ejecuta `python3 scripts/verificar.py` en la
  terminal.
- Si el script pasa pero Codex no ve los skills, abre `/skills`. Las rutas de skills
  cambiaron entre versiones; revisa
  [HERRAMIENTAS_CODEX.md](HERRAMIENTAS_CODEX.md#3-skills) antes de mover archivos.
- Si Codex no toma un skill visible por su nombre, invócalo explícito con
  `$stark-<fase>` o describe el resultado para disparar la invocación implícita.
- Si Codex no aplica las reglas de formato, pídele: `Lee completa la reference del
  caso en .codex/skills/stark-<fase>/references/ antes de actuar`.
- Si un servidor externo no aparece, ejecuta `codex mcp list` en terminal y abre
  `/mcp` dentro de Codex; reinicia después de agregar o autenticar un servidor.
- Si Codex pide permiso inesperadamente, distingue si solicita autoridad técnica o
  la aprobación de una fase. Consulta
  [HERRAMIENTAS_CODEX.md](HERRAMIENTAS_CODEX.md#2-configuración-global-y-de-proyecto).
- Si Codex salta a código, vuelve al gate actual y exige el artefacto de la fase.
- Si requirements crece demasiado, divide el feature.
- Si design contradice requirements, vuelve a requirements y revalida.
- Si tasks no tienen criterios de hecho, no están listas.
- Si mantenimiento documenta todo el sistema, reduce el intent al delta y genera
  sustrato.
