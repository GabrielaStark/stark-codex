# Fase de Prototipo Visual

> Guia de decisiones para usar `prototipador-visual` y el skill `sdd-prototype`.
> Esta fase sirve para validar con cliente antes de hacer diseno tecnico o codigo real.

---

## 1. Para que existe

`requirements.md` es texto. Muchas veces el cliente lo aprueba, pero cuando ve una pantalla dice: "no, asi no era".

El prototipo visual resuelve esa brecha:

- Convierte requirements aprobados en una maqueta clickable.
- Permite mostrar una URL real al cliente.
- Detecta requisitos faltantes antes de llegar a `design.md`.
- Mantiene el codigo de produccion limpio, porque el prototipo es throwaway.

No es codigo final. No decide stack. No guarda datos. No reemplaza `requirements.md`.

---

## 2. Donde vive

La ruta depende del tipo de trabajo:

| Caso | Requirements aprobado | Carpeta del prototipo |
|---|---|---|
| Sistema nuevo | `docs/requirements.md` | `docs/prototype/` |
| Reescritura legacy | `docs/requirements.md` + `docs/modernization.md` opcional | `docs/prototype/` |
| Mantenimiento de feature | `docs/features/<feature>/requirements.md` | `docs/features/<feature>/prototype/` |

Regla simple: el prototipo siempre vive cerca del `requirements.md` que esta validando.

---

## 3. Posicion en el pipeline

### Sistema nuevo

```text
inputs/
  -> analista-entrevistas
  -> docs/requirements.md
  -> gate humano
  -> prototipador-visual opcional
  -> docs/prototype/
  -> gate cliente
  -> disenador-arquitecto
  -> descompositor-tareas
  -> ejecutor-tarea-sdd
```

### Legacy que se va a modernizar

```text
analysis/ + codigo legacy
  -> arqueologo-codigo
  -> docs/requirements.md
  -> curador-modernizacion-legacy
  -> docs/modernization.md
  -> docs/requirements.md actualizado
  -> gate humano
  -> prototipador-visual opcional
  -> docs/prototype/
  -> gate cliente
  -> disenador-arquitecto
  -> descompositor-tareas
  -> ejecutor-tarea-sdd
```

### Mantenimiento

```text
docs/features/<feature>/intent.md + codigo existente
  -> analista-feature-mantenimiento
  -> docs/features/<feature>/requirements.md
  -> gate humano
  -> prototipador-visual opcional
  -> docs/features/<feature>/prototype/
  -> gate cliente
  -> disenador-delta-mantenimiento
  -> descompositor-riesgo-mantenimiento
  -> ejecutor-tarea-sdd
```

---

## 4. Que genera

```text
<prototype-root>/
├── index.html
├── pantallas/
├── assets/
├── context/
├── server.js
├── package.json
├── DEPLOY.md
├── validation-log-v1.md
└── validation-log-v2.md
```

`<prototype-root>` puede ser:

- `docs/prototype/`
- `docs/features/<feature>/prototype/`

`context/` es entrada opcional para branding:

```text
context/
├── branding.md
├── logos/
└── referencias/
```

Si no hay branding, el perfil usa placeholders genericos. No se bloquea.

---

## 5. Reglas no negociables

- Debe tener banner visible: `MOCKUP NO FUNCIONAL`.
- Debe usar datos falsos, no datos reales de cliente.
- Debe ser HTML estatico con Tailwind CDN y JS simple.
- Puede usar `server.js` solo para servir estatico y basic auth.
- No debe crear backend real.
- No debe decidir el stack del sistema final.
- No debe hacer `git add`, `git commit`, `git push`, deploy ni tocar ramas sin instruccion explicita del humano.
- No debe absorber cambios estructurales en HTML.

---

## 6. Como se itera

1. El perfil genera v1 del prototipo.
2. El humano lo despliega o lo abre localmente.
3. El humano se lo muestra al cliente.
4. El cliente da feedback.
5. El humano transcribe feedback en `validation-log-v1.md`.
6. El humano invoca de nuevo al `prototipador-visual`.
7. El perfil genera v2.
8. Se repite hasta que el cliente apruebe.

El ultimo log debe marcar algo como:

```text
Status: APROBADO por cliente el YYYY-MM-DD
```

Sin aprobacion explicita, no pases a `design.md`.

---

## 7. Cambios cosmeticos vs estructurales

El prototipador puede resolver cambios cosmeticos:

- Cambiar color.
- Mover una seccion.
- Cambiar copy.
- Agregar un estado visual.
- Reordenar una pantalla sin cambiar el negocio.

Debe detenerse ante cambios estructurales:

- Actor nuevo.
- Entidad nueva.
- Flujo completo nuevo.
- Integracion externa nueva.
- Regla de negocio nueva.
- Requisito no funcional duro nuevo.

Cuando detecta cambio estructural, vuelve al perfil correcto:

| Caso | Perfil de retorno |
|---|---|
| Sistema nuevo | `analista-entrevistas` |
| Legacy modernizado | `curador-modernizacion-legacy` |
| Mantenimiento | `analista-feature-mantenimiento` |

Despues de actualizar y aprobar requirements, se vuelve al prototipo.

---

## 8. Despliegue

El perfil genera `DEPLOY.md` con instrucciones. La plataforma puede ser:

- Railway
- Netlify
- Vercel
- Cloudflare Pages
- GitHub Pages solo si no hay informacion sensible
- Manual/local

Para proyectos con informacion sensible, usa una opcion con password o basic auth.

El humano controla el despliegue. El perfil solo prepara archivos e instrucciones.

---

## 9. Checklist antes de mostrarlo

- [ ] Existe banner `MOCKUP NO FUNCIONAL` en todas las pantallas.
- [ ] Los datos son falsos y obvios.
- [ ] `DEPLOY.md` no contiene credenciales reales.
- [ ] Las interacciones navegan o simulan, pero no guardan.
- [ ] El prototipo valida requirements aprobados.
- [ ] Si hubo cambios estructurales, ya volvieron al perfil correcto.
- [ ] El cliente entiende que esto no es codigo final.

---

## 10. Anti-patrones

- Usar el prototipo como codigo de produccion.
- Copiar el HTML al sistema final.
- Dejar que el cliente apruebe pantallas mientras `requirements.md` queda desactualizado.
- Iterar 5 veces con cambios estructurales sin volver a requirements.
- Subir prototipos con datos sensibles a una URL publica.
- Dejar que el prototipo decida React, Vue, Svelte, Next, Laravel, Django o cualquier stack real.

---

## Frase para explicarselo al cliente

```text
Esto es una maqueta clickable para validar flujo, contenido y pantallas.
No guarda datos, no es el sistema final y no define la tecnologia final.
Si algo no cuadra, este es el mejor momento para corregirlo.
```
