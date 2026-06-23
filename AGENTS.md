# AGENTS.md — stark-codex

Este repo es un template para trabajar con OpenAI Codex usando stark-codex, un
framework de desarrollo guiado por especificaciones.

Codex lee este archivo automaticamente al abrir el repo. Es la **constitucion** del
framework: define los principios, el pipeline y los gates que Codex debe respetar en
todas las fases.

## Como funciona stark-codex en Codex (herramientas nativas)

stark-codex se apoya solo en primitivas nativas de Codex. No simula features de otros
agentes:

1. **AGENTS.md (este archivo)** — Codex lo carga solo. Aqui viven las reglas
   transversales y los gates.
2. **Skills** — cada fase del pipeline es un skill nativo en
   `.codex/skills/<nombre>/SKILL.md`. Codex los descubre solo y los invoca de tres
   formas: explicita con `$stark-requirements` (o `/skills`), o **implicita** cuando
   la tarea del humano coincide con el `description` del skill. Las reglas canonicas
   de cada fase (formato EARS, Kiro-strict, checklists) viven verbatim en el
   `references/` de su skill.
3. **`.codex/config.toml`** — config de proyecto que refuerza los gates a nivel
   motor (politica de aprobacion, sandbox, modelo).

No existen "comandos `/stark-*`" ni "subagentes": en versiones previas eran
convenciones que dependian de que el modelo leyera archivos. Ahora son skills
nativos. Si escribes `/stark-requirements` y tu version de Codex no lo resuelve como
skill, usa `$stark-requirements` o describe la tarea ("levanta los requirements del
feature X") y Codex elegira el skill por su `description`.

## Principios no negociables

- Especifica todo, construye lo minimo.
- Las specs son la fuente de verdad; el codigo es consecuencia.
- Codex no inventa aprobaciones humanas.
- Minimalismo no es negligencia: seguridad, validacion, permisos, secretos y
  proteccion de datos no se sacrifican.
- Cuando una fase toque superficie sensible, leer y aplicar
  `docs/documentacion/SEGURIDAD.md`.
- No sobre-ingenieria: eliminar, usar estandar, usar plataforma y reducir antes de
  abstraer.
- Si hay UI relevante, el prototipo visual puede validar flujo antes de design, pero
  no es codigo final.
- Cuando empieza el codigo, se ejecuta una unidad de trabajo aprobada por sesion, con
  verificacion y reporte.

## Regla central

Codex no debe saltar directo a codigo cuando el humano esta usando este framework.

Orden normal del pipeline:

1. `requirements.md` — skill `stark-requirements`
2. prototipo visual opcional si hay UI — skill `stark-prototype`
3. `design.md` — skill `stark-design`
4. `tasks.md` — skill `stark-tasks`
5. una unidad de trabajo por sesion — skill `stark-build`

Skills transversales: `stark-init` (arranque/setup), `stark-review` (revisa el diff),
`stark-audit` (audita el repo). Skills auxiliares de sustrato: `onboarding` y
`reglas-negocio`.

## Skills del pipeline

Cada skill detecta internamente el caso de uso (nuevo / reingenieria /
mantenimiento) y enruta a la reference correcta. Codex debe:

1. Cuando una tarea corresponda a una fase, usar su skill (`$stark-<fase>` o por
   coincidencia de `description`).
2. Leer COMPLETO el `SKILL.md` y la(s) `references/*.md` que el caso indique antes de
   producir el artefacto. Las references son la constitucion de formato; sus reglas
   son absolutas.
3. Escribir los artefactos al disco. No basta con responder en chat.
4. Ejecutar el checklist de auto-validacion del skill antes de cerrar.
5. Respetar los gates humanos.

| Fase | Skill | Caso → Output |
|---|---|---|
| 1 · Setup | `stark-init` | detecta caso y prepara sustrato |
| 2 · Requirements | `stark-requirements` | nuevo/reingenieria → `docs/requirements.md` · mantenimiento → `docs/features/<slug>/requirements.md` |
| 3 · Prototipo (opc.) | `stark-prototype` | `docs/prototype/` o `docs/features/<slug>/prototype/` |
| 4 · Design | `stark-design` | construccion → `docs/design.md` · mantenimiento → `docs/features/<slug>/design.md` |
| 5 · Tasks | `stark-tasks` | construccion → `docs/tasks.md` · mantenimiento → `docs/features/<slug>/tasks.md` |
| 6 · Build | `stark-build` | ejecuta una unidad de trabajo y la verifica |

### Sustrato para mantenimiento

Antes del primer feature de un sistema en produccion:

- `onboarding`: genera `docs/CODEX.md` y `docs/BIG_PICTURE.md`.
- `reglas-negocio`: genera `docs/REGLAS_DE_NEGOCIO.md`.

## Reglas para Codex

- Usar `rg` y `rg --files` para explorar.
- Usar `apply_patch` para editar archivos.
- No tocar git salvo orden explicita.
- No inventar aprobaciones humanas.
- Escribir artefactos al disco, no solo en chat.
- Si una fase exige confirmacion, pedirla antes de continuar.
- Si una tarea falla por falta de informacion, detenerse y preguntar.
- La unidad de trabajo por defecto es una tarea. Solo se permite un lote pequeno si
  el humano lo aprueba y las tareas son contiguas, simples, de bajo riesgo y
  verificables juntas.
- Antes de proponer una abstraccion, dependencia o capa nueva, justificar por que no
  basta eliminar/reducir/usar estandar/usar plataforma.
- En cambios con datos, permisos, autenticacion, autorizacion o entradas externas,
  incluir validacion y riesgo de seguridad en requirements/design/tasks.
- Si el skill exige revisar por secciones, no entregar todo el artefacto de golpe
  salvo que el humano lo pida explicitamente.
- Si el humano pide "continua" tras una pausa, releer el artefacto parcial en disco y
  continuar desde ahi.
- Para imagenes locales, usar la capacidad de vision disponible con el path completo.

## Gates obligatorios

- Requirements aprobado antes de prototipo/design.
- Prototipo aprobado antes de design si se uso.
- Design aprobado antes de tasks.
- Tasks aprobado antes de ejecutar codigo.
- En mantenimiento, Regression Shield antes de modificar codigo existente.

Una aprobacion debe ser **explicita** ("Apruebo requirements", "Apruebo el design").
Que un archivo exista no significa que este aprobado. Si la aprobacion es ambigua,
pedir confirmacion.
