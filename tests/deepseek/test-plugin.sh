#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
python3 "$ROOT/tests/deepseek/test-plugin.py"
node --check "$ROOT/.deepseek-plugin/index.js"

echo "PASS: DeepSeek Harness bundle contract"
