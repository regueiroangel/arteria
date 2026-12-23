# source env.sh: Blood on PATH, plus lld (Fedora's plain ld refuses Blood 0.0.19's prebuilt std: "TLS definition mismatches non-TLS reference").
_ARTERIA_SRC="${BASH_SOURCE[0]:-$0}"
_ARTERIA_ROOT="$([ -f "$_ARTERIA_SRC" ] && cd "$(dirname "$_ARTERIA_SRC")" && pwd || pwd)"
if [ -d "$_ARTERIA_ROOT/.tools/lld/usr/bin" ]; then
  export PATH="$_ARTERIA_ROOT/.tools/lld/usr/bin:$PATH"
  export LD_LIBRARY_PATH="$_ARTERIA_ROOT/.tools/lld/usr/lib64${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
fi
if [ -d "$HOME/.blood/bin" ]; then
  export PATH="$HOME/.blood/bin:$PATH"
fi
