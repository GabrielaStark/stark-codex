# Herramientas de Codex, en cristiano

Esta guía explica las piezas de Codex que más ayudan al trabajar con stark-codex.
No necesitas activarlas todas. Empieza con `AGENTS.md`, skills y la configuración
del proyecto; añade lo demás cuando resuelva un problema real.

## El mapa rápido

| Quiero que Codex... | Usa | Alcance habitual |
|---|---|---|
| recuerde una preferencia en todos mis repos | `~/.codex/AGENTS.md` | personal/global |
| respete reglas de este repositorio | `AGENTS.md` | proyecto |
| aplique reglas distintas en un subdirectorio | `AGENTS.md` anidado | carpeta |
| cambie permisos, zona aislada o defaults | `config.toml` | global o proyecto |
| repita una receta de trabajo especializada | skill | global o proyecto |
| consulte GitHub, Figma, documentación o servicios | MCP | global o proyecto |
| distribuya varias extensiones como una unidad | plugin | compartido |
| delegue análisis independientes en paralelo | subagentes | sesión |
| bloquee o inspeccione acciones automáticamente | hooks | global o proyecto |

Regla práctica: usa la superficie más pequeña que resuelva el problema. Una
preferencia puntual va en el chat; no necesita convertirse en regla global.

## 1. Instrucciones globales y de proyecto

### Qué son

`AGENTS.md` contiene instrucciones duraderas que Codex lee antes de trabajar. Es el
lugar para convenciones, comandos de verificación, límites y expectativas de
revisión.

### Global: para todos tus repositorios

Ruta habitual:

```text
~/.codex/AGENTS.md
```

Ejemplo:

```markdown
# Preferencias personales

- Responde en español.
- No hagas commit ni push sin pedírtelo explícitamente.
- Antes de agregar una dependencia de producción, explica por qué es necesaria.
```

Úsalo para preferencias realmente personales y estables. No pongas reglas de un
framework o lenguaje específico si no aplican a todos tus repositorios.

### Proyecto: para todo el equipo

Ruta:

```text
<repo>/AGENTS.md
```

Se versiona con el proyecto. En stark-codex es la constitución: define principios,
pipeline y gates.

### Carpeta: para una parte del repositorio

Puedes colocar otro `AGENTS.md` dentro de una carpeta. Las instrucciones más
cercanas al archivo de trabajo tienen prioridad sobre las generales. Esto sirve, por
ejemplo, para que `frontend/` use comandos distintos de `backend/`.

`AGENTS.override.md` reemplaza el archivo normal en su mismo nivel. Úsalo con
moderación; demasiadas capas vuelven difícil saber qué regla está activa.

### Qué no poner

- secretos, tokens o credenciales;
- decisiones temporales de una sola tarea;
- documentación extensa que podría enlazarse;
- instrucciones contradictorias sin explicar precedencia.

Documentación oficial: [AGENTS.md](https://developers.openai.com/codex/guides/agents-md).

## 2. Configuración global y de proyecto

### Qué es

`config.toml` controla cómo opera Codex: modelo por defecto, razonamiento, sandbox
(zona aislada), aprobaciones, MCP y otras capacidades del cliente.

Rutas principales:

```text
~/.codex/config.toml       # tus defaults personales
<repo>/.codex/config.toml  # ajustes del proyecto confiable
```

La configuración del proyecto solo se carga cuando confías en el repositorio. Los
flags de CLI pueden sobrescribirla para una ejecución concreta.

Ejemplo global conservador:

```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
model_reasoning_effort = "medium"
```

En cristiano:

- `approval_policy`: cuándo Codex debe detenerse para pedir permiso técnico;
- `sandbox_mode`: qué archivos, red y comandos puede alcanzar;
- `model_reasoning_effort`: cuánto razonamiento dedicar por defecto.

Estos permisos no aprueban requirements, design o tasks. Los gates de STARK son
revisiones de contenido, no permisos del sistema operativo.

Documentación oficial: [configuración básica](https://developers.openai.com/codex/config-basic).

## 3. Skills

### Qué son

Un skill es un workflow, es decir, una receta de trabajo reutilizable. Su
`description` le dice a Codex cuándo debe activarlo; `SKILL.md` explica el
procedimiento; `references/`, `scripts/` y `assets/`
aportan detalle solo cuando hace falta.

Puedes invocarlo explícitamente:

```text
$stark-requirements
```

O describir el objetivo:

```text
Levanta los requirements del feature de exportación.
```

### Dónde viven

La documentación actual de Codex usa estas rutas para crear skills:

```text
<repo>/.agents/skills/   # compartidos por el repositorio
~/.agents/skills/        # personales, disponibles en todos tus repos
/etc/codex/skills/       # administrados en una máquina o contenedor
```

Esta versión de stark-codex conserva sus skills en `.codex/skills/`, ruta que la
versión objetivo de Codex descubre. Como las rutas han evolucionado entre versiones,
la prueba correcta no es asumir: abre `/skills` y confirma que aparecen
los skills `stark-*`. `bash scripts/check-framework.sh` valida los archivos del
template, pero `/skills` valida el descubrimiento real de tu instalación.

Para un skill personal nuevo, sigue la ruta oficial de tu versión y usa
`$skill-creator`. Para instalar uno existente, usa `$skill-installer`.

Documentación oficial: [skills](https://developers.openai.com/codex/skills).

## 4. MCP

### Qué es

MCP (Model Context Protocol) conecta Codex con herramientas y datos que no viven en
el repositorio: GitHub,
Figma, documentación actual, observabilidad o servicios internos. Un servidor MCP
expone acciones concretas; Codex decide cuándo llamarlas y respeta sus permisos.

Ejemplos útiles:

- consultar documentación oficial sin depender de memoria del modelo;
- leer issues o pull requests de GitHub;
- inspeccionar diseños de Figma;
- consultar errores de Sentry;
- manejar un navegador mediante Playwright.

### Comandos básicos

Estos sí son comandos de terminal:

```bash
codex mcp list
codex mcp --help
codex mcp login <nombre>
```

Dentro de Codex, `/mcp` muestra los servidores activos.

Para agregar el servidor oficial de documentación de OpenAI:

```bash
codex mcp add openaiDeveloperDocs --url https://developers.openai.com/mcp
```

Reinicia Codex después de agregar un servidor para que la sesión lo descubra.

### Global o por proyecto

Los servidores pueden declararse en `~/.codex/config.toml` para todos tus repos o
en `.codex/config.toml` para un proyecto confiable. Prefiere proyecto cuando la
integración solo tiene sentido allí.

No escribas tokens directamente en el TOML versionado. Usa variables de entorno,
OAuth o un gestor de secretos y limita las herramientas habilitadas cuando sea
posible.

Documentación oficial: [MCP](https://developers.openai.com/codex/mcp).

## 5. Plugins

Un plugin es un paquete distribuible. Puede agrupar skills, configuración MCP,
hooks, assets y otras piezas. No hace falta crear uno para probar un workflow local.

Usa esta escalera:

```text
instrucción puntual -> AGENTS.md -> skill local -> plugin compartido
```

Convierte algo en plugin cuando ya funciona, necesita instalarse como una unidad o
se compartirá entre equipos. Para crearlo, usa `$plugin-creator`.

Documentación oficial: [plugins](https://learn.chatgpt.com/docs/build-plugins).

## 6. Subagentes

Codex puede delegar trabajo independiente a subagentes y reunir sus resultados. Son
útiles para exploración, análisis de logs, revisión o clasificación paralela.

Ejemplo escrito en Codex:

```text
Analiza el repositorio con tres subagentes: uno para seguridad, otro para tests y
otro para mantenibilidad. Espera a los tres y consolida los hallazgos.
```

Úsalos cuando las partes sean independientes y principalmente de lectura. Evita que
varios subagentes editen la misma zona: aumenta conflictos y coordinación.

stark-codex no los necesita para representar sus fases. En `stark-build` se mantiene
una unidad aprobada y un responsable de edición; los subagentes pueden ayudar a leer
o verificar, pero no amplían el alcance de la tarea.

Documentación oficial: [subagentes](https://learn.chatgpt.com/docs/agent-configuration/subagents).

## 7. Hooks

Los hooks ejecutan controles alrededor del ciclo de herramientas de Codex. Sirven
para cumplimiento automático: bloquear comandos, registrar acciones o exigir una
verificación antes/después de ciertas operaciones.

Son una herramienta avanzada. Una regla comprensible empieza en `AGENTS.md`; un
hook se justifica cuando depender de que el modelo recuerde la regla no es suficiente
y el control puede expresarse como una comprobación exacta.

Ejemplos razonables:

- impedir modificaciones en rutas protegidas;
- registrar comandos con efectos externos;
- ejecutar una política corporativa antes de una acción sensible.

No uses hooks para reemplazar los gates humanos de STARK: aprobar una spec requiere
juicio, no solo una condición técnica.

Documentación oficial: [hooks](https://learn.chatgpt.com/docs/hooks).

## 8. Herramientas incorporadas

Según la superficie y permisos disponibles, Codex puede leer archivos, buscar texto,
ejecutar shell, aplicar parches, consultar web, inspeccionar imágenes, controlar un
navegador o usar conectores. Normalmente no necesitas memorizar el nombre interno de
la herramienta: pide el resultado y deja que Codex elija.

```text
Busca dónde se valida el permiso de administrador y cita los archivos.
```

```text
Ejecuta los tests del módulo afectado y corrige solo la falla relacionada.
```

```text
Consulta la documentación oficial actual antes de decidir esta configuración.
```

Menciona una herramienta concreta cuando importe el método: “usa Playwright y toma
capturas” o “consulta el MCP de GitHub, no hagas web scraping”.

## Configuración mínima recomendada para STARK

1. Guarda preferencias personales pequeñas en `~/.codex/AGENTS.md`.
2. Conserva reglas de equipo y metodología en el `AGENTS.md` del proyecto.
3. Mantén `.codex/config.toml` conservador y sin secretos.
4. Confirma los skills con `/skills`.
5. Añade MCP solo cuando necesites datos o acciones externas.
6. Deja plugins, hooks y subagentes para necesidades concretas.

Más herramientas no hacen mejor al framework. La combinación correcta es la mínima
que vuelve el comportamiento claro, repetible y verificable.
