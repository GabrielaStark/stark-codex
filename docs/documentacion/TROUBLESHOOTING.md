# Troubleshooting de stark-codex

## Codex no descubre un skill

1. Ejecuta `/skills` y confirma que aparecen los diez skills del framework.
2. Usa `$stark-<fase>` o describe el resultado esperado para dispararlo por
   `description`.
3. Ejecuta `python3 scripts/verificar.py` para detectar metadata o rutas rotas.

## Un artefacto aprobado no pasa a la fase siguiente

Comprueba los dos controles:

```bash
python3 .codex/scripts/sello.py verificar-doc <ruta>
```

Si el frontmatter sigue en `draft`, falta aprobación explícita. Si el receipt falta
o el hash cambió, vuelve a aprobar el contenido vigente y usa `sellar-doc
--re-sellar`. No edites el receipt a mano.

## El hook bloquea un push

El hook exige que cada commit de código enviado esté cubierto por un tag de lote y
que la evidencia viaje al mismo remoto. No borres ni muevas tags.

Revisa que el árbol esté limpio y que el tag anotado `stark-lote-<id>` cubra el
commit enviado. Crear el commit/tag o hacer push requiere autorización git
explícita. Si el lote cambió después de la revisión, debe validarse otra vez.

## El prototipo expone archivos internos

El document root debe ser `<prototype>/public/`. `context/`, validation logs,
`DEPLOY.md`, `server.js` y `package.json` no son públicos. En despliegue con servidor
configura `AUTH_USER` y `AUTH_PASS`; no agregues defaults al repo.

## Mantenimiento intenta rediseñar el sistema

Reduce el trabajo al delta y revisa Surface of Contact. Si exige cambiar stack,
romper contratos o reescribir módulos completos, detén mantenimiento y reclasifica
el caso con el humano.

## La verificación del framework falla

Instala dependencias de desarrollo y ejecuta ambos checks:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/verificar.py
python3 scripts/test_sello.py
```

Corrige la causa; no silencies rutas desconocidas, links rotos, residuos de Claude
o pruebas de seguridad.
