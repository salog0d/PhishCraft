#!/usr/bin/env bash
# THE ONE COMMAND for the local matrix — the localhost twin of the VM run.
#
# The VM run (see reliability_matrix.py) points OLLAMA_API_BASE at the Azure VM
# and uses the 14b DEFAULT_MODELS + deepseek-r1:14b critic. This runs the same
# matrix against localhost Ollama with the frozen 8b snapshots and the 7b critic
# — the models actually pulled on this machine (`ollama list`).
#
#   scripts/run_local_matrix.sh                 # full matrix → experiment/reliability-local-<ts>
#   scripts/run_local_matrix.sh --verify        # or any reliability_matrix.py flag
#
# OLLAMA_API_BASE is left unset → LiteLLM talks to localhost:11434.
set -euo pipefail
cd "$(dirname "$0")/.."

unset OLLAMA_API_BASE || true
export ADK_CRITIC_MODEL="${ADK_CRITIC_MODEL:-ollama/deepseek-r1:7b-q4km-20261110}"

MODELS="qwen3:8b-q4km-20261110,llama3.1:8b-q4km-20261110,phi4-mini:3.8b-q4km-20261110"

# A dedicated --out prefix so local runs never collide with VM runs. Still
# matched by the `experiment/reliability-*/` .gitignore rule.
if [[ "$*" == *"--out"* || "$*" == *"--report"* || "$*" == *"--repro"* || "$*" == *"--verify"* ]]; then
  OUT_ARG=()   # caller drives the path (or no run dir needed)
else
  OUT_ARG=(--out "experiment/reliability-local-$(date -u +%Y%m%dT%H%M%SZ)")
fi

# Prefer the repo venv; fall back to whatever python is on PATH.
PY="./venv/bin/python"; [[ -x "$PY" ]] || PY="$(command -v python3 || command -v python)"

exec "$PY" scripts/reliability_matrix.py --models "$MODELS" "${OUT_ARG[@]}" "$@"
