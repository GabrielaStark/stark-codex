# SDD-Codex

Template para trabajar proyectos con Codex usando SDD: Spec-Driven Development.

`AGENTS.md` es parte esencial del template: ahi esta el protocolo que le dice a Codex como interpretar `.codex/agents/` y `.codex/skills/`.

La idea simple:

1. Primero escribes **que se necesita** (`requirements.md`).
2. Luego decides **como se construye** (`design.md`).
3. Luego partes el trabajo en pasos chicos (`tasks.md`).
4. Luego Codex ejecuta **una tarea por sesion**.

Esto evita el "hazme la app completa" que produce codigo dificil de revisar.

## Para que sirve

Este template sirve para tres escenarios:

| Escenario | Cuando usarlo | Pipeline |
|---|---|---|
| Sistema nuevo | No existe sistema previo | Greenfield |
| Sistema nuevo basado en legacy | Existe sistema viejo y lo quieres rehacer/mejorar | Legacy-informed |
| Mantenimiento legacy | Existe sistema en produccion y agregas un feature sin romperlo | Mantenimiento |

Si el proyecto tiene pantallas, puedes agregar un **prototipo de validacion** antes del design.

## Como usarlo desde cero

### 1. Crear un proyecto desde este template

Con GitHub CLI:

```bash
gh repo create mi-proyecto --template GabrielaStark/SDD-Codex
cd mi-proyecto
```

O clonando:

```bash
git clone https://github.com/GabrielaStark/SDD-Codex.git mi-proyecto
cd mi-proyecto
```

### 2. Abrir Codex en la carpeta

```bash
codex
```

### 3. Elegir tu escenario

#### A. Sistema nuevo

1. Pon entrevistas, notas, PDFs o screenshots en `docs/inputs/`.
2. En Codex escribe:

```text
Usa el perfil analista-entrevistas para producir docs/requirements.md.
```

#### B. Sistema nuevo basado en legacy

1. Pon notas de analisis en `docs/analysis/`.
2. Asegurate de que el codigo legacy este disponible.
3. En Codex escribe:

```text
Usa el perfil arqueologo-codigo para producir docs/requirements.md.
```

4. Luego decide que heredar y que corregir:

```text
Usa el perfil curador-modernizacion-legacy para producir docs/modernization.md y actualizar docs/requirements.md.
```

#### C. Mantenimiento de legacy

1. Genera contexto del sistema una vez:

```text
Usa la skill onboarding para generar docs/CODEX.md y docs/BIG_PICTURE.md.
Usa la skill reglas-negocio para generar docs/REGLAS_DE_NEGOCIO.md.
```

2. Crea el intent del feature:

```bash
mkdir -p docs/features/mi-feature
cp templates/intent.md docs/features/mi-feature/intent.md
```

3. Llena `docs/features/mi-feature/intent.md`.
4. En Codex escribe:

```text
Usa el perfil analista-feature-mantenimiento para producir docs/features/mi-feature/requirements.md.
```

## Prototipo de validacion

Si hay UI, despues de aprobar requirements puedes pedir un mockup clickable.

Sistema nuevo:

```text
Usa el perfil prototipador-visual para producir docs/prototype/.
```

Feature de mantenimiento:

```text
Usa el perfil prototipador-visual para producir docs/features/mi-feature/prototype/.
```

El prototipo NO es funcional y NO se reutiliza como codigo final. Sirve para que el cliente diga "si, ese flujo es correcto" antes de disenar arquitectura.

## Despues de requirements

Sistema nuevo o legacy-informed:

```text
Usa el perfil disenador-arquitecto para producir docs/design.md.
Usa el perfil descompositor-tareas para producir docs/tasks.md.
```

Mantenimiento:

```text
Usa el perfil disenador-delta-mantenimiento para producir docs/features/mi-feature/design.md.
Usa el perfil descompositor-riesgo-mantenimiento para producir docs/features/mi-feature/tasks.md.
```

## Ejecutar codigo

Cuando `tasks.md` este aprobado:

```text
Usa el perfil ejecutor-tarea-sdd para ejecutar la tarea 1.
```

Codex debe ejecutar una tarea, verificarla y marcarla completada. Luego sigues con la siguiente.
Si la verificacion no pasa, la tarea se queda pendiente.

## Carpetas importantes

```text
AGENTS.md            reglas operativas para que Codex lea perfiles/skills
.codex/agents/       perfiles de trabajo para Codex
.codex/skills/       reglas/checklists que los perfiles usan
docs/inputs/         material para sistemas nuevos
docs/analysis/       analisis de legacy
docs/features/       features de mantenimiento
templates/           plantillas copiables
```

## Regla de oro

No saltes fases. Cada documento se aprueba antes de pasar al siguiente:

```text
requirements -> prototype opcional -> design -> tasks -> codigo
```
