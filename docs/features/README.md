# docs/features/

Carpeta destino del pipeline de **mantenimiento** de stark-codex.

## Estructura

Una subcarpeta por feature, con slug en kebab-case:

```
docs/features/
├── README.md                      ← este archivo
├── exportar-reportes-pdf/         ← un feature
│   ├── intent.md                  ← input humano (descripción del feature)
│   ├── requirements.md            ← output: requirements del delta
│   ├── prototype/                 ← output opcional: mockup de validación
│   ├── design.md                  ← output: design del delta
│   └── tasks.md                   ← output: tasks por riesgo
└── notificaciones-push/           ← otro feature
    └── ...
```

## Cómo empezar un feature de mantenimiento

1. Crea la carpeta `docs/features/<slug-del-feature>/`.
2. Copia el template: `cp templates/intent.md docs/features/<slug>/intent.md`.
3. Edita el `intent.md` describiendo el feature.
4. Invoca el skill de requirements (Codex opera en modo mantenimiento al detectar el feature):
   ```
   $stark-requirements <slug>
   ```
   o describe la tarea: "levanta los requirements del feature `<slug>`".
5. Si el feature tiene UI, invoca `$stark-prototype <slug>` para generar `docs/features/<slug>/prototype/`.
6. Pasa por los gates humanos (requirements → prototype opcional → design → tasks) y ejecuta tarea por sesión.

Cada regla heredada usada como invariante conserva su procedencia:
`confirmada`, `inferida` o `en-duda`. Una regla `en-duda` debe resolverse con el
stakeholder; nunca entra silenciosamente al Regression Shield.

## Sustrato recomendado (en `docs/` raíz, no aquí)

Antes de empezar el primer feature de mantenimiento sobre un sistema, conviene generar:

- `docs/CODEX.md` — guía del repo (skill `onboarding`)
- `docs/BIG_PICTURE.md` — radiografía arquitectónica (skill `onboarding`)
- `docs/REGLAS_DE_NEGOCIO.md` — reglas de negocio (skill `reglas-negocio`)

Estos archivos viven en `docs/` raíz (no dentro de `features/`) porque aplican al sistema completo, no a un feature específico. Los skills del pipeline de mantenimiento los leen como sustrato si existen.

## Lectura recomendada

- [`docs/documentacion/QUICKSTART.md`](../documentacion/QUICKSTART.md) — paso a paso operativo.
- [`docs/documentacion/REFERENCIA.md`](../documentacion/REFERENCIA.md) — detalle del pipeline de mantenimiento.
