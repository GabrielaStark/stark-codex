# Arquitectura de stark-codex sobre Codex

Este documento explica cómo está ensamblado el framework. Para usarlo por primera
vez, empieza en [QUICKSTART.md](QUICKSTART.md). Para conocer las herramientas sin
detalle interno, consulta [HERRAMIENTAS_CODEX.md](HERRAMIENTAS_CODEX.md).

## Principio de diseño

stark-codex guarda instrucciones, workflows y estado en archivos que Codex puede
descubrir. No necesita un daemon, una base de datos del framework ni comandos
personalizados.

```text
AGENTS.md     -> reglas duraderas
Skill         -> workflow de una fase
Reference     -> formato y checklist especializado
Spec          -> decisiones y estado aprobado
config.toml   -> permisos y defaults operativos
```

Las piezas metodológicas se versionan con el repositorio. Por eso otro desarrollador
puede abrir el proyecto y continuar desde los artefactos, sin reconstruir el chat.

## 1. Cadena de instrucciones

Codex construye una cadena de instrucciones al iniciar una sesión:

1. Lee `~/.codex/AGENTS.override.md` o `~/.codex/AGENTS.md` como guía personal.
2. Desde la raíz del proyecto hasta el directorio actual, lee un archivo aplicable
   por nivel: `AGENTS.override.md`, `AGENTS.md` o un fallback configurado.
3. Las instrucciones más cercanas al archivo de trabajo aparecen después y pueden
   especializar las anteriores.

En stark-codex, el `AGENTS.md` raíz es la constitución del proyecto. Declara YAGNI,
SDD, el pipeline, los gates y los límites de ejecución. No contiene las reglas
detalladas de EARS o de cada artefacto; esas viven en los skills.

Documentación oficial: [AGENTS.md](https://developers.openai.com/codex/guides/agents-md).

## 2. Skills y references

Cada fase es un skill. Su estructura es:

```text
<skill>/
├── SKILL.md              # cuándo se activa y workflow
├── agents/openai.yaml    # nombre y prompt visibles en la interfaz
└── references/           # reglas detalladas, cargadas solo cuando aplican
```

El frontmatter de `SKILL.md` tiene dos campos esenciales:

```yaml
---
name: stark-requirements
description: Cuándo usar y cuándo no usar este workflow.
---
```

El `description` permite invocación implícita. `$stark-requirements` fuerza la
invocación explícita. `agents/openai.yaml` mejora cómo aparece en selectores, pero no
reemplaza las instrucciones de `SKILL.md`.

### Rutas y compatibilidad

La documentación actual de Codex define `.agents/skills/` para skills de repositorio
y `~/.agents/skills/` para skills personales. También existen ubicaciones de
administrador y skills incluidos por OpenAI.

Este template conserva sus skills en `.codex/skills/`, ubicación descubierta por la
versión objetivo con la que fue construido. Como Codex ha cambiado rutas de
creación entre versiones, se verifican dos cosas distintas:

```bash
python3 scripts/verificar.py  # estructura y consistencia del framework
```

```text
/skills                          # descubrimiento en la versión actual
```

Si el script pasa pero `/skills` no muestra STARK, no copies archivos a ciegas:
consulta la ruta oficial de tu versión y adapta la instalación de forma explícita.

Documentación oficial: [skills](https://developers.openai.com/codex/skills).

## 3. Configuración operativa

Codex combina configuración en varias capas. Las principales son:

```text
~/.codex/config.toml       # preferencias personales
<repo>/.codex/config.toml  # proyecto confiable
```

La precedencia simplificada es: flags de CLI, configuración del proyecto más
cercana, perfil seleccionado, configuración personal, configuración del sistema y
defaults incluidos.

stark-codex usa `.codex/config.toml` para defaults conservadores:

- `approval_policy = "on-request"` para solicitar autoridad cuando haga falta;
- `sandbox_mode = "workspace-write"` para limitar escrituras al workspace;
- razonamiento medio sin fijar un modelo para todos los desarrolladores.

La configuración controla acciones técnicas. No puede reemplazar los gates
semánticos de STARK.

Documentación oficial: [configuración](https://developers.openai.com/codex/config-basic).

## 4. Estado persistente

Las conversaciones son temporales; las specs son la memoria del pipeline.

```yaml
---
artifact: requirements
status: approved
approved_by: human
approved_at: 2026-07-10T12:00:00-06:00
---
```

El archivo nace como `draft`. Codex solo cambia a `approved` después de una frase
explícita del humano y entonces genera un receipt sha256. La siguiente fase verifica
frontmatter y receipt antes de actuar.

El prototipo persiste su aprobación en `validation-log-vN.md`. `tasks.md` conserva
además el avance mediante checkboxes. Así una sesión nueva puede resolver el estado
sin confiar en memoria conversacional.

## 5. Flujo de una fase

Ejemplo de mantenimiento:

```text
Humano: $stark-requirements pagos-tarjeta
             |
             v
Codex descubre el skill y detecta mantenimiento
             |
             v
Lee intent + código + sustrato + reference del caso
             |
             v
Pregunta huecos y escribe requirements.md como draft
             |
             v
Ejecuta checklist y espera aprobación humana
             |
             v
Actualiza status + sella; verifica ambos; design queda habilitado
```

Una fase no llama automáticamente a la siguiente. El gate mantiene al humano en el
circuito y hace revisable cada decisión.

## 6. Herramientas opcionales alrededor del pipeline

### MCP

Conecta Codex con datos y acciones externas. Puede aportar contexto a requirements,
design o review, pero no cambia el orden del pipeline ni concede aprobación.

### Plugins

Empaquetan skills, MCP, hooks y assets para distribución. Son útiles si stark-codex
se distribuye como producto instalable; no son necesarios para iterar dentro de este
repositorio.

### Subagentes

Codex actual puede delegar tareas independientes. STARK no representa sus fases como
subagentes: una fase es un skill y una spec. En auditorías o exploración, subagentes
de lectura pueden ahorrar tiempo; en build, varios escritores sobre la misma unidad
rompen la revisión granular.

### Hooks

Aplican controles automáticos alrededor de herramientas. Complementan instrucciones,
pero no sustituyen una aprobación humana de contenido.

Consulta ejemplos y criterios de uso en
[HERRAMIENTAS_CODEX.md](HERRAMIENTAS_CODEX.md).

## 7. Decisiones de extensión

Antes de agregar una pieza, elige la superficie mínima:

| Necesidad | Superficie |
|---|---|
| regla de este repo | `AGENTS.md` |
| workflow repetible | skill |
| detalle pesado de un skill | `references/` |
| operación determinista repetida | script del skill |
| datos o acciones externas | MCP |
| distribución de varias extensiones | plugin |
| cumplimiento técnico automático | hook |

Agregar una fase nueva exige demostrar que no cabe como variante de un skill
existente. Agregar una abstracción exige demostrar que eliminar, reducir, usar la
plataforma o una herramienta estándar no resuelve el problema.

## Lo que deliberadamente no hace

- No convierte cada rol metodológico en un agente autónomo.
- No ejecuta todo `tasks.md` en una sola sesión.
- No guarda aprobaciones solo en el chat.
- No fija un modelo único para todos los equipos.
- No instala integraciones externas que el proyecto no necesita.

La arquitectura intenta que el framework desaparezca del camino: suficiente
estructura para evitar deriva, sin una plataforma paralela que mantener.
