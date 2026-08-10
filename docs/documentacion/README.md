# Documentación de stark-codex

Esta carpeta explica cómo usar stark-codex y cómo encaja con Codex. No necesitas
conocer frameworks agénticos; sí conviene haber usado Codex al menos una vez.

## La idea en un minuto

stark-codex no es un programa que corre por separado ni un grupo de agentes
autónomos. Es un protocolo guardado dentro del repositorio:

```text
Humano  -> define intención, responde dudas, revisa y aprueba
Codex   -> ejecuta la receta de trabajo de la fase actual
Skills  -> guardan esa receta reutilizable
Specs   -> guardan decisiones y estado entre sesiones
Gates   -> impiden avanzar sin aprobación humana explícita
Código  -> aparece solo desde una tarea aprobada
```

La conversación coordina el trabajo; los archivos conservan el estado.

## Por dónde empezar

| Necesito | Leer |
|---|---|
| Ejecutar mi primer flujo | [QUICKSTART.md](QUICKSTART.md) |
| Entender AGENTS global, skills, config, MCP y otras herramientas | [HERRAMIENTAS_CODEX.md](HERRAMIENTAS_CODEX.md) |
| Decidir si algo viola YAGNI o SDD | [PRINCIPIOS.md](PRINCIPIOS.md) |
| Entender cómo está construido el framework | [ARQUITECTURA_CODEX.md](ARQUITECTURA_CODEX.md) |
| Consultar rutas, gates y casos de uso | [REFERENCIA.md](REFERENCIA.md) |
| Diseñar una superficie sensible | [SEGURIDAD.md](SEGURIDAD.md) |
| Entender decisiones deliberadas | [DECISIONES.md](DECISIONES.md) |
| Resolver un bloqueo | [TROUBLESHOOTING.md](TROUBLESHOOTING.md) |

Ruta recomendada para una primera adopción:

```text
QUICKSTART -> HERRAMIENTAS_CODEX -> PRINCIPIOS
```

`ARQUITECTURA_CODEX` y `REFERENCIA` son material de consulta. No necesitas leerlos
completos para ejecutar un feature.

## Cómo leer los ejemplos

Este bloque se ejecuta en una terminal normal:

```bash
python3 scripts/verificar.py
```

Este bloque se escribe en el chat o composer de Codex:

```text
$stark-requirements
```

Esta frase también se escribe en Codex; no es un comando:

```text
Apruebo requirements. Continúa con $stark-design.
```

## Responsabilidades

El humano decide el alcance, aprueba las specs y revisa cada incremento. Codex
explora, pregunta, escribe los artefactos, ejecuta una tarea y presenta evidencia.

Una aprobación de herramientas de Codex no equivale a aprobar una spec de STARK:

- **Permiso de Codex**: autoriza una acción técnica, como usar red o escribir fuera
  del workspace.
- **Gate de STARK**: confirma que el contenido de requirements, prototype, design o
  tasks es correcto para avanzar.

Son decisiones diferentes y ambas pueden ser necesarias.

## Fuente de verdad

- Metodología del proyecto: `AGENTS.md`, skills y references de este repositorio.
- Estado del feature: specs aprobadas y receipts válidos.
- Capacidades de Codex: documentación oficial enlazada desde
  [HERRAMIENTAS_CODEX.md](HERRAMIENTAS_CODEX.md).

Cuando una versión de Codex cambie una ruta o una capacidad, verifica primero
`/skills`, `/mcp`, `codex --version` y la documentación oficial. No adivines.
