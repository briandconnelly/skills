#!/usr/bin/env bash
set -euo pipefail
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_COMMON_DIR GIT_PREFIX GIT_CONFIG_COUNT GIT_CONFIG_PARAMETERS
SRC="$(cd "$(dirname "$0")/../scripts" && pwd -P)"
DIR="$(mktemp -d)"
trap 'rm -rf "$DIR"' EXIT
export HOME="$DIR" GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null PATH="$DIR:$PATH"
cp "$SRC"/{bot-env,verify-bot,git-credential-bot} "$DIR/"
cd "$DIR"
printf '#!/bin/sh\necho mint >> "$HOME/mints"\necho "${MINT-ghs_stub}"\n' >bot-token
cat >gh <<'STUB'
#!/bin/sh
[ "$*" = "api --hostname github.com --paginate installation/repositories --jq .repositories[].full_name" ] || exit 1
echo "other/public"
echo "${MEMBER-Acme/X}"
STUB
chmod +x bot-token gh
git init -q
git remote add origin git@github.com:acme/x.git
block="$(./bot-env)"
eval "$block"
export GIT_AUTHOR_EMAIL="123+acme-agent[bot]@users.noreply.github.com" GIT_COMMITTER_EMAIL="123+acme-agent[bot]@users.noreply.github.com"
git commit --allow-empty -qm fixture
sha="$(git rev-parse HEAD)"
# Exercise the installed helper and Git chain. Replace only the Python
# HTTPS connection, independently of both the gh stub and GH_TOKEN.
cat >offline.py <<'STUB'
import http.client
import json
import runpy
from unittest.mock import patch


class API:
    def __init__(self, host, timeout):
        assert host == "api.github.com"
        self.status = 200

    def request(self, method, path, headers):
        assert method == "GET"
        assert path.startswith("/installation/repositories?per_page=100&page=")
        self.page = int(path.split("=")[-1])
        assert self.page in (1, 2)
        self.auth = headers["Authorization"]
        if self.auth == "Bearer ghs_invalid":
            self.status = 401

    def getresponse(self):
        return self

    def read(self):
        match = self.auth == "Bearer ghs_stub" and self.page == 2
        return json.dumps({"repositories": [{"full_name": "Acme/X" if match else "other/x"}]})

    def getheader(self, name, default):
        return '<next>; rel="next"' if self.page == 1 else default

    def close(self):
        pass


with patch.object(http.client, "HTTPSConnection", API):
    runpy.run_path("./verify-bot", run_name="__main__")
STUB
verify() {
  python3 -I offline.py acme/x "$@" >result 2>&1
}
reject() {
  if verify "$@"; then echo "FAIL: unexpected verifier success"; exit 1; fi
  grep -Eq 'FAIL|UNVERIFIED' result || exit 1
  ! grep -Eq 'REDACTED|https://|ghs_stub' result || exit 1
}
verify
grep -q 'Git credential membership: PASS' result
[ "$(wc -l < mints)" -eq 2 ]
! grep -Eq 'ghs_|https://' result || exit 1
MINT=ghs_REDACTED reject
grep -q 'does not cover' result
grep -q 'API repository membership: PASS' result
MINT=ghs_invalid reject
grep -q 'credential rejected' result
MINT='' reject
grep -q 'helper and token mint' result
mv git-credential-bot real-helper
printf '#!/bin/sh\necho REDACTED >&2\nexit 1\n' >git-credential-bot
chmod +x git-credential-bot
reject
grep -q 'Git credential membership: FAIL' result
grep -q 'API repository membership: PASS' result
mv real-helper git-credential-bot
grep -q 'Push actor: UNVERIFIED' result
grep -q 'Commit metadata: UNVERIFIED' result
MEMBER=other/public reject
grep -q 'membership: FAIL' result
args=(--commit "$sha" --actor "$GIT_AUTHOR_NAME" --email "$GIT_AUTHOR_EMAIL")
verify "${args[@]}"
grep -q 'unsigned status: PASS' result
reject "${args[@]}" --email wrong
args+=(--ref refs/heads/test --push-event push.json)
reject "${args[@]}"
printf '{"repository":{"full_name":"acme/x"},"sender":{"login":"%s"},"ref":"refs/heads/test","after":"%s"}' "$GIT_AUTHOR_NAME" "$sha" >push.json
verify "${args[@]}"
grep -q 'Push actor (supplied event): MATCH' result
reject "${args[@]}" --ref refs/heads/wrong
sed 's/acme-agent/human/g' push.json >wrong.json
reject "${args[@]}" --push-event wrong.json
sed 's|acme/x|other/x|' push.json >other.json
reject "${args[@]}" --push-event other.json
sed "s/$sha/wrong/" push.json >other.json
reject "${args[@]}" --push-event other.json
GIT_CONFIG_VALUE_3='!true' reject
grep -q 'refusal entries' result
GIT_CONFIG_PARAMETERS="'credential.helper=other'" reject
grep -q 'GIT_CONFIG_PARAMETERS' result
GIT_CONFIG_VALUE_1='!/unsafe path/git-credential-bot' reject
grep -q 'install path' result
git config remote.origin.pushurl ssh://git@github.com:22/acme/x.git
reject
git config --unset remote.origin.pushurl
# As with a static adapter, keep the explicit port visible to the verifier.
git config remote.origin.url https://github.com:443/Acme/X.git
git config remote.origin.pushurl https://github.com:443/acme/x
[ "$(git remote get-url --push origin)" = https://github.com:443/acme/x ]
verify || { echo "FAIL: verifier rejected default HTTPS port"; exit 1; }
grep -q 'Git credential membership: PASS' result
for destination in github.com:8443/acme/x.git github.com:443/acme/other.git; do
  git config remote.origin.pushurl "https://$destination"
  reject
  grep -q 'fetch/push destinations' result
done
git config --unset remote.origin.pushurl
git config remote.origin.url https://REDACTED@github.com/acme/x.git
reject
grep -q 'HTTP userinfo' result
git config remote.origin.url https://github.com/acme/x.git
git config http.extraHeader 'Authorization: REDACTED'
reject
grep -q 'authorization headers' result
git config --unset http.extraHeader
printf 'machine github.com login REDACTED\n' >.netrc
reject
grep -q 'netrc' result
rm .netrc
chmod -x git-credential-bot
reject
grep -q 'executable bit' result
echo "verify-test: PASS"
