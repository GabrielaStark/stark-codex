# SDD-Codex para principiantes

Esta guia es la version corta y directa.

## Que es esto

SDD-Codex es una plantilla para que Codex trabaje con orden.

La pieza que lo hace funcionar en Codex es `AGENTS.md`: ese archivo le indica que, cuando pidas un perfil, debe leer `.codex/agents/<perfil>.md` y los skills declarados en `.codex/skills/`.

En lugar de pedir:

```text
Hazme todo el sistema.
```

trabajas asi:

```text
Primero define requisitos.
Luego define diseno tecnico.
Luego divide tareas.
Luego ejecuta una tarea.
```

## Las 5 palabras que importan

- **Requirements**: que debe hacer el sistema.
- **Prototype**: maqueta visual para validar pantallas con cliente.
- **Design**: como se va a construir.
- **Tasks**: pasos pequenos para construirlo.
- **Gate**: aprobacion humana antes de avanzar.

## Escenario 1: sistema nuevo

Usalo cuando no hay codigo previo.

```text
docs/inputs/
  -> analista-entrevistas
  -> docs/requirements.md
  -> prototipador-visual (opcional)
  -> docs/prototype/
  -> disenador-arquitecto
  -> docs/design.md
  -> descompositor-tareas
  -> docs/tasks.md
  -> ejecutor-tarea-sdd
```

## Escenario 2: sistema nuevo basado en legacy

Usalo cuando existe un sistema viejo y quieres rehacerlo.

```text
docs/analysis/ + codigo legacy
  -> arqueologo-codigo
  -> docs/requirements.md (lo que el legacy hace hoy)
  -> curador-modernizacion-legacy
  -> docs/modernization.md
  -> docs/requirements.md (lo que el sistema nuevo debe hacer)
  -> prototipador-visual (opcional)
  -> disenador-arquitecto
  -> descompositor-tareas
  -> ejecutor-tarea-sdd
```

## Escenario 3: mantenimiento legacy

Usalo cuando ya hay un sistema funcionando y quieres agregar un feature.

```text
docs/features/<feature>/intent.md
  -> analista-feature-mantenimiento
  -> docs/features/<feature>/requirements.md
  -> prototipador-visual (opcional)
  -> docs/features/<feature>/prototype/
  -> disenador-delta-mantenimiento
  -> docs/features/<feature>/design.md
  -> descompositor-riesgo-mantenimiento
  -> docs/features/<feature>/tasks.md
  -> ejecutor-tarea-sdd
```

## Comandos que normalmente escribes en Codex

Sistema nuevo:

```text
Usa el perfil analista-entrevistas para producir docs/requirements.md.
```

Legacy rewrite:

```text
Usa el perfil arqueologo-codigo para producir docs/requirements.md.
Usa el perfil curador-modernizacion-legacy para producir docs/modernization.md y actualizar docs/requirements.md.
```

Mantenimiento:

```text
Usa el perfil analista-feature-mantenimiento para producir docs/features/mi-feature/requirements.md.
```

Prototipo:

```text
Usa el perfil prototipador-visual para producir docs/prototype/.
```

Ejecucion:

```text
Usa el perfil ejecutor-tarea-sdd para ejecutar la siguiente tarea pendiente.
```

## Reglas de seguridad

- No avances sin aprobacion.
- No ejecutes todo `tasks.md` de golpe.
- No marques una tarea como completada si no fue verificada.
- No uses el prototipo como codigo final.
- En legacy, no copies bugs sin decidirlo.
- En mantenimiento, no modifiques codigo existente sin Regression Shield.
