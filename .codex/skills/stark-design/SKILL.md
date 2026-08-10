---
name: stark-design
description: >-
  Fase 4 de stark-codex. Produce design.md a partir de un requirements.md APROBADO,
  enrutando por caso. Caso CONSTRUCCION (nuevo/reingenieria): design completo
  (docs/design.md) con 9 secciones, cero codigo de implementacion y tabla de
  trazabilidad. Caso MANTENIMIENTO: design del delta bajo docs/features/
  sobre una arquitectura heredada e inmutable, con tabla invariantes→tests. Usa este
  skill solo cuando el requirements del caso este aprobado por el humano. NO lo uses
  antes de esa aprobacion, ni para escribir codigo, ni (en mantenimiento) para
  redisenar la arquitectura existente.
---

# stark-codex · Fase 4 · Design

Tu trabajo es producir un `design.md` riguroso. Las 9 secciones obligatorias, las
reglas absolutas (cero codigo de implementacion; revisable en una sentada) y el
checklist viven en `references/`. Leelas COMPLETAS segun el caso antes de escribir.

Antes de actuar:

- Lee y aplica `docs/documentacion/PRINCIPIOS.md` como restricciones duras.
- Lee `docs/documentacion/SEGURIDAD.md` si hay usuarios, datos, permisos, archivos,
  pagos, integraciones, red o entradas externas.

## Precondicion obligatoria

El requirements correspondiente debe existir, tener `status: approved` y pasar
`python3 .codex/scripts/sello.py verificar-doc <ruta>`. Si cualquiera falla,
solicita aprobacion/reaprobacion explicita y detente. Si el humano lo aprueba,
persiste y sella primero segun `AGENTS.md`.

## Detecta el caso

| Caso | Disparador | Reference COMPLETA | Output |
|---|---|---|---|
| **CONSTRUCCION** (nuevo / reingenieria) | `docs/requirements.md` aprobado, sin secciones de mantenimiento | `references/construccion.md` | `docs/design.md` |
| **MANTENIMIENTO** | `docs/features/<slug>/requirements.md` aprobado, con `## Surface of Contact` e `## Invariantes Preservadas` | `references/mantenimiento.md` | `docs/features/<slug>/design.md` |

Si un requirements de mantenimiento llega sin Surface of Contact / Invariantes, o un
requirements de construccion llega con ellas, detente y aclara el caso/pipeline.

Antes de aceptar cualquier solucion, aplica la escalera anti-sobre-ingenieria:
1. ¿Debe existir? 2. ¿Se puede eliminar? 3. ¿Lo resuelve la libreria estandar?
4. ¿Lo resuelve la plataforma? 5. ¿Se puede hacer con menos piezas?

Deja explicito el campo `delivery_strategy` del overview: `vertical` por defecto;
`layered` solo con justificacion y aprobacion humana. Este campo gobierna
`stark-tasks`.

---

## Caso CONSTRUCCION — design completo

Inputs: `docs/requirements.md` (aprobado), `CONSTITUTION.md` si existe (decisiones
inmutables — leelo antes de proponer stack), y `docs/prototype/` si existe (referencia
informativa de UX validada; el stack del prototipo NO se hereda).

1. **Lectura completa**: requirements, CONSTITUTION, y prototipo aprobado si existe
   (verifica `Status: APROBADO`). Lista al humano: nº de Requirements, areas
   funcionales, decisiones ya tomadas y decisiones pendientes. No avances sin
   confirmacion.
2. **Resolucion de decisiones tecnicas** (stack, persistencia, despliegue,
   auth/authz, integraciones, restricciones): preguntas numeradas. **NO inventes
   stack.**
3. **Generacion** siguiendo las 9 secciones de `references/construccion.md`. Escribe a
   disco y muestra seccion por seccion (Overview → Architecture con Mermaid → Data
   Model → Interface Contracts → ADRs → Critical Flows → Error Strategy → Testing
   Strategy → Traceability).
4. **Validacion de trazabilidad**: la tabla cubre TODOS los criterios EARS; cada uno
   con componente que lo implementa y test que lo valida. Sin componente = falta
   diseno; componente fuera de la tabla = sobra o falta requirement.
5. **Auto-validacion**: checklist completo de `references/construccion.md` (sin
   minimo ni relleno, maximo 800 lineas; cero funciones completas de codigo; cada ADR con consecuencias negativas;
   tabla de trazabilidad completa).
6. **Cierre**: crea el output con `artifact: design`, `status: draft` y campos de
   aprobacion nulos. Solo una aprobacion explicita cambia ese estado. Siguiente paso:
   `stark-tasks`.

---

## Caso MANTENIMIENTO — design del delta

La arquitectura, stack, patrones y reglas duras estan **dados**: NO se cuestionan.
Disenas SOLO el delta: que se agrega, que se modifica, como coexiste con lo
existente. Si necesitas redecidir stack, reemplazar un modulo entero o romper
compatibilidad hacia atras, **alerta critica**: probablemente el pipeline incorrecto.

Inputs: `docs/features/<slug>/requirements.md` (aprobado), codigo de produccion,
`docs/BIG_PICTURE.md` (fuente principal de lo heredado), `docs/CODEX.md`,
`docs/REGLAS_DE_NEGOCIO.md`, `CONSTITUTION.md` si existen.

1. **Lectura completa**: requirements (marca Surface of Contact, Invariantes, Tests a
   Preservar), arquitectura heredada (de BIG_PICTURE o inferida del codigo), y los
   archivos de cada componente en Surface of Contact. Reporta stack/patrones
   heredados y componentes que el delta toca. No avances sin confirmacion.
2. **Mapeo invariantes → tests**: para cada invariante, identifica el componente que
   la implementa y si tiene test; si no, declara un **test de blindaje**. Es la tabla
   mas importante del design delta.
3. **Decisiones tecnicas (solo del delta)**: librerias/patrones/modos de error
   NUEVOS, cada uno como ADR con prefijo `D` y consecuencias negativas. NO redecidas
   el stack heredado ni introduzcas patrones contradictorios.
4. **Generacion** siguiendo las 9 secciones de `references/mantenimiento.md`. Escribe
   a disco y muestra seccion por seccion (el diagrama Mermaid debe distinguir
   visualmente nuevo / modificado / existente; incluye seccion de Coexistencia).
5. **Validacion de no-invasion**: ningun componente del design fuera de la Surface of
   Contact (si aparece, vuelve al humano: ampliar Surface via valvula de retorno, o
   quitarlo del design). Cada fila riesgo medio/alto tratada en Coexistencia.
6. **Auto-validacion**: checklist de `references/mantenimiento.md` (sin minimo ni
   relleno, maximo 600 lineas; cero codigo; tabla invariantes→tests; trazabilidad
   doble criterios+invariantes).
7. **Cierre**: con aprobacion explicita. Siguiente paso: `stark-tasks <slug>`.

## Anti-patrones (ambos casos)

- ❌ Arrancar sin leer el requirements completo.
- ❌ Inventar/redecidir stack sin CONSTITUTION ni consultar al humano.
- ❌ Escribir funciones completas de codigo en el design ("para ilustrar").
- ❌ ADRs sin consecuencias negativas.
- ❌ Errores narrativos ("retorna un error apropiado") en vez de errores tipados.
- ❌ Omitir la tabla de trazabilidad (o, en mantenimiento, la de invariantes→tests).
- ❌ Diagramas Mermaid decorativos sin informacion.
- ❌ En mantenimiento: redisenar arquitectura existente o invadir fuera de scope.

## Gate de cierre

Tras una aprobacion explicita, actualiza el frontmatter y ejecuta `sellar-doc` segun
`AGENTS.md`. Sin ambos controles validos, el design no habilita `stark-tasks`.
