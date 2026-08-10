# Seguridad en stark-codex

Seguridad por diseño significa: construir lo mínimo, pero sin dejar huecos obvios. No es una fase separada ni una auditoría pesada; es un checklist pequeño que Codex aplica en cada artefacto cuando el proyecto toca datos, usuarios, permisos, archivos, pagos, integraciones o red.

## Regla central

Si una funcionalidad recibe entrada externa, muestra datos, persiste información o ejecuta acciones por un usuario, debe responder estas preguntas:

1. ¿Quién puede hacerlo?
2. ¿Qué datos puede ver o modificar?
3. ¿Qué entrada se valida y dónde?
4. ¿Qué pasa si falla?
5. ¿Qué se registra sin exponer secretos?
6. ¿Qué comportamiento existente no se debe romper?

## Requirements

Todo requirements incluye `## Security Scope`. La seccion no se omite: enumera la
superficie sensible o declara con precision por que no aplica.

Agregar criterios EARS cuando aplique:

- Autenticación: quién debe iniciar sesión.
- Autorización: qué roles/permisos pueden ejecutar la acción.
- Validación: entradas requeridas, tipos, límites y errores tipados.
- Privacidad: datos sensibles que no deben mostrarse.
- Auditoría: eventos que deben registrarse.
- Abuso: límites básicos contra duplicados, spam, reintentos o acciones peligrosas.

No escribir arquitectura aquí. Solo comportamiento observable.

## Prototipo

El prototipo no debe:

- usar datos reales;
- pedir credenciales reales;
- simular pagos reales sin una marca clara de mock;
- ocultar que es una maqueta no funcional;
- agregar permisos, actores o flujos que no existan en requirements.

Solo `public/` puede exponerse por URL. `context/`, validation logs y archivos de
deploy quedan fuera del document root. Si hay servidor, Basic Auth usa
`AUTH_USER`/`AUTH_PASS`; sin ambas variables no arranca y nunca hay credenciales por
defecto o versionadas.

Si la revisión visual descubre un permiso, dato sensible o flujo nuevo, volver a requirements.

## Design

Todo design incluye `### Security Scope` dentro de Error & Edge Case Strategy. La
seccion traduce el alcance del requirements a decisiones verificables.

Cuando aplique, decidir explícitamente:

- Autenticación y ciclo de sesión.
- Autorización por rol, dueño del recurso o permiso.
- Validación en servidor; validación cliente solo como ayuda.
- Manejo de errores tipados.
- Secretos en variables de entorno o gestor de secretos, nunca en código.
- Protección de datos sensibles en logs, UI, exports y errores.
- Políticas de subida/descarga de archivos.
- Reintentos, timeouts e idempotencia en integraciones externas.
- Migraciones y operaciones destructivas con respaldo o rollback.

Si no aplica, escribir una línea breve: `Security scope: no auth, no persisted user data, no external inputs beyond ...`.

## Tasks

Las tareas deben incluir seguridad como trabajo verificable, no como frase decorativa.

Ejemplos de criterios de hecho aceptables:

- `Criterio de hecho: requests sin sesión reciben 401 y requests sin permiso reciben 403.`
- `Criterio de hecho: payload inválido retorna FIELD_REQUIRED sin persistir datos.`
- `Criterio de hecho: el token no aparece en logs ni errores.`

## Build

Antes de marcar una tarea como completa, Codex verifica:

- entradas inválidas;
- usuario sin sesión;
- usuario sin permiso;
- caso feliz;
- error esperado;
- que no se imprimen secretos o datos sensibles;
- regresiones relevantes en mantenimiento.
- queries y comandos parametrizados, sin concatenar input;
- autorizacion en servidor para cada endpoint/accion nueva;
- ausencia de `catch` vacios;
- contraseñas con bcrypt/argon2, nunca reversibles ni en claro;
- auditoria de dependencias del stack y reporte de vulnerabilidades altas/criticas.

Si no puede verificar algo, no lo inventa: lo reporta.
