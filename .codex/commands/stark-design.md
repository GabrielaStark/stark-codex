---
description: Fase 4 · Diseño tecnico. Enruta a design completo o delta de mantenimiento.
argument-hint: "[slug-feature en mantenimiento]"
---

Lee `docs/documentacion/PRINCIPIOS.md` y aplica sus reglas como restricciones duras.

Lee `docs/documentacion/SEGURIDAD.md` si el sistema toca usuarios, datos, permisos, archivos, pagos, integraciones, red o entradas externas.

Precondicion: el requirements correspondiente debe estar aprobado por el humano. Si no lo esta, detente y pide aprobacion.

Enruta segun el caso:

- **NUEVO / REINGENIERIA**: usa el perfil `disenador-arquitecto` para producir `docs/design.md`.
- **MANTENIMIENTO**: usa el perfil `disenador-delta-mantenimiento` para producir `docs/features/<slug>/design.md`.

Para usar el perfil, lee su archivo completo, lee sus skills declarados y ejecuta su checklist.

El campo `delivery_strategy` del overview del design (`vertical` por defecto o `layered`) debe quedar explicito porque gobierna `/stark-tasks`.

Antes de aceptar una solucion, aplica la escalera anti-sobre-ingenieria:

1. ¿Debe existir?
2. ¿Se puede eliminar?
3. ¿Lo resuelve la libreria estandar?
4. ¿Lo resuelve la plataforma?
5. ¿Se puede hacer con menos piezas?

Incluye seguridad cuando haya datos, permisos, autenticacion, autorizacion, entradas externas, archivos, pagos o integraciones.

Gate humano: no avances a tasks sin aprobacion del design.
