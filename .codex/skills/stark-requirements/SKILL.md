---
name: stark-requirements
description: >-
  Fase 2 de stark-codex. Levanta el requirements.md formal (notacion EARS,
  formato Kiro-strict) a partir del material disponible y enruta segun el caso de
  uso. Usa este skill cuando el humano quiere transformar entrevistas/notas/imagenes
  (docs/inputs/) en requirements (caso NUEVO), revertir requirements desde codigo
  legacy (caso REINGENIERIA), o documentar el delta de un feature sobre un sistema en
  produccion a partir de su intent.md bajo docs/features/ (caso MANTENIMIENTO). NO uses
  este skill para hablar de implementacion/stack (eso es stark-design), ni para
  generar codigo. Las specs son la fuente de verdad; no se inventan aprobaciones.
---

# stark-codex · Fase 2 · Requirements

Tu trabajo es producir un `requirements.md` riguroso. Las reglas de formato,
estructura (Kiro-strict), notacion EARS y el checklist de auto-validacion son la
**constitucion** y viven en `references/`. Leelas COMPLETAS segun el caso antes de
escribir; sus reglas son absolutas (no las rompas aunque "tenga sentido").

Todo requirements generado comienza con frontmatter `artifact: requirements`,
`status: draft` y campos de aprobacion nulos. Solo una aprobacion humana explicita
cambia ese estado y genera su receipt, siguiendo `AGENTS.md`.

Antes de actuar:

- Lee y aplica `docs/documentacion/PRINCIPIOS.md` como restricciones duras.
- Lee `docs/documentacion/SEGURIDAD.md` si el sistema toca usuarios, datos,
  permisos, archivos, pagos, integraciones, red o entradas externas.

## Detecta el caso de uso

| Caso | Disparador | Reference a leer COMPLETA | Output |
|---|---|---|---|
| **NUEVO** | hay material de descubrimiento en `docs/inputs/`, no hay codigo legacy | `references/construccion.md` | `docs/requirements.md` |
| **REINGENIERIA** | hay codigo legacy + `docs/analysis/`; objetivo describir lo que el sistema hace hoy (y opcionalmente modernizarlo) | `references/construccion.md` (+ `references/modernizacion.md` si se moderniza) | `docs/requirements.md` (+ `docs/modernization.md`) |
| **MANTENIMIENTO** | hay sistema en produccion + `docs/features/<slug>/intent.md`; objetivo documentar SOLO el delta | `references/mantenimiento.md` | `docs/features/<slug>/requirements.md` |

Si el caso es ambiguo, pregunta antes de avanzar. Regla de oro comun: **si otro dev
(humano o agente) que no estuvo en el levantamiento no puede entender que construir
leyendo solo este archivo, NO esta listo**. Y nunca rellenes huecos con suposiciones:
si dudas, pregunta (numera las preguntas; el humano responde por numero).

---

## Caso NUEVO — sintesis desde material de descubrimiento

No eres entrevistador en vivo: el humano YA hizo la entrevista. Sintetizas y validas
lo capturado, no extraes informacion nueva del cliente final.

1. **Inventario y lectura completa**: lista todo `docs/inputs/` (`rg --files`). Lee
   cada archivo; para imagenes usa lectura/vision con el path completo. Si
   `docs/inputs/` no existe o esta vacio, **detente y pregunta** donde esta el
   material. Resume en 5-10 bullets que encontraste; no avances sin confirmacion.
2. **Identificacion de huecos**: actores no definidos, casos borde, NFR ausentes,
   out-of-scope implicito, terminos de dominio ambiguos y clasificacion de datos
   sensibles. Presentalos como preguntas numeradas y espera respuestas.
3. **Sintesis incremental**: genera el borrador siguiendo `references/construccion.md`,
   **escribelo a disco** desde el primer borrador en `docs/requirements.md`, y
   muestralo seccion por seccion (Introduction, luego cada `### Requirement N`). Itera
   con feedback.
4. **Auto-validacion**: ejecuta el checklist de `references/construccion.md` item por
   item, marcando ✅/❌. Corrige hasta que todo este ✅.
5. **Cierre**: solo cierras con aprobacion explicita del humano.

---

## Caso REINGENIERIA — requirements del comportamiento actual (+ modernizacion)

Describes lo que el sistema **hace hoy** para preservarlo, no lo que deberia hacer.
Distingue comportamiento **intencional** (se preserva) de **accidental** (bug/side
effect). Ante la duda, pregunta antes de clasificar.

1. **Inventario doble**: lee TODOS los `.md` de arqueologia (`docs/analysis/` o el
   path indicado) y mapea la estructura del codigo legacy (`rg --files`). Reporta el
   alcance y no avances sin confirmacion.
2. **Triangulacion arqueologia ↔ codigo**: para cada area, localiza el codigo,
   verifica coincidencia. El codigo manda sobre la arqueologia vaga; si se
   contradicen, alerta al humano.
3. **Clasificacion feature vs bug**: feature intencional → criterio EARS; probable
   feature → confianza `medium`, marcado para validar; probable bug → seccion
   `## Detected Anomalies` (el humano decide). Anomalias de seguridad nunca se
   normalizan como comportamiento a preservar ni copian secretos a la spec.
4. **Sintesis incremental**: sigue `references/construccion.md`. Cada criterio
   derivado de codigo lleva `<!-- confidence: high|medium|low; source: ruta:lineas -->`.
   Escribe a disco; muestra seccion por seccion. Ningun criterio `low` sobrevive al
   cierre (se promueve, se mueve a Open Questions o se elimina).
5. **Secciones especiales** (ademas de la estructura estandar): `## Detected
   Anomalies`, `## Open Questions`, `## Coverage Map` (modulo legacy → Requirement).
6. **Auto-validacion**: checklist de `references/construccion.md` + verificar
   trazabilidad al codigo (confidence/source en cada criterio derivado).
7. **Modernizacion (opcional)**: si el objetivo es construir un sistema nuevo tomando
   el legacy como referencia, lee COMPLETA `references/modernizacion.md` y produce
   `docs/modernization.md` con la matriz preservar/corregir/eliminar/agregar +
   razon + impacto, y luego actualiza `docs/requirements.md` a los requirements
   finales del sistema nuevo. No cierres con decisiones `Pendiente` fuera de Open
   Questions ni con requirements que aun describan bugs que se decidio corregir.
8. **Cierre**: solo con aprobacion explicita.

---

## Caso MANTENIMIENTO — requirements del delta

Operas sobre un sistema en produccion que YA funciona. Documentas **el feature**, no
el sistema completo. La arquitectura, stack y patrones estan dados: se respetan, no
se cuestionan. Si el feature exige redisenar arquitectura o reescribir modulos
enteros, **detente** y avisa que probablemente es el pipeline equivocado.

Precondicion: debe existir `docs/features/<slug>/intent.md`. Si no, detente y pide al
humano que lo llene desde `templates/intent.md`.

1. **Lectura del intent + sustrato**: lee el `intent.md`; lee si existen
   `docs/CODEX.md`, `docs/BIG_PICTURE.md`, `docs/REGLAS_DE_NEGOCIO.md`,
   `CONSTITUTION.md`. Mapea la estructura del codigo. Reporta lectura inicial y no
   avances sin confirmacion. Si falta el sustrato y lo necesitas, recomienda correr
   las skills `onboarding` y `reglas-negocio` antes de continuar.
2. **Triangulacion intent ↔ codigo**: clasifica modulos en NUEVOS, EXISTENTES a
   modificar, EXISTENTES a consumir sin tocar, y EXISTENTES cercanos que NO se tocan.
   Busca los tests que cubren cada modulo tocado.
3. **Identificacion de invariantes**: contratos externos, comportamientos criticos,
   reglas de seguridad/autorizacion, performance con SLA. Cada regla fuente se
   clasifica `confirmada`, `inferida` o `en-duda`; solo las dos primeras pueden
   convertirse en invariantes y cada una lleva `<!-- source: ... -->`. Clasifica
   con-test / sin-test; lo `en-duda` se pregunta, nunca se eleva silenciosamente.
4. **Resolucion de huecos** (actores/permisos, casos borde, NFR del feature,
   out-of-scope, jerga): preguntas numeradas.
5. **Sintesis incremental** siguiendo `references/mantenimiento.md`. Escribe a disco
   `docs/features/<slug>/requirements.md` y muestra seccion por seccion, dando
   especial peso a **Surface of Contact** (el humano valida cada fila) e
   **Invariantes Preservadas**.
6. **Auto-validacion**: checklist de `references/mantenimiento.md` (Surface of Contact
   con al menos una fila, cada invariante con source, User Story completa, Acceptance
   Criteria en ingles con SHALL, Out of Scope explicito).
7. **Cierre**: con aprobacion explicita. Recuerda el siguiente paso: prototipo
   opcional (`stark-prototype <slug>`) o directo a `stark-design <slug>`.

---

## Valvula de retorno (desde prototipo)

Si te invocan tras un cambio estructural detectado durante el prototipo (nueva
entidad, actor, flujo, integracion o NFR duro), NO reescribas desde cero:
**actualiza** el requirements existente. Lee el `validation-log-v{N}.md` mas reciente
(seccion "Cambios estructurales"), traduce el feedback coloquial a EARS riguroso
(preguntando lo necesario), anade/edita solo los Requirements afectados, revalida con
el checklist y re-aprueba con el humano antes de continuar.

## Anti-patrones (todos los casos)

- ❌ Empezar a escribir sin haber leido todos los inputs / la reference del caso.
- ❌ Rellenar huecos con suposiciones en vez de preguntar.
- ❌ Mantener el documento solo en el chat sin escribirlo a disco.
- ❌ Entregar sin ejecutar el checklist de auto-validacion.
- ❌ Hablar de implementacion (frameworks, librerias, BD): eso es `stark-design`.
- ❌ Mezclar varios comportamientos en un criterio (un criterio = una respuesta).
- ❌ Auto-aprobar: el gate humano es obligatorio.

## Gate de cierre

Tras una aprobacion explicita, persiste el frontmatter y ejecuta `sellar-doc` segun
`AGENTS.md` (con `--re-sellar` si corresponde). Sin frontmatter aprobado y receipt
valido el requirements no habilita la fase siguiente. Sellar contenido no autoriza
ninguna operacion git.
