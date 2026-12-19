#!/usr/bin/env bash
# Runs inside a preview Konsole: the look's greeting, a short session, then its prompt with the cursor.
# The prompt gets the real exit status and duration of the previous command (the kaomoji cat reacts to them).
# Usage: demo.sh sumi|neko|kaomoji|kanji|sora <sample-folder>
K=$1; T=$(dirname "$(readlink -f "$0")"); export STARSHIP_CONFIG=$T/$K.toml
builtin cd "$2" || exit 1
for _ in $(seq 1 50); do (( $(tput cols) >= 120 )) && break; sleep 0.1; done; clear   # wait for the final window size
unset STARSHIP_SHELL                     # else `starship prompt` prints bash's \[ \] markers literally
[[ -f $T/$K-greet.sh ]] && source "$T/$K-greet.sh"
st=0; ms=0
prompt() { printf '%s' "$(starship prompt --status "$st" --cmd-duration "$ms" --terminal-width "$(tput cols)")"; }
run() {
  prompt; printf '%s\n' "$*"
  local t0; t0=$(date +%s%3N); eval "$*" 2>&1; st=$?; ms=$(( $(date +%s%3N) - t0 ))
}
case $K in
  neko)    run 'eza -l --icons --color=always --no-user --git' ;;              # the greeting needs the room
  kaomoji) run 'git log --oneline -3'; run 'cat todo.txt'; run 'sleep 2.5' ;;  # happy, crying, sleepy
  *)       run 'eza -l --icons --color=always --no-user --git'; run 'git log --oneline -3' ;;
esac
prompt; exec sleep 3600
