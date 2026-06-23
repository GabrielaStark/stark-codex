# .codex/ — Skills y configuracion de stark-codex

Esta carpeta contiene las piezas nativas de Codex que implementan stark-codex.

```text
.codex/
├── config.toml          # config de proyecto: aprobacion, sandbox, modelo
└── skills/              # un skill por fase + auxiliares
    ├── stark-init/
    ├── stark-requirements/
    │   └── references/  # reglas canonicas verbatim (EARS, Kiro-strict, checklist)
    ├── stark-prototype/
    ├── stark-design/
    ├── stark-tasks/
    ├── stark-build/
    ├── stark-review/
    ├── stark-audit/
    ├── onboarding/
    └── reglas-negocio/
```

## Skills

Un **skill** es un directorio con un `SKILL.md` (frontmatter `name` + `description`)
y, opcionalmente, `references/` (documentacion que el skill consulta). Codex los
descubre solo en `.codex/skills/`.

### Como se invoca un skill

- **Explicito**: escribe `$stark-requirements` o abre el menu con `/skills`.
- **Implicito**: describe la tarea ("levanta los requirements de este feature") y
  Codex elige el skill cuyo `description` coincide.

Codex entonces lee el `SKILL.md` completo, sigue su workflow, lee las `references/`
que el caso indique, escribe los artefactos al disco y ejecuta el checklist de
auto-validacion antes de cerrar.

### Skills disponibles

| Skill | Fase | Que hace |
|---|---|---|
| `stark-init` | 1 | Detecta el caso de uso y prepara el sustrato |
| `stark-requirements` | 2 | Levanta `requirements.md` (nuevo / reingenieria / mantenimiento) |
| `stark-prototype` | 3 (opc.) | Mockup no funcional para validar UI |
| `stark-design` | 4 | `design.md` completo o delta de mantenimiento |
| `stark-tasks` | 5 | `tasks.md` por dependencia tecnica o por riesgo |
| `stark-build` | 6 | Ejecuta una unidad de trabajo aprobada y la verifica |
| `stark-review` | transversal | Revisa el diff actual contra los principios |
| `stark-audit` | transversal | Audita el repo completo |
| `onboarding` | sustrato | Genera `docs/CODEX.md` y `docs/BIG_PICTURE.md` |
| `reglas-negocio` | sustrato | Genera `docs/REGLAS_DE_NEGOCIO.md` |

## references/

Las reglas de formato y los checklists de cada fase (la "constitucion" de cada
artefacto) viven en `references/` dentro de su skill. El `SKILL.md` lleva el
workflow y enruta por caso; las `references/` llevan el detalle absoluto. Cada skill
de fase indica cual reference leer segun el caso (`construccion.md`, `mantenimiento.md`,
`modernizacion.md`, `reglas.md`).

## config.toml

`config.toml` es config nativa de Codex a nivel proyecto. Refuerza los gates a nivel
motor (politica de aprobacion, sandbox) y sugiere modelo. Esta documentado linea por
linea dentro del archivo. La constitucion del framework vive en `AGENTS.md` (raiz).
