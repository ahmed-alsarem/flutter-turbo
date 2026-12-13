#!/bin/sh
set -eu
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3,9) else 1)'
base=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
mkdir -p "$HOME/.local/bin"
install -m 755 "$base/flutter-turbo" "$HOME/.local/bin/flutter-turbo"
"$HOME/.local/bin/flutter-turbo" --version
printf '%s\n' 'Add export PATH="$HOME/.local/bin:$PATH" to your shell profile if needed.'
