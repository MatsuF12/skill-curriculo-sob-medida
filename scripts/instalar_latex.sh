#!/usr/bin/env bash
# Instala o TinyTeX (LaTeX enxuto) na pasta do usuário, sem sudo. Linux e macOS.
# Baixa e executa o instalador oficial de https://yihui.org/tinytex/
set -euo pipefail

if command -v pdflatex >/dev/null 2>&1; then
  echo "OK: pdflatex já está em $(command -v pdflatex). Nada a fazer."
  exit 0
fi

achar_bin() {
  for d in "$HOME"/.TinyTeX/bin/* "$HOME"/Library/TinyTeX/bin/*; do
    if [ -x "$d/pdflatex" ]; then echo "$d"; return; fi
  done
}

BIN="$(achar_bin)"
if [ -z "$BIN" ]; then
  tmp="$(mktemp)"
  trap 'rm -f "$tmp"' EXIT
  curl -fsSL "https://yihui.org/tinytex/install-bin-unix.sh" -o "$tmp"
  sh "$tmp"
  BIN="$(achar_bin)"
fi
[ -n "$BIN" ] || { echo "ERRO: a instalação terminou, mas não achei o pdflatex." >&2; exit 1; }

PATH="$BIN:$PATH" tlmgr install geometry enumitem titlesec hyperref fancyhdr cmap lm
echo "OK: LaTeX em $BIN. O compilar.py encontra essa pasta sozinho."
