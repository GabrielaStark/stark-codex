# Quickstart de stark-codex

Objetivo: que puedas arrancar un proyecto con Codex sin leer todo el framework.

Si no sabes por dónde empezar, usa esta ruta:

```text
1. $stark-init nuevo
2. Pon material en docs/inputs/
3. $stark-requirements
4. Aprueba requirements
5. $stark-prototype si hay UI
6. Aprueba prototipo si se usó
7. $stark-design
8. Aprueba design
9. $stark-tasks
10. Aprueba tasks
11. $stark-build
```

Regla simple: Codex escribe specs antes de código, prototipa solo para validar UI, y
construye una unidad verificable por sesión. Normalmente es una tarea; un lote pequeño
requiere aprobación explícita.

## Cómo se invoca cada fase

Cada fase es un **skill** nativo de Codex. Tienes dos formas equivalentes:

- **Explícita**: escribe `$stark-requirements` (o abre el menú con `/skills`).
- **Implícita**: describe la tarea ("levanta los requirements de este proyecto") y
  Codex elige el skill por su `description`.

No hay comandos `/stark-*` ni perfiles que invocar a mano: cada skill detecta solo el
caso de uso (nuevo / reingeniería / mantenimiento) y carga sus reglas.

## Qué leer

- Para empezar: este archivo.
- Para decidir criterio: `docs/documentacion/PRINCIPIOS.md`.
- Para seguridad: `docs/documentacion/SEGURIDAD.md`.
- Para el detalle de skills, mantenimiento o troubleshooting:
  `docs/documentacion/REFERENCIA.md`.
- Para entender cómo encaja con Codex: `docs/documentacion/ARQUITECTURA_CODEX.md`.

## 1. Abre Codex en el repo

```bash
codex
```

## 2. Elige pipeline

Invoca el skill de arranque con el caso:

```text
$stark-init nuevo
$stark-init reingenieria
$stark-init mantenimiento mi-feature
```

Si no sabes cuál usar:

- **nuevo**: no hay código previo relevante.
- **reingenieria**: hay código viejo y quieres reconstruir o modernizar.
- **mantenimiento**: hay sistema funcionando y quieres agregar/cambiar algo sin
  romperlo.

### Sistema nuevo

1. Pon entrevistas, notas, formularios, imágenes o PDFs en `docs/inputs/`.
2. Invoca:

```text
$stark-requirements
```

### Sistema nuevo basado en legacy

1. Pon arqueología previa en `docs/analysis/`.
2. Asegura que el código legacy esté disponible.
3. Invoca:

```text
$stark-requirements
```

4. Si vas a modernizar, díselo: el skill produce `docs/modernization.md` y actualiza
   `docs/requirements.md` con los requirements finales del sistema nuevo.

### Mantenimiento

1. Genera contexto una vez por repo:

```text
$onboarding         (genera docs/CODEX.md y docs/BIG_PICTURE.md)
$reglas-negocio     (genera docs/REGLAS_DE_NEGOCIO.md)
```

2. Crea el intent:

```bash
mkdir -p docs/features/mi-feature
cp templates/intent.md docs/features/mi-feature/intent.md
```

3. Llena `docs/features/mi-feature/intent.md`.
4. Invoca:

```text
$stark-requirements mi-feature
```

## 3. Aprueba requirements

Lee el documento. Si falta algo, pide correcciones. No pases a design hasta aprobarlo
explícitamente.

Frase recomendada:

```text
Apruebo requirements. Continua con $stark-design.
```

## 4. Prototipo opcional

Si hay UI relevante:

```text
$stark-prototype
```

Para mantenimiento:

```text
$stark-prototype mi-feature
```

El prototipo valida flujo visual. No es código final.

Si el prototipo descubre que falta una entidad, actor, permiso o flujo completo,
vuelve a requirements. No metas requisitos nuevos solo en HTML.

Frase recomendada:

```text
Apruebo el prototipo. Continua con $stark-design.
```

## 5. Design

Construcción:

```text
$stark-design
```

Mantenimiento:

```text
$stark-design mi-feature
```

Al aprobar:

```text
Apruebo design. Continua con $stark-tasks.
```

## 6. Tasks

Construcción:

```text
$stark-tasks
```

Mantenimiento:

```text
$stark-tasks mi-feature
```

Al aprobar:

```text
Apruebo tasks. Ejecuta $stark-build con la siguiente tarea pendiente.
```

## 7. Código

Con tasks aprobadas:

```text
$stark-build
```

Codex debe ejecutar una unidad de trabajo aprobada, verificarla y marcarla completada
solo si pasa.

Cada tarea debe dejar evidencia clara: qué cambió, cómo se probó y qué puede revisar
el humano.

Si quieres agrupar tareas triviales:

```text
Ejecuta un lote con las tareas 3-5. Confirmo que son contiguas, simples y verificables juntas.
```

No agrupes cambios de auth, permisos, migraciones, pagos, lógica de negocio crítica,
Regression Shield o No-Regression Validation.

## Si pausas y vuelves después

Pide a Codex que relea el artefacto actual antes de continuar:

```text
Continua. Relee docs/requirements.md y sigue desde el último punto pendiente.
```

Para mantenimiento:

```text
Continua. Relee docs/features/mi-feature/tasks.md y sigue desde la siguiente tarea pendiente.
```
