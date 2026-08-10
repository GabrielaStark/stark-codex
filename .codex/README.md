# .codex/ — Skills y configuracion de stark-codex

Esta carpeta contiene las piezas nativas de Codex que implementan stark-codex.

```text
.codex/
├── config.toml          # aprobacion de herramientas y sandbox
├── scripts/sello.py     # receipts, tags y candado pre-push
└── skills/              # un skill por fase + auxiliares
    ├── stark-init/
    ├── stark-requirements/
    │   ├── agents/openai.yaml # metadata nativa de interfaz
    │   └── references/       # reglas canonicas (EARS, Kiro-strict, checklist)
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

Un **skill** es un directorio con `SKILL.md` (frontmatter `name` + `description`),
`agents/openai.yaml` para su interfaz y, opcionalmente, `references/`. Este
template los conserva aqui para la version objetivo. Verifica descubrimiento con
`/skills` y consulta `docs/documentacion/HERRAMIENTAS_CODEX.md` para compatibilidad
de rutas.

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
| `stark-tasks` | 5 | `tasks.md` vertical por defecto o por riesgo en mantenimiento |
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

`config.toml` es config nativa de Codex a nivel proyecto. Limita herramientas con
politica de aprobacion y sandbox, sin fijar el modelo del desarrollador. Los gates
semanticos viven en `AGENTS.md`; cada spec aprobada conserva frontmatter y receipt
sha256 verificable.

## scripts/sello.py

Implementa RDD: sella y verifica documentos aprobados, crea tags anotados para
lotes validados e instala el candado pre-push. Las operaciones git solo se ejecutan
con autorización explícita del humano.
