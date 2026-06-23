# Arquitectura de stark-codex sobre Codex

Este documento explica **cómo** stark-codex se apoya en las primitivas nativas de
OpenAI Codex. Es la referencia para quien quiera entender o extender el framework sin
asumir cosas de otros agentes (p. ej. Claude Code).

## Principio de diseño

stark-codex no simula features que Codex no tiene. Usa solo lo que Codex carga y
ejecuta de forma nativa. Esto importa porque un framework basado en convenciones
("por favor, lee este archivo") depende de que el modelo coopere; uno basado en
primitivas nativas depende del **motor**, que es más fiable.

## Las tres primitivas nativas que usa

### 1. AGENTS.md (constitución)

Codex lee `AGENTS.md` automáticamente al abrir el repo (y respeta versiones anidadas
y `AGENTS.override.md`). Es donde viven los principios, el pipeline y los gates. No
hay que invocarlo: siempre está en contexto.

En stark-codex, `AGENTS.md` define las reglas transversales y enuncia qué skill cubre
cada fase. No contiene el detalle de cada fase (eso vive en los skills).

### 2. Skills (workflows por fase)

Un **skill** es un directorio con un `SKILL.md` (frontmatter `name` + `description`)
y, opcionalmente, `references/`, `scripts/`, `assets/`. Codex descubre los skills del
proyecto en `.codex/skills/` y los puede invocar de tres formas:

- **Explícita**: `$stark-requirements` o el menú `/skills`.
- **Implícita**: cuando la tarea descrita por el humano coincide con el `description`
  del skill, Codex lo elige solo. Por eso cada `description` dice **cuándo** usar el
  skill y **cuándo no**.

En stark-codex hay **un skill por fase**. Cada skill:

1. Lleva en su `SKILL.md` el workflow operativo y el enrutamiento por caso de uso
   (nuevo / reingeniería / mantenimiento).
2. Lleva en su `references/` las reglas canónicas absolutas (formato EARS,
   estructura Kiro-strict, checklists de auto-validación). El skill indica qué
   reference leer según el caso.

Esta separación es deliberada: el `SKILL.md` se mantiene legible y enfocado; el
detalle pesado y estable vive en `references/`, que el skill carga bajo demanda.

```text
.codex/skills/stark-requirements/
├── SKILL.md                 # workflow + enrutamiento por caso
└── references/
    ├── construccion.md      # reglas EARS/Kiro (nuevo y reingeniería)
    ├── mantenimiento.md     # reglas del delta (Surface of Contact, invariantes)
    └── modernizacion.md     # matriz preservar/corregir/eliminar/agregar
```

### 3. .codex/config.toml (refuerzo por motor)

Config nativa de proyecto. stark-codex la usa para reforzar los gates a nivel motor:

- `approval_policy = "on-request"` — Codex pide confirmación antes de acciones con
  efecto. Es el gate humano del build, garantizado por el motor, no solo por la
  disciplina del modelo.
- `sandbox_mode = "workspace-write"` — Codex lee todo el repo y escribe dentro del
  workspace, pero red y rutas externas quedan restringidas salvo aprobación.
- `model` / `model_reasoning_effort` — sugeridos por el template.

Precedencia (de mayor a menor): flags de CLI > perfil > `.codex/config.toml` >
`~/.codex/config.toml` > defaults.

## Qué NO usa (y por qué)

| Concepto | Estado en Codex | Decisión en stark-codex |
|---|---|---|
| Comandos `/stark-*` | Los custom prompts están **deprecados** | Reemplazados por skills (`$stark-*` o invocación implícita) |
| Subagentes / "perfiles" | Codex no tiene subagentes | Los roles se fusionaron como workflow dentro de cada skill de fase |

Versiones previas de stark-codex usaban `.codex/commands/` y `.codex/agents/`. Eran
texto que dependía de que `AGENTS.md` ordenara al modelo leerlos: frágil. Su
contenido se migró sin pérdida a los skills nativos.

## Cómo fluye una fase, paso a paso

Ejemplo: el humano quiere levantar requirements de un feature de mantenimiento.

1. El humano escribe `$stark-requirements pagos-tarjeta` (o describe la tarea).
2. Codex carga `.codex/skills/stark-requirements/SKILL.md`.
3. El skill detecta el caso MANTENIMIENTO (hay `intent.md`, hay sistema en
   producción) y carga `references/mantenimiento.md`.
4. Codex ejecuta el workflow: lee intent + sustrato, triangula con el código, mapea
   Surface of Contact e Invariantes, resuelve huecos preguntando, escribe el
   artefacto al disco y corre el checklist de auto-validación.
5. Codex se detiene en el gate humano: no avanza a design sin aprobación explícita.

`AGENTS.md` está en contexto todo el tiempo garantizando los principios y los gates;
`config.toml` hace que cualquier acción con efecto pida confirmación.

## Extender el framework

- **Nueva fase o variante**: crea `.codex/skills/<nombre>/SKILL.md` con un
  `description` preciso (cuándo sí, cuándo no) y, si tiene reglas pesadas, ponlas en
  `references/`.
- **Desactivar un skill** sin borrarlo: usa un bloque `[[skills.config]]` en
  `.codex/config.toml` con `enabled = false`.
- **Reglas globales del usuario**: van en `~/.codex/AGENTS.md` o
  `~/.codex/config.toml`; el proyecto las sobreescribe según la precedencia.
