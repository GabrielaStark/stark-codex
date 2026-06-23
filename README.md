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

## Quick Start

Si eres nuevo, lee solo esto:

1. Este `README.md`.
2. [Quickstart](docs/documentacion/QUICKSTART.md).
3. [Principios](docs/documentacion/PRINCIPIOS.md) cuando tengas duda de criterio.
4. [Seguridad](docs/documentacion/SEGURIDAD.md) si el proyecto toca usuarios, datos, permisos o integraciones.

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
cp -r /tmp/stark-codex/AGENTS.md /tmp/stark-codex/.codex /tmp/stark-codex/templates .
mkdir -p docs/documentacion docs/features docs/inputs docs/analysis
cp /tmp/stark-codex/docs/documentacion/*.md docs/documentacion/
cp /tmp/stark-codex/docs/features/README.md docs/features/
rm -rf /tmp/stark-codex
```

Para mantenimiento, antes del primer feature genera el sustrato del repo:

```text
Usa la skill onboarding para generar docs/CODEX.md y docs/BIG_PICTURE.md.
Usa la skill reglas-negocio para generar docs/REGLAS_DE_NEGOCIO.md.
```

## Cuando NO usarlo

No uses stark-codex para scripts desechables, experimentos de una tarde o cambios triviales donde escribir specs tome mas que hacer el cambio. Este framework paga mejor cuando el costo de equivocarse importa: clientes reales, datos, UI validable, mantenimiento, legacy o trabajo que otro dev tendra que revisar.

## Como funciona en Codex

La ruta normal es escribir comandos `/stark-*`. Codex los interpreta porque `AGENTS.md` le ordena leer `.codex/commands/stark-*.md`.

```text
/stark-init nuevo
/stark-requirements
/stark-prototype
/stark-design
/stark-tasks
/stark-build
```

Cada comando enruta a un perfil de `.codex/agents/`, y cada perfil carga sus reglas desde `.codex/skills/`.

Comandos disponibles:

```text
/stark-init [nuevo|reingenieria|mantenimiento] [feature]
/stark-requirements [feature]
/stark-prototype [feature]
/stark-design [feature]
/stark-tasks [feature]
/stark-build [tarea]
/stark-review
/stark-audit
```

El prototipo es una maqueta clickable no funcional. Sirve para validar flujo visual antes de design. No decide stack final y no se reutiliza como codigo de produccion.

## Arquitectura del framework

```text
stark-codex/
├── AGENTS.md
├── .codex/
│   ├── commands/
│   ├── agents/
│   └── skills/
├── docs/
│   ├── inputs/
│   ├── analysis/
│   ├── features/
│   └── documentacion/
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

En build, la unidad normal es una tarea. Un lote pequeno solo es valido si el humano lo aprueba y las tareas son contiguas, simples, de bajo riesgo y verificables juntas.

Una aprobacion debe ser explicita. Ejemplos:

```text
Apruebo requirements. Continua con /stark-design.
Apruebo el prototipo. Continua con /stark-design.
Apruebo tasks. Ejecuta /stark-build tarea 1.
```

## Documentacion

- [Principios](docs/documentacion/PRINCIPIOS.md)
- [Seguridad](docs/documentacion/SEGURIDAD.md)
- [Quickstart](docs/documentacion/QUICKSTART.md)
- [Referencia](docs/documentacion/REFERENCIA.md)
