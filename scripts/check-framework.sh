#!/usr/bin/env bash

set -u

ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
failures=0

fail() {
  printf 'ERROR: %s\n' "$1" >&2
  failures=$((failures + 1))
}

require_file() {
  [ -f "$ROOT/$1" ] || fail "missing $1"
}

for path in AGENTS.md .codex/config.toml README.md \
  docs/documentacion/README.md docs/documentacion/QUICKSTART.md \
  docs/documentacion/HERRAMIENTAS_CODEX.md \
  docs/documentacion/ARQUITECTURA_CODEX.md \
  docs/documentacion/REFERENCIA.md docs/documentacion/PRINCIPIOS.md \
  docs/documentacion/SEGURIDAD.md; do
  require_file "$path"
done

for skill_dir in "$ROOT"/.codex/skills/*; do
  [ -d "$skill_dir" ] || continue
  skill=$(basename "$skill_dir")
  skill_md="$skill_dir/SKILL.md"
  agent_yaml="$skill_dir/agents/openai.yaml"

  [ -f "$skill_md" ] || { fail "$skill has no SKILL.md"; continue; }
  [ -f "$agent_yaml" ] || fail "$skill has no agents/openai.yaml"

  grep -q '^name: ' "$skill_md" || fail "$skill SKILL.md has no name"
  grep -q '^description:' "$skill_md" || fail "$skill SKILL.md has no description"
  grep -q 'default_prompt:.*\$'"$skill" "$agent_yaml" 2>/dev/null || \
    fail "$skill default_prompt does not mention \$$skill"
done

for template in requirements.md requirements-mantenimiento.md design.md \
  design-delta.md tasks.md tasks-riesgo.md; do
  path="$ROOT/templates/$template"
  require_file "templates/$template"
  [ -f "$path" ] || continue
  grep -q '^status: draft$' "$path" || fail "$template has no draft status"
  grep -q '^approved_at: null$' "$path" || fail "$template has no approval metadata"
done

for template in requirements.md requirements-mantenimiento.md design.md design-delta.md; do
  grep -q 'Security Scope' "$ROOT/templates/$template" || \
    fail "$template has no Security Scope"
done

if [ "$failures" -ne 0 ]; then
  printf '\nFramework check failed with %s error(s).\n' "$failures" >&2
  exit 1
fi

skill_count=$(find "$ROOT/.codex/skills" -mindepth 1 -maxdepth 1 -type d | wc -l)
printf 'stark-codex OK: %s skills, native metadata, gates and templates validated.\n' "$skill_count"
