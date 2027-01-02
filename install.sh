#!/bin/sh
# Installs UniqueChat on macOS and Linux, or updates it. Needs neither Node.js nor Python:
#   curl -fsSL https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/install.sh | sh
# It uses uv (https://docs.astral.sh/uv/), and gets uv first if it is missing.
set -eu

main() {
  PATH="$HOME/.local/bin:$PATH"
  export PATH
  if ! command -v uv > /dev/null 2>&1; then
    echo 'Getting uv...'
    curl -LsSf https://astral.sh/uv/install.sh | sh
    command -v uv > /dev/null 2>&1 || { echo 'uv could not be installed. See https://docs.astral.sh/uv/ for other ways.' >&2; exit 1; }
  fi
  echo 'Installing UniqueChat...'
  uv tool install --upgrade --python 3.13 uniquechat
  uv tool update-shell || true
  echo
  echo 'UniqueChat is installed. The command is: uniquechat'
  echo 'If that is not found, open a new terminal window first.'
}

# Called last, so a download that stops halfway runs nothing.
main
