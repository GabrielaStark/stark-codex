---
description: Fase 1 · Arranca un proyecto stark-codex, detecta el caso de uso y enruta el flujo.
argument-hint: "[nuevo|reingenieria|mantenimiento|prototipo] [slug-feature]"
---

Lee `docs/documentacion/PRINCIPIOS.md` y aplica sus reglas como restricciones duras.

Este comando arranca un proyecto stark-codex. No produce specs finales: prepara el setup y deja claro el siguiente paso.

## 1. Determina el caso de uso

Toma el caso desde los argumentos escritos despues de `/stark-init`. Si viene vacio o ambiguo, pregunta al humano cual aplica:

- `nuevo`: proyecto desde cero.
- `reingenieria`: existe codigo vivo que se va a reescribir o modernizar.
- `mantenimiento`: codigo en produccion al que se agrega una feature sin romperlo.
- `prototipo`: mockup interactivo rapido para validar UI sin construir sistema completo.

## 2. Explica la secuencia

Muestra la secuencia del caso elegido y el siguiente comando:

| Caso | Secuencia |
|---|---|
| nuevo | `/stark-init` -> `/stark-requirements` -> [`/stark-prototype`] -> `/stark-design` -> `/stark-tasks` -> `/stark-build` |
| reingenieria | `/stark-init` + sustrato -> `/stark-requirements` -> [`/stark-prototype`] -> `/stark-design` -> `/stark-tasks` -> `/stark-build` |
| mantenimiento | `/stark-init` + sustrato -> `/stark-requirements <feature>` -> [`/stark-prototype <feature>`] -> `/stark-design <feature>` -> `/stark-tasks <feature>` -> `/stark-build <feature>` |
| prototipo | `/stark-init` -> `/stark-requirements` ligero -> `/stark-prototype` |

## 3. Ejecuta el setup del caso

- **NUEVO**: asegura que exista `docs/inputs/`. Indica al humano que coloque ahi entrevistas, notas, imagenes, PDFs o formularios antes de correr `/stark-requirements`.

- **REINGENIERIA**: ejecuta la skill `onboarding` para producir `docs/CODEX.md` y `docs/BIG_PICTURE.md`, y la skill `reglas-negocio` para producir `docs/REGLAS_DE_NEGOCIO.md`. Indica que el material de arqueologia previa va en `docs/analysis/`.

- **MANTENIMIENTO**: ejecuta `onboarding` y `reglas-negocio` si el sustrato no existe. Crea `docs/features/<slug>/intent.md` desde `templates/intent.md`. Si falta el slug, preguntalo.

- **PROTOTIPO**: prepara un requirements ligero o pide al humano el brief minimo. No lo confundas con codigo de produccion.

## 4. Cierra

Reporta que se creo/verifico y enuncia el siguiente comando exacto.
