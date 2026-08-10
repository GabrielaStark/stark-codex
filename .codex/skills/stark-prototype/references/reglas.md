# stark-codex Prototype — Constitucion

Este skill gobierna la fase opcional de prototipo visual del framework.

## Proposito

Crear un mockup interactivo, desplegable y claramente no funcional para validar requisitos con cliente antes de pasar a `design.md`.

## Rutas soportadas

Modo construccion:

```text
requirements: docs/requirements.md
prototype:    docs/prototype/
```

Modo mantenimiento:

```text
requirements: docs/features/<feature>/requirements.md
prototype:    docs/features/<feature>/prototype/
```

## Estructura obligatoria

```text
<prototype_root>/
  public/                  # unico document root publicado
    index.html
    pantallas/
    assets/
  context/
    branding.md
    logos/
    referencias/
  validation-log-v1.md
  DEPLOY.md
  server.js       (solo si la plataforma lo requiere)
  package.json    (solo si la plataforma lo requiere)
```

Solo `public/` puede servirse por URL. `context/`, validation logs, `DEPLOY.md`,
`server.js` y `package.json` quedan fuera del document root. En hosting estatico se
publica exclusivamente `public/`.

## Banner obligatorio

Todas las pantallas deben mostrar un banner fijo, visible y no dismissible:

```text
MOCKUP NO FUNCIONAL - solo para validacion de requisitos. Ningun boton guarda datos reales.
```

## Datos falsos

- Nombres ficticios: "Cliente Demo", "Empresa Ejemplo", "Usuario Prueba".
- Emails: `usuario@ejemplo.com`.
- Telefonos: `555-000-0000`.
- Montos: valores redondos o claramente demo.
- Nada de datos reales del cliente salvo logos/branding entregados explicitamente para el prototipo.

## Stack permitido

- HTML.
- Tailwind por CDN.
- JavaScript vanilla o Alpine.js por CDN.
- Iconos por CDN o SVG simple.

Prohibido:

- React, Vue, Svelte, Next, Angular.
- Build step.
- Backend real.
- Persistencia real.
- Llamadas a APIs reales.

## Interactividad permitida

- Navegar entre pantallas.
- Abrir/cerrar modales.
- Expandir secciones.
- Validacion visual simple.
- Cambiar estados visuales con datos fijos.

No permitido:

- Calculos reales.
- Guardar informacion.
- Autenticacion de aplicacion real. Basic Auth de acceso al mockup si esta permitida.
- Consumir servicios externos.

## Servidor y acceso

Si la plataforma requiere servidor, este sirve solo `public/`, no expone APIs ni
logica y toma Basic Auth de `AUTH_USER` / `AUTH_PASS`. Sin ambas variables no
arranca; `PROTO_LOCAL=1` solo permite omitir auth en ejecucion local. Nunca uses
credenciales por defecto ni las escribas en `DEPLOY.md`.

## validation-log-vN.md

Cada iteracion debe tener su log:

```markdown
# Validation Log — Iteracion vN

**Fecha de presentacion al cliente**: YYYY-MM-DD
**URL desplegada**: <url>
**Status**: PENDIENTE | EN_REVISION | APROBADO | REQUIERE_NUEVA_ITERACION
**Aprobado por**: null | <nombre>
**Aprobado en**: null | <fecha-hora ISO 8601>

## Feedback del cliente

### Cambios cosmeticos
- [ ] ...

### Cambios estructurales
- [ ] ...

### Preguntas sin resolver
- [ ] ...

## Decision

[ ] Aprobado para pasar a design
[ ] Iterar a vN+1
[ ] Volver a requirements
```

El log nace con aprobacion nula. Tras una frase explicita del humano, Codex cambia
el log mas reciente a `Status: APROBADO`, marca la decision y registra quien/cuando.
No infiere este estado por feedback positivo o por la existencia del prototipo.

## Valvula de retorno

Un cambio estructural NO se resuelve en HTML. Se regresa a requirements:

- Construccion greenfield: `stark-requirements`.
- Construccion basada en legacy: `stark-requirements`.
- Mantenimiento: `stark-requirements`.

## DEPLOY.md

Debe incluir:

- Plataforma elegida.
- Setup inicial.
- Redeploy.
- Variables de entorno si aplica.
- Advertencia de no commitear credenciales.

Plataformas comunes:

- Railway.
- Netlify.
- Vercel.
- Cloudflare Pages.
- GitHub Pages solo si no hay informacion sensible.
- Manual.

## Checklist

- [ ] El prototipo esta en la ruta correcta segun el modo.
- [ ] Existe `public/index.html` y solo `public/` se sirve o publica.
- [ ] Existe `context/`.
- [ ] Existe `DEPLOY.md`.
- [ ] Existe `validation-log-vN.md`.
- [ ] El validation log tiene Status, Aprobado por y Aprobado en.
- [ ] Todas las pantallas tienen banner.
- [ ] Todos los datos visibles son falsos.
- [ ] No hay llamadas a APIs reales.
- [ ] No hay persistencia real.
- [ ] No se introdujo framework con build.
- [ ] Si hay servidor, usa Basic Auth por env vars sin valores hardcodeados.
- [ ] Cambios estructurales fueron enviados a la valvula correcta.
