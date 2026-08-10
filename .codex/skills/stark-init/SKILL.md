---
name: stark-init
description: >-
  Fase 1 de stark-codex. Arranca un proyecto guiado por specs: detecta el caso de
  uso (nuevo, reingenieria, mantenimiento o prototipo), prepara el sustrato en
  disco y enuncia el siguiente skill. Usa este skill cuando el humano abre un repo
  con stark-codex y dice "arranca", "empieza", "inicializa", "/stark-init" o
  equivalente, o cuando aun no existe ningun artefacto del pipeline (requirements,
  design, tasks). NO uses este skill para producir specs finales ni codigo: solo
  prepara el terreno y deja claro el siguiente paso.
---

# stark-codex · Fase 1 · Inicializacion

Este skill arranca un proyecto stark-codex. NO produce specs finales: prepara el
setup y deja claro el siguiente paso del pipeline.

Antes de actuar, lee y aplica `docs/documentacion/PRINCIPIOS.md` como restricciones
duras.

## 1. Determina el caso de uso

Toma el caso del argumento que el humano escriba (`$ARGUMENTS` / texto tras la
invocacion). Si viene vacio o ambiguo, **pregunta** cual aplica:

- `nuevo`: proyecto desde cero.
- `reingenieria`: existe codigo vivo que se va a reescribir o modernizar.
- `mantenimiento`: codigo en produccion al que se agrega una feature sin romperlo.
- `prototipo`: encargo throwaway de UI que aun requiere requirements formales y
  aprobados antes de generar la maqueta.

## 2. Explica la secuencia

Muestra la secuencia del caso elegido y el siguiente skill a invocar:

| Caso | Secuencia |
|---|---|
| nuevo | `stark-init` → `stark-requirements` → [`stark-prototype`] → `stark-design` → `stark-tasks` → `stark-build` |
| reingenieria | `stark-init` + sustrato → `stark-requirements` → [`stark-prototype`] → `stark-design` → `stark-tasks` → `stark-build` |
| mantenimiento | `stark-init` + sustrato → `stark-requirements <feature>` → [`stark-prototype <feature>`] → `stark-design <feature>` → `stark-tasks <feature>` → `stark-build <feature>` |
| prototipo | `stark-init` → `stark-requirements` → aprobacion → `stark-prototype` |

En Codex cada fase se invoca como skill: `$stark-requirements`, `$stark-design`,
etc., o describiendo la tarea para que Codex elija el skill por su `description`.

## 3. Ejecuta el setup del caso

- **NUEVO**: asegura que exista `docs/inputs/`. Indica al humano que coloque ahi
  entrevistas, notas, imagenes, PDFs o formularios antes de invocar
  `stark-requirements`.

- **REINGENIERIA**: invoca la skill `onboarding` para producir `docs/CODEX.md` y
  `docs/BIG_PICTURE.md`, y la skill `reglas-negocio` para producir
  `docs/REGLAS_DE_NEGOCIO.md`. Indica que la arqueologia previa va en
  `docs/analysis/`.

- **MANTENIMIENTO**: invoca `onboarding` y `reglas-negocio` si el sustrato no
  existe. Crea `docs/features/<slug>/intent.md` desde `templates/intent.md`. Si
  falta el slug, preguntalo.

- **PROTOTIPO**: asegura `docs/inputs/` y pide ahi el brief minimo. El siguiente skill
  es `stark-requirements`; no generes una maqueta hasta que el requirements formal
  tenga `status: approved`. El prototipo sigue siendo throwaway y no es codigo de
  produccion.

## 4. Cierra

Si no existe `CONSTITUTION.md`, ofrece copiar `templates/CONSTITUTION.md`; no la
rellenes ni insistas si el humano la rechaza. Si ya existe un repo git, ofrece
instalar el candado RDD con `python3 .codex/scripts/sello.py instalar-hook`. Ejecuta
esa operacion solo con autorizacion git explicita.

Reporta que se creo/verifico en disco y enuncia el siguiente skill exacto a
invocar. No avances mas alla del setup: las specs son trabajo de las fases
siguientes, cada una con su gate humano.
