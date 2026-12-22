#!/usr/bin/env bash
# Instala dependencias e compila o nucleo do Understand-Anything (Node >= 22, pnpm >= 10).
# Rodar uma vez em cada maquina ou container novo, antes de usar a skill "understand".
set -euo pipefail
plugin="$(cd "$(dirname "$0")/../vendor/understand-anything/understand-anything-plugin" && pwd)"
pnpm --dir "$plugin" install --frozen-lockfile
pnpm --dir "$plugin" --filter @understand-anything/core build
node "$plugin/scripts/check-core-build.mjs"
