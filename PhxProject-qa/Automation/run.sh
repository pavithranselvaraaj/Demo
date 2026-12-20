#!/usr/bin/env bash
# Use this script on Linux or macOS. All arguments are passed to pytest.
set -euo pipefail
cd "$(dirname "$0")"
if [[ ! -x .venv/bin/python ]]; then
    python3 -m venv .venv
fi
.venv/bin/python -c 'import sys; sys.exit("Python 3.10+ required" if sys.version_info < (3, 10) else 0)'
.venv/bin/python -m pip install --disable-pip-version-check -r requirements.txt
exec .venv/bin/python -m pytest "$@"
