# Quickstart de stark-codex

Objetivo: que puedas arrancar un proyecto con Codex sin leer todo el framework.

Si no sabes por donde empezar, usa esta ruta:

```text
1. /stark-init nuevo
2. Pon material en docs/inputs/
3. /stark-requirements
4. Aprueba requirements
5. /stark-prototype si hay UI
6. Aprueba prototipo si se uso
7. /stark-design
8. Aprueba design
9. /stark-tasks
10. Aprueba tasks
11. /stark-build
```

Regla simple: Codex escribe specs antes de codigo, prototipa solo para validar UI, y construye una unidad verificable por sesion. Normalmente es una tarea; un lote pequeno requiere aprobacion explicita.

## Que leer

- Para empezar: este archivo.
- Para decidir criterio: `docs/documentacion/PRINCIPIOS.md`.
- Para seguridad: `docs/documentacion/SEGURIDAD.md`.
- Para detalle de perfiles, mantenimiento o troubleshooting: `docs/documentacion/REFERENCIA.md`.

## 1. Abre Codex en el repo

```bash
codex
```

## 2. Elige pipeline

Usa uno de estos comandos:

```text
/stark-init nuevo
/stark-init reingenieria
/stark-init mantenimiento mi-feature
```

Si no sabes cual usar:

- **nuevo**: no hay codigo previo relevante.
- **reingenieria**: hay codigo viejo y quieres reconstruir o modernizar.
- **mantenimiento**: hay sistema funcionando y quieres agregar/cambiar algo sin romperlo.

### Sistema nuevo

1. Pon entrevistas, notas, formularios, imagenes o PDFs en `docs/inputs/`.
2. Pide:

```text
/stark-requirements
```

Equivalente manual:

```text
Usa el perfil analista-entrevistas para producir docs/requirements.md.
Lee el perfil completo y sus skills antes de actuar.
```

### Sistema nuevo basado en legacy

1. Pon arqueologia previa en `docs/analysis/`.
2. Asegura que el codigo legacy este disponible.
3. Pide:

```text
/stark-requirements
```

Equivalente manual:

```text
Usa el perfil arqueologo-codigo para producir docs/requirements.md.
Lee el perfil completo y sus skills antes de actuar.
```

4. Si vas a modernizar, pide:

```text
Usa el perfil curador-modernizacion-legacy para producir docs/modernization.md y actualizar docs/requirements.md.
```

### Mantenimiento

1. Genera contexto una vez por repo:

```text
Usa la skill onboarding para generar docs/CODEX.md y docs/BIG_PICTURE.md.
Usa la skill reglas-negocio para generar docs/REGLAS_DE_NEGOCIO.md.
```

2. Crea el intent:

```bash
mkdir -p docs/features/mi-feature
cp templates/intent.md docs/features/mi-feature/intent.md
```

3. Llena `docs/features/mi-feature/intent.md`.
4. Pide:

```text
/stark-requirements mi-feature
```

Equivalente manual:

```text
Usa el perfil analista-feature-mantenimiento para producir docs/features/mi-feature/requirements.md.
```

## 3. Aprueba requirements

Lee el documento. Si falta algo, pide correcciones. No pases a design hasta aprobarlo explicitamente.

Frase recomendada:

```text
Apruebo requirements. Continua con /stark-design.
```

## 4. Prototipo opcional

Si hay UI relevante:

```text
/stark-prototype
```

Equivalente manual:

```text
Usa el perfil prototipador-visual para producir docs/prototype/.
```

Para mantenimiento:

```text
/stark-prototype mi-feature
```

Equivalente manual:

```text
Usa el perfil prototipador-visual para producir docs/features/mi-feature/prototype/.
```

El prototipo valida flujo visual. No es codigo final.

Si el prototipo descubre que falta una entidad, actor, permiso o flujo completo, vuelve a requirements. No metas requisitos nuevos solo en HTML.

Frase recomendada:

```text
Apruebo el prototipo. Continua con /stark-design.
```

## 5. Design

Construccion:

```text
/stark-design
```

Equivalente manual:

```text
Usa el perfil disenador-arquitecto para producir docs/design.md.
```

Mantenimiento:

```text
/stark-design mi-feature
```

Equivalente manual:

```text
Usa el perfil disenador-delta-mantenimiento para producir docs/features/mi-feature/design.md.
```

Al aprobar:

```text
Apruebo design. Continua con /stark-tasks.
```

## 6. Tasks

Construccion:

```text
/stark-tasks
```

Equivalente manual:

```text
Usa el perfil descompositor-tareas para producir docs/tasks.md.
```

Mantenimiento:

```text
/stark-tasks mi-feature
```

Equivalente manual:

```text
Usa el perfil descompositor-riesgo-mantenimiento para producir docs/features/mi-feature/tasks.md.
```

Al aprobar:

```text
Apruebo tasks. Ejecuta /stark-build con la siguiente tarea pendiente.
```

## 7. Codigo

Con tasks aprobadas:

```text
/stark-build
```

Equivalente manual:

```text
Usa el perfil ejecutor-tarea-sdd para ejecutar la siguiente tarea pendiente.
```

Codex debe ejecutar una unidad de trabajo aprobada, verificarla y marcarla completada solo si pasa.

Cada tarea debe dejar evidencia clara: que cambio, como se probo y que puede revisar el humano.

Si quieres agrupar tareas triviales:

```text
Ejecuta un lote con las tareas 3-5. Confirmo que son contiguas, simples y verificables juntas.
```

No agrupes cambios de auth, permisos, migraciones, pagos, logica de negocio critica, Regression Shield o No-Regression Validation.

## Si pausas y vuelves despues

Pide a Codex que relea el artefacto actual antes de continuar:

```text
Continua. Relee docs/requirements.md y sigue desde el ultimo punto pendiente.
```

Para mantenimiento:

```text
Continua. Relee docs/features/mi-feature/tasks.md y sigue desde la siguiente tarea pendiente.
```
