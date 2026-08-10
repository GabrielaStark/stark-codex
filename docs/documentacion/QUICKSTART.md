# Quickstart de stark-codex

Objetivo: completar el pipeline sin leer toda la arquitectura del framework.

## Modelo mental

stark-codex no es otro programa que debas arrancar. Codex lee las reglas y skills
guardados en el repositorio; tú conversas con Codex y revisas los archivos que va
produciendo.

```text
Tú decides y apruebas -> Codex ejecuta una fase -> un archivo guarda el resultado
```

| Pieza | Responsabilidad |
|---|---|
| Humano | alcance, respuestas, aprobación y revisión |
| Codex | exploración, preguntas, artefactos, implementación y verificación |
| Skill | workflow de una fase |
| Spec | decisión persistida entre sesiones |
| Gate | parada obligatoria antes de la siguiente fase |

## Terminal o Codex

Los bloques `bash` se ejecutan en una terminal:

```bash
python3 scripts/verificar.py
```

Los bloques `text` se escriben en el chat o composer de Codex:

```text
$stark-init nuevo
```

`$stark-init` no es un ejecutable de shell. Es la invocación explícita de un skill.
También puedes pedir lo mismo con lenguaje natural.

## Antes de empezar

Desde la raíz del repositorio, ejecuta:

```bash
python3 scripts/verificar.py
```

Resultado esperado:

```text
✅ stark-codex verificado: estructura, metadata, docs y scripts en orden.
```

Luego abre Codex:

```bash
codex
```

Ya dentro de Codex, abre `/skills`. Debes ver los skills `stark-*`, `onboarding` y
`reglas-negocio`. El script valida archivos; `/skills` confirma que tu versión de
Codex realmente los descubrió.

Si no aparecen, detente y consulta [Herramientas de Codex](HERRAMIENTAS_CODEX.md#3-skills)
y [Troubleshooting](TROUBLESHOOTING.md).

## El flujo completo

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

No hay comandos personalizados ni perfiles que invocar a mano: cada skill detecta
el caso de uso (nuevo / reingeniería / mantenimiento) y carga sus reglas.

Cuando uses la forma explícita, escribe `$stark-*` dentro de Codex. Cuando uses
lenguaje natural, menciona el resultado: “levanta requirements”, “produce el design”
o “ejecuta la tarea 3”.

## Qué leer

- Para empezar: este archivo.
- Para entender instrucciones globales, skills, configuración y MCP:
  `docs/documentacion/HERRAMIENTAS_CODEX.md`.
- Para decidir criterio: `docs/documentacion/PRINCIPIOS.md`.
- Para seguridad: `docs/documentacion/SEGURIDAD.md`.
- Para el detalle de skills, mantenimiento o troubleshooting:
  `docs/documentacion/REFERENCIA.md`.
- Para entender cómo encaja con Codex: `docs/documentacion/ARQUITECTURA_CODEX.md`.

## 1. Elige pipeline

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

Resultado esperado: Codex confirma el caso, prepara únicamente las carpetas o el
intent necesarios y te indica el siguiente skill. `stark-init` no genera specs ni
código. También puede ofrecer `CONSTITUTION.md` e instalar el hook RDD; solo acepta
el hook si quieres autorizar esa operación git.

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

## 2. Produce y aprueba requirements

Lee el documento. Si falta algo, pide correcciones. No pases a design hasta aprobarlo
explícitamente.

Codex debe escribir el borrador en `docs/requirements.md` o, para mantenimiento, en
`docs/features/mi-feature/requirements.md`. El archivo nace con `status: draft`.

Frase recomendada:

```text
Apruebo requirements. Continua con $stark-design.
```

Codex registra la aprobación en el frontmatter y genera un receipt sha256. Antes de
continuar comprueba `status: approved` y ejecuta `sello.py verificar-doc`; un
borrador o un archivo modificado después de aprobarse no pasa el gate.

## 3. Prototipo opcional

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

Codex registra esa aprobacion en el `validation-log-vN.md` mas reciente.

## 4. Produce y aprueba design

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

Codex persiste el gate en `design.md` antes de crear tasks.

Resultado esperado: un design técnico suficientemente concreto para que la fase de
build no invente stack, contratos o manejo de errores, pero sin código de producción.

## 5. Produce y aprueba tasks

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

Codex persiste el gate en `tasks.md`; `stark-build` no ejecuta un archivo en
`draft`.

Resultado esperado: walking skeleton y rebanadas verticales verificables. Un orden
por capas solo es válido si el design aprobado lo justificó.

## 6. Ejecuta una unidad de código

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

## Permiso técnico o aprobación de STARK

Durante cualquier fase, Codex puede pedir permiso para usar red, ejecutar un comando
o escribir fuera del workspace. Ese permiso solo autoriza la acción técnica.

```text
Permiso de Codex != aprobación de requirements/design/tasks
```

El gate de STARK requiere una frase explícita sobre el artefacto. Aceptar una
ejecución de shell no significa aprobar la siguiente fase.

## Si pausas y vuelves después

Pide a Codex que relea el artefacto actual antes de continuar:

```text
Continua. Relee docs/requirements.md y sigue desde el último punto pendiente.
```

Para mantenimiento:

```text
Continua. Relee docs/features/mi-feature/tasks.md y sigue desde la siguiente tarea pendiente.
```

No necesitas reconstruir el contexto desde el chat: las specs, sus estados y los
checkboxes de tasks son la memoria operativa del pipeline.

## Ya puedes trabajar

Para el uso cotidiano basta con recordar:

```text
describe -> revisa -> aprueba -> avanza una fase -> ejecuta una tarea
```

Consulta [Herramientas de Codex](HERRAMIENTAS_CODEX.md) cuando quieras configurar
reglas globales, instalar skills, conectar MCP o entender permisos.
