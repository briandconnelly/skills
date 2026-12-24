# Sourced by the dynamic and static adapter tests with their active env.
check_helper_failures() (
  set -eu
  cd "$DIR"
  rm -f canary
  export GIT_ASKPASS="$DIR/prompt" GIT_TERMINAL_PROMPT=0
  printf '#!/bin/sh\ntouch "%s/canary"\necho human\n' "$DIR" > "$GIT_ASKPASS"
  chmod +x "$GIT_ASKPASS"
  export GIT_CONFIG_GLOBAL="$DIR/failure-global"
  printf '[credential]\n helper = !%s\n' "$GIT_ASKPASS" > "$GIT_CONFIG_GLOBAL"
  mv git-credential-bot saved-helper
  trap 'mv saved-helper git-credential-bot' EXIT
  for mode in missing nonexec crash empty; do
    case "$mode" in
      missing) ;;
      nonexec) touch git-credential-bot ;;
      crash) printf '#!/bin/sh\nexit 1\n' > git-credential-bot; chmod +x git-credential-bot ;;
      empty) printf '#!/bin/sh\nexit 0\n' > git-credential-bot ;;
    esac
    for url in https://github.com/ HTTPS://GITHUB.com:443/; do
      if printf 'url=%s\n\n' "$url" | git credential fill >result 2>err; then
        echo "FAIL: $mode helper allowed credential fill"; exit 1
      fi
      grep -q 'quit' err || { echo "FAIL: $mode helper did not refuse"; exit 1; }
    done
    printf 'protocol=https\nhost=github.com\nusername=test\npassword=test\n\n' | git credential reject 2>/dev/null
    [ ! -e canary ] || { echo "FAIL: $mode reached personal helper or askpass"; exit 1; }
  done
  printf 'protocol=https\nhost=example.org\n\n' | git credential fill >/dev/null
  [ -f canary ] || { echo "FAIL: unrelated host lost askpass"; exit 1; }
)
