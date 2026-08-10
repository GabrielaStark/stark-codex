# stark-codex

Framework de desarrollo guiado por especificaciones para OpenAI Codex.

> Especifica todo. Construye lo minimo. Aprueba cada fase. Implementa una unidad de trabajo a la vez.

stark-codex ayuda a trabajar con Codex sin caer en "prompt directo -> mucho codigo -> dificil de revisar". Convierte una idea en specs revisables, prototipos cuando hay UI, design suficiente, tareas verificables y builds pequenos con seguridad por defecto.

## Que problema resuelve

Codex puede escribir codigo muy rapido. El problema es que, sin estructura, tambien puede construir cosas que nadie pidio, romper comportamiento existente o generar una app dificil de revisar.

stark-codex le pone disciplina al flujo:

```text
Idea
  |
  v
Requirements
  |
  v
Prototype opcional
  |
  v
Design
  |
  v
Tasks
  |
  v
Build
  |
  v
Review
```

Las specs son la fuente de verdad. El codigo es consecuencia.

## Por que no solo pedirle codigo a Codex

| Enfoque | Resultado |
|---|---|
| Prompt directo a Codex | Codigo rapido, riesgo alto, decisiones implicitas, revision dificil |
| stark-codex | Codigo mas lento, riesgo menor, decisiones visibles, revision por fases |

El objetivo no es que Codex escriba mas codigo. Es que escriba el codigo correcto, en el momento correcto, con el menor diseno necesario.

## Principios

1. **Specs primero**: no hay codigo sin requirements aprobados.
2. **Prototipos si hay UI**: se valida flujo visual antes de comprometer arquitectura.
3. **Gates humanos**: Codex no inventa aprobaciones.
4. **No sobre-ingenieria**: se prefiere eliminar, usar estandar, usar plataforma y reducir antes de abstraer.
5. **Seguridad por diseño**: validacion, permisos, errores, secretos y datos sensibles no se sacrifican.
6. **Trazabilidad**: design rastrea a requirements; tasks rastrean a design/requirements; codigo viene de una task.
7. **Una unidad por sesion**: por defecto una tarea; excepcionalmente un lote pequeno aprobado, verificable y de bajo riesgo.
8. **Evidencia RDD**: cada spec aprobada conserva un receipt sha256; cada lote
   validado puede quedar ligado a su commit mediante un tag anotado.

## Quick Start

Si eres nuevo, lee solo esto:

1. Este `README.md`.
2. [Índice de documentación](docs/documentacion/README.md).
3. [Quickstart](docs/documentacion/QUICKSTART.md).
4. [Herramientas de Codex](docs/documentacion/HERRAMIENTAS_CODEX.md) para entender
   instrucciones globales, skills, configuración y MCP.
5. [Principios](docs/documentacion/PRINCIPIOS.md) cuando tengas duda de criterio.
6. [Seguridad](docs/documentacion/SEGURIDAD.md) si el proyecto toca usuarios, datos, permisos o integraciones.

stark-codex cubre tres casos de uso:

| Situacion | Pipeline | Entrada principal |
|---|---|---|
| Sistema nuevo | Greenfield | `docs/inputs/` |
| Sistema nuevo basado en legacy | Brownfield-rewrite | `docs/analysis/` + codigo legacy |
| Sistema en produccion + feature nuevo | Mantenimiento | `docs/features/<feature>/intent.md` |

### Instalar como repo nuevo

```bash
git clone https://github.com/GabrielaStark/stark-codex.git mi-proyecto
cd mi-proyecto
rm -rf .git
git init
codex
```

### Instalar en un repo existente

Desde la raiz del repo de produccion:

```bash
git clone --depth 1 https://github.com/GabrielaStark/stark-codex.git /tmp/stark-codex
cp -r /tmp/stark-codex/AGENTS.md /tmp/stark-codex/.codex /tmp/stark-codex/templates /tmp/stark-codex/scripts .
mkdir -p docs/documentacion docs/features docs/inputs docs/analysis
cp /tmp/stark-codex/docs/documentacion/*.md docs/documentacion/
cp /tmp/stark-codex/docs/features/README.md docs/features/
cp /tmp/stark-codex/requirements-dev.txt .
cp /tmp/stark-codex/LICENSE LICENSE.stark
rm -rf /tmp/stark-codex
```

### Herramienta local, producto versionado

En un repo consumidor, `AGENTS.md`, `.codex/`, `templates/`, `scripts/`,
`docs/documentacion/`, `docs/features/README.md` y `LICENSE.stark` son la herramienta local y pueden
gitignorearse. El código del proyecto, sus specs, `docs/.stark/receipts/`,
`docs/.stark/STARK.md`, `CONSTITUTION.md` y los tags de lote son producto/evidencia y
sí se versionan. Ignorar la herramienta no borra sus archivos del disco.

Para mantenimiento, antes del primer feature genera el sustrato del repo:

```text
$onboarding        (genera docs/CODEX.md y docs/BIG_PICTURE.md)
$reglas-negocio    (genera docs/REGLAS_DE_NEGOCIO.md)
```

## Verifica tu instalacion

Antes de entregar el repo a un dev, confirma en ~2 minutos que Codex carga los skills de forma nativa. Abre Codex en el repo (`codex`) y prueba:

```text
1. /skills
   → deben aparecer los 8 stark-* + onboarding + reglas-negocio.

2. $stark-init nuevo
   → Codex detecta el caso y prepara docs/inputs/ SIN avanzar a requirements.

3. levanta los requirements de este proyecto
   → invocacion implicita: Codex debe elegir stark-requirements por su description.
```

Tambien puedes ejecutar `python3 scripts/verificar.py` para validar estructura,
frontmatter, metadata, enlaces y residuos de Claude. Si responde bien, la
instalacion esta lista. Si `/skills` no lista los skills, consulta la nota de
compatibilidad en
[Herramientas de Codex](docs/documentacion/HERRAMIENTAS_CODEX.md#3-skills); las rutas
de creación cambiaron entre versiones.

## Cuando NO usarlo

No uses stark-codex para scripts desechables, experimentos de una tarde o cambios triviales donde escribir specs tome mas que hacer el cambio. Este framework paga mejor cuando el costo de equivocarse importa: clientes reales, datos, UI validable, mantenimiento, legacy o trabajo que otro dev tendra que revisar.

## Como funciona en Codex

stark-codex usa superficies **nativas** de Codex: `AGENTS.md`, skills, metadata
`agents/openai.yaml` y `.codex/config.toml`. El template conserva sus skills bajo
`.codex/skills/` para la versión objetivo y verifica el descubrimiento real con
`/skills`. No hay comandos personalizados ni subagentes simulados.

Cada fase es un skill. Se invoca de dos formas:

- **Explicita**: `$stark-requirements` (o el menu `/skills`).
- **Implicita**: describe la tarea ("levanta los requirements de este feature") y
  Codex elige el skill por su `description`.

```text
$stark-init nuevo
$stark-requirements
$stark-prototype
$stark-design
$stark-tasks
$stark-build
```

Skills disponibles:

```text
stark-init [nuevo|reingenieria|mantenimiento|prototipo] [feature]
stark-requirements [feature]
stark-prototype [feature]
stark-design [feature]
stark-tasks [feature]
stark-build [tarea]
stark-review
stark-audit
```

Cada skill detecta internamente el caso de uso y carga sus reglas canonicas desde su
propio `references/`. El detalle de la arquitectura nativa esta en
[Arquitectura Codex](docs/documentacion/ARQUITECTURA_CODEX.md).

El prototipo es una maqueta clickable no funcional. Sirve para validar flujo visual antes de design. No decide stack final y no se reutiliza como codigo de produccion.

## Arquitectura del framework

```text
stark-codex/
├── AGENTS.md                 # constitucion (Codex la auto-carga)
├── .codex/
│   ├── config.toml           # aprobacion de herramientas y sandbox
│   ├── scripts/sello.py      # receipts, tags y candado pre-push
│   └── skills/               # un skill por fase + auxiliares
│       └── stark-*/
│           ├── agents/openai.yaml # metadata nativa de interfaz
│           └── references/   # reglas canonicas (EARS, Kiro-strict, checklist)
├── docs/
│   ├── inputs/
│   ├── analysis/
│   ├── features/
│   └── documentacion/
├── scripts/                  # verificador + pruebas RDD
├── .github/workflows/        # CI del framework
└── templates/
```

## Incrementos visibles

`tasks.md` debe favorecer rebanadas verificables:

```text
1. El usuario puede iniciar sesion con validacion real.
2. El usuario puede crear un registro.
3. El usuario puede ver el registro creado.
4. El usuario puede editarlo con permisos correctos.
```

Evita tareas por capas que no muestran software funcionando:

```text
1. Crear base de datos.
2. Crear backend.
3. Crear frontend.
```

## Gates obligatorios

```text
requirements -> prototipo opcional -> design -> tasks -> una unidad de trabajo por sesion
```

Cada fase requiere aprobacion humana antes de avanzar. En mantenimiento, el Regression Shield va antes de tocar codigo existente.

`requirements.md`, `design.md` y `tasks.md` nacen con `status: draft` en su
frontmatter. Cuando el humano aprueba explicitamente, Codex cambia ese artefacto a
`status: approved`, registra quien/cuando y genera un receipt sha256 con
`.codex/scripts/sello.py`. La fase siguiente valida ambos controles, por lo que el
gate sobrevive a cambios de sesion y detecta ediciones posteriores.

En build, la unidad normal es una tarea. Un lote pequeno solo es valido si el humano lo aprueba y las tareas son contiguas, simples, de bajo riesgo y verificables juntas.

Una aprobacion debe ser explicita. Ejemplos:

```text
Apruebo requirements. Continua con $stark-design.
Apruebo el prototipo. Continua con $stark-design.
Apruebo tasks. Ejecuta $stark-build tarea 1.
```

## Documentacion

- [Empieza aquí](docs/documentacion/README.md)
- [Herramientas de Codex](docs/documentacion/HERRAMIENTAS_CODEX.md)
- [Arquitectura Codex](docs/documentacion/ARQUITECTURA_CODEX.md)
- [Principios](docs/documentacion/PRINCIPIOS.md)
- [Seguridad](docs/documentacion/SEGURIDAD.md)
- [Quickstart](docs/documentacion/QUICKSTART.md)
- [Referencia](docs/documentacion/REFERENCIA.md)
- [Decisiones](docs/documentacion/DECISIONES.md)
- [Troubleshooting](docs/documentacion/TROUBLESHOOTING.md)
