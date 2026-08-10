#!/usr/bin/env python3
"""Auto-verificación de stark-codex: Regression Shield del framework.

Valida estructura nativa de Codex, frontmatters, metadata, Markdown, enlaces,
nombres citados, ausencia de residuos Claude y sintaxis de scripts Python.

Uso: python3 scripts/verificar.py   →   exit 0 = verde.
"""

import ast
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Falta pyyaml: pip install -r requirements-dev.txt")
    sys.exit(2)


RAIZ = Path(__file__).resolve().parent.parent
ERRORES: list[str] = []
REQUERIDOS = {
    "AGENTS.md",
    ".codex/config.toml",
    ".codex/scripts/sello.py",
    "templates/CONSTITUTION.md",
    "docs/documentacion/PRINCIPIOS.md",
    "docs/documentacion/QUICKSTART.md",
    "docs/documentacion/REFERENCIA.md",
    "docs/documentacion/DECISIONES.md",
    "docs/documentacion/TROUBLESHOOTING.md",
}


def error(mensaje: str) -> None:
    ERRORES.append(mensaje)


def archivos_md() -> list[Path]:
    return [p for p in RAIZ.rglob("*.md") if ".git" not in p.parts]


def frontmatter(path: Path) -> dict | None:
    texto = path.read_text(encoding="utf-8")
    if not texto.startswith("---\n"):
        error(f"{path.relative_to(RAIZ)}: sin frontmatter YAML")
        return None
    partes = texto.split("---", 2)
    if len(partes) != 3:
        error(f"{path.relative_to(RAIZ)}: frontmatter sin cierre")
        return None
    try:
        datos = yaml.safe_load(partes[1])
    except yaml.YAMLError as exc:
        error(f"{path.relative_to(RAIZ)}: YAML inválido — {str(exc).splitlines()[0]}")
        return None
    if not isinstance(datos, dict):
        error(f"{path.relative_to(RAIZ)}: frontmatter no es un objeto")
        return None
    return datos


def verifica_estructura() -> None:
    for rel in sorted(REQUERIDOS):
        if not (RAIZ / rel).is_file():
            error(f"falta {rel}")

    skills = sorted((RAIZ / ".codex/skills").glob("*/SKILL.md"))
    if not skills:
        error("no hay skills en .codex/skills/")
        return

    for skill_md in skills:
        nombre = skill_md.parent.name
        datos = frontmatter(skill_md)
        if datos:
            if datos.get("name") != nombre:
                error(f"{skill_md.relative_to(RAIZ)}: name debe ser '{nombre}'")
            if not isinstance(datos.get("description"), str) or not datos["description"].strip():
                error(f"{skill_md.relative_to(RAIZ)}: description ausente")

        metadata = skill_md.parent / "agents/openai.yaml"
        if not metadata.is_file():
            error(f"{nombre}: falta agents/openai.yaml")
            continue
        try:
            interfaz = yaml.safe_load(metadata.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            error(f"{metadata.relative_to(RAIZ)}: YAML inválido — {str(exc).splitlines()[0]}")
            continue
        prompt = (interfaz or {}).get("interface", {}).get("default_prompt", "")
        if f"${nombre}" not in prompt:
            error(f"{metadata.relative_to(RAIZ)}: default_prompt no menciona ${nombre}")


def verifica_fences() -> None:
    for path in archivos_md():
        triples = cuadruples = 0
        for linea in path.read_text(encoding="utf-8").splitlines():
            if linea.startswith("````"):
                cuadruples += 1
            elif linea.startswith("```"):
                triples += 1
        if triples % 2 or cuadruples % 2:
            error(
                f"{path.relative_to(RAIZ)}: fences sin pareja "
                f"(```={triples}, ````={cuadruples})"
            )


def slug(titulo: str) -> str:
    limpio = re.sub(r"[^\w\s-]", "", titulo.strip().lower())
    return limpio.replace(" ", "-")


def anclas_de(path: Path) -> set[str]:
    anclas: set[str] = set()
    en_fence = False
    for linea in path.read_text(encoding="utf-8").splitlines():
        if linea.startswith("```"):
            en_fence = not en_fence
            continue
        match = re.match(r"#{1,6}\s+(.*)", linea)
        if match and not en_fence:
            anclas.add(slug(match.group(1)))
    return anclas


def verifica_links() -> None:
    for path in archivos_md():
        texto = path.read_text(encoding="utf-8")
        for match in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", texto):
            destino = match.group(1)
            if destino.startswith(("http://", "https://", "mailto:")):
                continue
            ruta, _, ancla = destino.partition("#")
            objetivo = (path.parent / ruta).resolve() if ruta else path
            if ruta and not objetivo.exists():
                error(f"{path.relative_to(RAIZ)}: link roto → {destino}")
                continue
            if ancla and objetivo.suffix == ".md" and ancla not in anclas_de(objetivo):
                error(f"{path.relative_to(RAIZ)}: ancla inexistente → {destino}")


def verifica_nombres() -> None:
    skills = {p.parent.name for p in (RAIZ / ".codex/skills").glob("*/SKILL.md")}
    permitidos = skills | {"stark-codex", "stark-lote"}
    patron = re.compile(r"\b(stark-[a-z][a-z-]+)")
    for path in archivos_md():
        for match in patron.finditer(path.read_text(encoding="utf-8")):
            token = match.group(1).rstrip("-")
            if token not in permitidos:
                error(f"{path.relative_to(RAIZ)}: nombre citado inexistente → '{token}'")


def verifica_residuos_claude() -> None:
    prohibidos = (
        "." + "claude/",
        "docs/" + "CLAUDE.md",
        "`/" + "stark-",
    )
    for path in [*archivos_md(), *RAIZ.rglob("*.py")]:
        if ".git" in path.parts:
            continue
        texto = path.read_text(encoding="utf-8")
        for residuo in prohibidos:
            if residuo in texto:
                error(f"{path.relative_to(RAIZ)}: residuo de Claude → {residuo}")


def verifica_scripts() -> None:
    scripts = list((RAIZ / ".codex/scripts").glob("*.py"))
    scripts += list((RAIZ / "scripts").glob("*.py"))
    for path in scripts:
        try:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as exc:
            error(
                f"{path.relative_to(RAIZ)}: no compila — "
                f"línea {exc.lineno}: {exc.msg}"
            )


def main() -> None:
    verifica_estructura()
    verifica_fences()
    verifica_links()
    verifica_nombres()
    verifica_residuos_claude()
    verifica_scripts()
    if ERRORES:
        print(f"❌ verificar.py: {len(ERRORES)} problema(s)")
        for problema in ERRORES:
            print(f"  - {problema}")
        sys.exit(1)
    print("✅ stark-codex verificado: estructura, metadata, docs y scripts en orden.")


if __name__ == "__main__":
    main()
