# Estrategia comercial — stark-codex

> Documento interno. NO forma parte del template.
> No se copia al instalar stark-codex en un repo de cliente.

Autora: Gabriela Carmona (@iamgabstark_)
Fecha de análisis: julio 2026

---

## 1. Diagnóstico honesto

### Qué es el activo hoy

| Dimensión | Estado real |
|---|---|
| Tamaño | ~33,000 palabras de markdown |
| Componentes | 8 skills + AGENTS.md + 10 templates + 7 docs |
| Licencia | MIT |
| Tracción | 1 estrella, 0 forks, 0 issues |
| Hermano mayor | `GabrielaStark/stark` (Claude Code), 4 estrellas |
| Código ejecutable | 1 script bash de validación |
| Usuarios conocidos | 0 fuera de la autora |

### El problema central

**Un framework de prompts con licencia MIT no se puede vender directamente.**

Tres razones, sin adorno:

1. **Costo de copia = cero.** El comprador puede forkear el repo gratis. No hay
   nada que licenciar, ningún binario, ningún servicio, ningún dato.
2. **Los competidores lo regalan.** GitHub Spec-Kit, AWS Kiro y las plantillas
   de Cursor cubren territorio parecido con marketing de plataforma detrás.
3. **Cero prueba social.** Nadie compra metodología de un repo con 1 estrella y
   ningún caso documentado. La metodología se compra por la reputación de quien
   la firma, no por el archivo.

### El error a evitar

Poner el repo en privado, ponerle precio y esperar ventas. Eso mata el único
activo que sí funciona (distribución gratuita) sin generar ingreso.

### Lo que sí vale

El framework no es el producto. Es **infraestructura de producción**: la razón
por la que puedes entregar software con menos retrabajo y cotizar precio fijo
sin morir. Eso se monetiza de forma indirecta, y hay tres caminos con demanda
verificable.

---

## 2. Los tres caminos

Ordenados por qué tan rápido producen dinero real.

### Camino A — Servicio de desarrollo a precio fijo (el más rápido)

**Ya lo estás haciendo.** Los repos `BASILIODENTAL`, `restaurantes`, `chureria`
y `mony` son trabajo de cliente. stark-codex no es lo que vendes ahí: es lo que
te permite cotizar precio fijo con riesgo bajo, porque el alcance queda
congelado en `requirements.md` antes de escribir código.

**Qué cambia en tu discurso de venta**

En vez de "te hago tu sistema", el pitch es:

> Antes de escribir una línea de código te entrego un documento donde está
> especificado exactamente qué va a hacer el sistema y qué no. Tú lo apruebas.
> El precio se congela ahí. Si después quieres algo que no está en ese
> documento, es un cambio cotizado aparte — y vas a saber exactamente cuál es,
> porque está por escrito.

Eso resuelve el miedo #1 del cliente PyME: *"me van a cobrar el doble a medio
camino"*. Y resuelve tu miedo #1: *scope creep* no cotizado.

**El prototipo es tu arma de cierre.** `stark-prototype` genera una maqueta
clickable no funcional. Enseñar una maqueta navegable en la segunda reunión —
antes de comprometer arquitectura — cierra ventas que un PDF no cierra.

**Rangos a validar** (mercado PyME MX, proyecto chico-mediano):

| Entregable | Rango a probar |
|---|---|
| Diagnóstico + requirements aprobados (fase 1 vendida sola) | $8,000 – $15,000 MXN |
| Prototipo clickable | $10,000 – $20,000 MXN |
| Proyecto completo precio fijo | $40,000 – $120,000 MXN |

Vender la fase 1 por separado es la jugada clave: baja la barrera de entrada,
te paga el trabajo de análisis que hoy probablemente regalas, y el cliente que
paga requirements ya casi siempre compra el proyecto.

---

### Camino B — "Instalación Spec-First" para equipos con legacy (el más defendible)

Aquí hay un producto real escondido en el repo y creo que no lo has visto:
los skills `onboarding` y `reglas-negocio`.

Esos dos skills generan, sobre un repo de producción ajeno:

- `docs/CODEX.md` — cómo se trabaja en ese repo
- `docs/BIG_PICTURE.md` — arquitectura real del sistema
- `docs/REGLAS_DE_NEGOCIO.md` — las reglas de negocio extraídas del código

**Eso es el entregable que se vende, no el framework.** Todo equipo con un
sistema heredado tiene el mismo dolor: el que lo escribió ya no está, nadie
sabe por qué el código hace lo que hace, y cada cambio da miedo. Documentar eso
a mano cuesta semanas de un senior. Tú lo haces en días.

**Oferta empaquetada — "Auditoría + Instalación Spec-First"**

Alcance de 1 a 2 semanas, precio fijo:

1. `onboarding` y `reglas-negocio` sobre el repo del cliente
2. `stark-audit` → reporte de deuda técnica y riesgos
3. Instalación del framework en su repo
4. El primer feature especificado de punta a punta (requirements → design → tasks)
5. Sesión de traspaso de 2 horas con su equipo

Entregables tangibles: 3 documentos de arquitectura + 1 reporte de auditoría +
1 spec de feature + framework instalado.

| Concepto | Rango a probar |
|---|---|
| Auditoría + instalación (1–2 semanas) | $35,000 – $80,000 MXN |
| Retainer de acompañamiento mensual | $15,000 – $30,000 MXN/mes |

**Por qué este camino es el más defendible:** el cliente no paga por markdown.
Paga por documentación de *su* sistema, que no existe en ningún otro lado y no
se puede forkear de GitHub.

---

### Camino C — El suite político (el de mayor ticket)

Tienes construido un sistema de inteligencia político-digital: RADAR, EMOCIONES,
TENSIONES, OPOSITOR, IMAGEN. Estudio + dashboard interactivo cada uno.

Ese es un producto vertical con compradores que **sí tienen presupuesto**:
campañas, partidos, gobiernos, consultores políticos. Un estudio de opositor o
un diagnóstico de humor social se cotiza en múltiplos de lo que se cotiza un
sitio web para una churrería.

**stark-codex es la fábrica que produce esos productos.** No vendas la fábrica.
Vende lo que sale de ella.

| Concepto | Rango a probar |
|---|---|
| Estudio individual (RADAR / OPOSITOR / EMOCIONES) | $40,000 – $150,000 MXN |
| Paquete de campaña (3–4 estudios + actualizaciones) | $200,000 – $600,000 MXN |
| Monitoreo con actualización mensual | $30,000 – $80,000 MXN/mes |

Este camino tiene el ciclo de venta más largo y depende de red de contactos
político-electoral, no de GitHub. Pero es donde está el dinero grande.

---

## 3. Recomendación

**Corre A y B en paralelo ahora. Trata C como la apuesta grande de fondo.**

Y sobre el repo: **déjalo MIT y público.** No es el producto — es el folleto.
El repo gratis hace tres cosas que un repo privado no puede:

1. Prueba tu criterio técnico sin que tengas que argumentarlo en una llamada
2. Te da algo que compartir en cada conversación técnica
3. Es un activo de reputación que se acumula solo

El framework abierto vende tu tiempo. Tu tiempo es el producto de precio alto.

---

## 4. Lo que falta para poder vender (los huecos reales)

Ninguno de los tres caminos funciona hoy, y no es por el framework. Es por esto:

| Hueco | Por qué mata la venta | Arreglo |
|---|---|---|
| **Cero pruebas** | No hay un solo caso con antes/después | Documenta 1 proyecto propio como caso de estudio |
| **README habla a convencidos** | Solo conecta con quien ya cree en spec-driven | Abrir con el dolor, no con el método |
| **No hay oferta** | Ningún precio, ningún alcance, ningún CTA | Una página con 2 ofertas y precio |
| **Cero distribución** | 5 estrellas entre los dos frameworks = nadie lo conoce | Publicar el proceso, no el repo |
| **Dos repos compitiendo** | `stark` y `stark-codex` diluyen la marca | Un README explica la relación entre ambos |
| **Sin demo en video** | Nadie clona un repo para evaluar metodología | 1 video de 5 min: idea → specs → prototipo |

El hueco más caro es el primero. **Un caso de estudio vale más que 10,000
palabras más de documentación.** Ya tienes los proyectos; falta escribirlos.

---

## 5. Plan de 90 días

### Días 1–30 — Prueba y oferta

- [ ] Escribir **1 caso de estudio** de un proyecto real ya entregado
      (`BASILIODENTAL` o `chureria`): problema, cómo lo especificaste, qué
      entregaste, cuánto tardaste, qué evitó el proceso
- [ ] Reescribir el README abriendo con el dolor del lector, no con el método
- [ ] Landing de una página con las dos ofertas de A y B, con precio visible
- [ ] Video de 5 minutos: idea → requirements → prototipo clickable
- [ ] Definir el alcance exacto y el precio de la "Auditoría Spec-First"

### Días 31–60 — Primeras ventas

- [ ] Vender la **fase 1 sola** (requirements + prototipo) a 2 prospectos nuevos
- [ ] Ofrecer la Auditoría Spec-First **gratis a 1 equipo** a cambio de
      testimonio y permiso de publicar el caso (este es el precio de entrada al
      camino B; vale la pena)
- [ ] Publicar 4 posts de proceso — no promoción del repo, sino el criterio:
      "por qué congelo el alcance antes de codear", "el prototipo que cerró la
      venta", "documentar un legacy en 3 días"
- [ ] Primeras 5 conversaciones del camino C con contactos político-electorales

### Días 61–90 — Repetir lo que funcionó

- [ ] Cerrar 1 Auditoría Spec-First pagada
- [ ] Convertir 1 proyecto en retainer mensual
- [ ] Segundo caso de estudio publicado
- [ ] Decidir con datos: ¿A, B o C recibe el 70% de tu tiempo en Q4?

---

## 6. Métricas que importan

No midas estrellas de GitHub. Miden vanidad, no negocio.

| Métrica | Meta a 90 días |
|---|---|
| Fases 1 vendidas por separado | 3 |
| Auditorías Spec-First pagadas | 1 |
| Casos de estudio publicados | 2 |
| Conversaciones de camino C iniciadas | 5 |
| Ingreso atribuible al proceso | Primer peso cobrado |

La única métrica de GitHub que vale algo es un **issue abierto por alguien que
no eres tú**. Eso significa que alguien lo está usando de verdad.

---

## 7. Resumen en cinco líneas

1. El framework no se vende. Es el folleto, y funciona mejor gratis.
2. Lo que se vende es tu tiempo con el framework detrás, a precio fijo.
3. El producto empaquetado más defendible es documentar sistemas legacy ajenos
   con `onboarding` + `reglas-negocio`.
4. El dinero grande está en el suite político, no en el framework de desarrollo.
5. Nada de esto se mueve sin un caso de estudio. Ese es el trabajo del lunes.
