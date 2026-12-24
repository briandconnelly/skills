# Claude Code Adapter

Core setup — App registration, token minting, the credential helper, and `as-me` (Phases 1–3) — is harness-neutral and lives in the [agent-bot-identity SKILL](../../SKILL.md).
This reference is the Claude Code implementation of the SKILL's Phase 4 routing contract.

## Status

Variant A: the `CLAUDE_ENV_FILE` mechanism was verified on Claude Code 2.1.172 when Variant B shipped (2026-06-11).
No dated live run of the Phase 5 list under Variant A is recorded, so treat Variant A's Phase 5 as unverified since then.

Variant B: live checks run 2026-10-10 on Claude Code 2.1.296 against `bot-env` as merged in #201/#203 (main 1ab499b), installed at `~/.claude/bot-shims`:

- Token present (`echo "${GH_TOKEN:0:4}"`) — PASS: `ghs_`
- Helper scope (`git config --show-scope credential.helper`) — PASS: `command  !/Users/bdc/.claude/bot-shims/git-credential-bot`
- Fetch path without SSH (`GIT_SSH_COMMAND=/usr/bin/false git ls-remote origin HEAD`) — PASS: `1ab499b… HEAD`, exit 0
  The ls-remote check ran in a second headless session with permissions skipped, because the default permission classifier blocked it as "Credential Exploration".
- Push URL (`git remote get-url --all --push origin`) — PASS: `https://github.com/briandconnelly/skills.git`
- Membership (`gh api --paginate installation/repositories --jq '.repositories[].full_name' | grep -iFx briandconnelly/skills`) — PASS: `briandconnelly/skills`
- Author (`git var GIT_AUTHOR_IDENT`) — PASS: `briandconnelly-agent[bot] <292553156+briandconnelly-agent[bot]@users.noreply.github.com> …`
- Parameters pin (`echo "[${GIT_CONFIG_PARAMETERS-unset}]"`) — PASS: `[]` (set-but-empty)
- Broken guard (`chmod -x` on `bot-env`, then `echo alive` in a new session) — PASS: the Bash call failed with `bot-env missing or not executable — refusing to run with undetermined identity`
- Tie (a scratch `GIT_CONFIG_GLOBAL` rewriting the origin URL to SSH, then `echo alive`) — PASS: the Bash call failed with `bot-env: remote 'origin' still resolves to ssh://***@github.com/briandconnelly/skills.git after the bot rewrites … refusing to run with a github.com remote outside the bot token`
- Exit 128 (`[broken` appended to the clone's `.git/config`, then `echo "$GIT_AUTHOR_NAME"`) — PASS: stderr `bot-env: git probe failed (exit 128: fatal: bad config line 14 in file .git/config) …; ambiguous, using the bot identity`, stdout `briandconnelly-agent[bot]`
- Mid-session flip — PASS: a session started in a scratch parent directory (not a repository) ran `cd skills-clone && pwd`, the cwd persisted, and the next command showed `ghs_`, the bot author and the bot helper at `command` scope; `cd ../personal && pwd` persisted likewise and the next command showed `[unset]` and the personal author.
  The guard line written by the `SessionStart` hook survived both cwd changes, so `CwdChanged` clearing did not remove it (this user has no `CwdChanged` hook).
- `cd` scope on 2.1.296: a `cd` that stays inside the session's directory tree persists to the next Bash call.
  A `cd` to a directory outside that tree is reset by the tool after the call (observed as `Shell cwd was reset to <session dir>`), so such a `cd` cannot flip identity and the next command runs where the session started.
- Compound-command gap — reproduced: `cd ../skills-clone && pwd; echo "[${GH_TOKEN:0:4}]"; git var GIT_AUTHOR_IDENT` issued from the personal directory printed the clone path with `[]` and the personal author, which is the documented gap (the verdict binds to the directory a command starts in).
- `!` commands run under the guard — observed 2026-10-21 on Claude Code 2.1.307 (main f02f5c1): a user-typed `! echo "token=${GH_TOKEN:+set}…"; git var GIT_AUTHOR_IDENT; gh api user --jq .login` in this repo printed `token=set`, the bot author, and `Resource not accessible by integration (HTTP 403)`.
  A `!` command is therefore an agent-session command, not a personal terminal (Common Mistakes).
- Variant A settings-env transport — PASS (2026-10-10, 2.1.296): a scratch non-repository project with `.claude/settings.local.json` `env` `{"PROBE_EMPTY": "", "PROBE_FULL": "full"}` gave `empty=[] set=yes full=[full]` in a Bash call.
  An empty settings value therefore arrives set-but-empty, so the Variant A block's `"GIT_CONFIG_PARAMETERS": ""` pin is delivered by the settings transport itself.
  The Variant B `[]` above comes from `bot-env`'s own export and is not evidence for this.
- Not run on 2026-10-10: the push `--dry-run` and the two competing-credential probes from Phase 5, a test commit, `as-me` under the guard, branch push and `gh pr create`, `gh pr checks`, the negative boundary check, and from the list below the non-org helper-scope check, zero-setup enrollment, the mixed-case and force-SSH regressions.

Behavioural scenarios 1–5 (`tests/scenarios.md`) are prose planning and audit runs; they evidence what the skill teaches, not that the guard routes.

## Glue scripts

Two Claude Code glue scripts sit on top of the shared scripts:

- `scripts/claude/session-env.sh` is Claude Code glue for Variant A.
- `scripts/claude/bot-env-hook.sh` is Claude Code glue for Variant B.

Install them flat in the same directory as the shared scripts (the SKILL's Phase 3 install note recommends `~/.config/acme-agent/bin/`).
The scripts self-locate, so existing `~/.claude/bot-shims/` installs keep working unchanged; the examples below use the recommended neutral location, but any single flat directory works as long as every path stays consistent.

## Local routing: choose a variant

Two Claude Code adapters satisfy the routing contract; pick one, never both (two sources of truth drift).

- **Variant A — per-project opt-in**: a hand-created `.claude/settings.local.json` in each enrolled repo.
  Choose it when enrollment should be an explicit, visible, per-repo act — e.g. the agent also works in org repos that are deliberately not enrolled.
- **Variant B — user-level, automatic in org repos**: one user-level hook installs a per-command guard that activates the bot in any repo whose remotes match the org (the default gate; the [opt-in repo list](#opt-in-repo-list) narrows it to named repositories and gives up the property the next line describes).
  Choose it to eliminate the per-repo step entirely — Variant A's failure mode is forgetting the file in an enrolled repo, which silently attributes agent work to the human (the headline failure); Variant B inverts that to a loud push failure in repos not yet on the installation list.
  The cost of that loudness is a wider blast radius: a broken guard aborts every command in every session machine-wide (detailed under Variant B below), where a broken Variant A hook degrades only the one enrolled repo.

### Variant A — per-project opt-in

Create `.claude/settings.local.json` in each target repo; it affects only the agent's sessions in that project, and no shell dotfile is touched.
Claude Code auto-gitignores this file only when it creates it itself — if you create it by hand, gitignore it yourself so the bot config never lands in the repo.
Replace `<BOT_UID>` with the user ID from Phase 2, `acme` with your org, and `<you>` in the hook command with your username — keep it an absolute path.
(These examples use the recommended flat `~/.config/acme-agent/bin/` install location; existing `~/.claude/bot-shims/` installs keep working because the scripts self-locate — just keep every path consistent.)

```json
{
  "env": {
    "GIT_AUTHOR_NAME": "acme-agent[bot]",
    "GIT_AUTHOR_EMAIL": "<BOT_UID>+acme-agent[bot]@users.noreply.github.com",
    "GIT_COMMITTER_NAME": "acme-agent[bot]",
    "GIT_COMMITTER_EMAIL": "<BOT_UID>+acme-agent[bot]@users.noreply.github.com",
    "GIT_CONFIG_PARAMETERS": "",
    "GIT_CONFIG_COUNT": "8",
    "GIT_CONFIG_KEY_0": "credential.helper",
    "GIT_CONFIG_VALUE_0": "",
    "GIT_CONFIG_KEY_1": "credential.helper",
    "GIT_CONFIG_VALUE_1": "!$HOME/.config/acme-agent/bin/git-credential-bot",
    "GIT_CONFIG_KEY_2": "url.https://github.com/acme/.insteadOf",
    "GIT_CONFIG_VALUE_2": "git@github.com:acme/",
    "GIT_CONFIG_KEY_3": "url.https://github.com/acme/.pushInsteadOf",
    "GIT_CONFIG_VALUE_3": "git@github.com:acme/",
    "GIT_CONFIG_KEY_4": "url.https://github.com/acme/.insteadOf",
    "GIT_CONFIG_VALUE_4": "https://github.com/acme/",
    "GIT_CONFIG_KEY_5": "url.https://github.com/acme/.pushInsteadOf",
    "GIT_CONFIG_VALUE_5": "https://github.com/acme/",
    "GIT_CONFIG_KEY_6": "commit.gpgsign",
    "GIT_CONFIG_VALUE_6": "false",
    "GIT_CONFIG_KEY_7": "credential.helper",
    "GIT_CONFIG_VALUE_7": "!f() { [ \"$1\" = get ] || return 0; p= h=; while IFS= read -r line; do case \"$line\" in protocol=[Hh][Tt][Tt][Pp][Ss]) p=1;; host=*) h=${line#host=};; esac; done; case \"$p:${h%%:*}\" in 1:[Gg][Ii][Tt][Hh][Uu][Bb].[Cc][Oo][Mm]) echo quit=true;; esac; }; f"
  },
  "hooks": {
    "SessionStart": [
      { "hooks": [ { "type": "command", "command": "/Users/<you>/.config/acme-agent/bin/session-env.sh", "args": [] } ] }
    ]
  }
}
```

What each part does:

- `GIT_AUTHOR_*` / `GIT_COMMITTER_*` override global `user.*` so commits attribute to the bot.
- The helper entries implement the [Phase 4 contract](../../SKILL.md#phase-4--local-routing-the-adapter-contract).
- The `url.*` rewrites send org remotes to HTTPS inside agent sessions only, so pushes use the bot token instead of the personal SSH key; scoping them to the org prefix leaves other remotes alone.
  Each rewrite is written twice because git consults `pushInsteadOf` before `insteadOf` for pushes, so a `pushInsteadOf` rule in your own global config would otherwise win the push direction.
  The identity pairs (`https://github.com/acme/` → itself) are load-bearing: git resolves rewrites by longest matching prefix across every config scope, so without them the common global force-SSH rewrite (`url.ssh://git@github.com/.insteadOf = https://github.com/`, or its `pushInsteadOf` form) pulls an https org remote back onto the personal SSH key with the bot as author.
  The colon form covers `git@github.com:acme/` remotes; if any remote uses the `ssh://git@github.com/acme/` form, add `insteadOf` and `pushInsteadOf` pairs for it too and bump the count.
  Variant A's pairs are org-scoped by construction, so a non-org `github.com` remote in the same repo (a fork's `upstream`) stays on SSH and would push with the personal key; Variant B's `bot-env` routes every `github.com` remote instead.
  Normalize each enrolled repo's remote to canonical lowercase (`git remote set-url origin git@github.com:acme/<repo>.git`) before relying on the rewrite: `insteadOf` matching is literal and case-sensitive while GitHub accepts any case, so `git@github.com:Acme/` silently misses the rewrite and pushes over the personal SSH key with the bot as author.
  The Phase 5 `GIT_SSH_COMMAND=/usr/bin/false` check catches a miss.
- `GIT_CONFIG_PARAMETERS` pinned empty, as the Phase 4 contract requires; Claude Code 2.1.296 exports an empty settings `env` value into Bash commands as set-but-empty (verified 2026-10-09 and again 2026-10-10; see Status).
- `commit.gpgsign false` prevents bot-authored commits being signed with the personal GPG key — a signature from the human on a bot-authored commit is an attribution mismatch.
- The `SessionStart` hook injects `GH_TOKEN` for `gh` (the adapter's `session-env.sh`).
  The first time it runs, Claude Code prompts to approve the hook; approve it.
  The hook entry uses exec form (`args: []`) so the absolute script path is passed directly instead of shell-tokenized.

These env keys are static, so they live in `settings.local.json`.
`GH_TOKEN` is dynamic (1h expiry), so it cannot be a static value here — that is why it goes through the hook + `$CLAUDE_ENV_FILE` instead.
If this project's repos belong to an account other than `bot-token`'s default installation, also pin `"BOT_INSTALL_ID": "<numeric id>"` in the `env` block — the SKILL Phase 3 selection contract; it is a static per-project fact, so the static surface is the right home for it here.

Static also means the env follows the session, not the directory: commands that leave the project mid-session (a scratch clone, an unrelated repo) still carry the bot author env, so commits there are bot-attributed until the work moves to its own session.
That is the recoverable direction (amendable, and the org-scoped rewrites do not apply elsewhere, but the host-gated bot helper still answers every github.com HTTPS request there and fails at the installation boundary, see [decisions/001](../../decisions/001-credential-helper-scope.md)), but know it is Variant A behavior; Variant B re-decides per command instead.
The unscoped reset also removes your personal helpers for every other HTTPS host inside that session while the bot helper stays silent there, so an authenticated non-GitHub HTTPS fetch (a GitLab clone, for instance) fails as well until you return to a personal terminal.

### Variant B — user-level guard, automatic in org repos

One mechanism fact makes this variant work: **the contents of `$CLAUDE_ENV_FILE` are evaluated before every Bash command, in that command's shell and working directory** — not once at session start.
Evidence: on 2.1.172 an env file exporting `"$PWD"` matched each command's own `pwd` (2026-06-11, recorded in `tests/scenarios.md`); on 2.1.296 a `SessionStart` hook writing `export PROBE_STAMP="$(date +%s%N)"` produced a new stamp on each of four Bash calls (2026-10-09, planning notes, not this repository), and the 2026-10-10 mid-session flip in Status re-decided identity from a persisted `cd` in both directions.
The hooks reference documents only that variables written to `CLAUDE_ENV_FILE` persist into subsequent Bash commands, and that variables written by `CwdChanged` and `FileChanged` hooks are cleared at the next `CwdChanged`.
The per-command evaluation is this skill's probe, not the reference's promise; upgrade verification is specified in the Verification list's last item.
So instead of static per-repo env, a user-level SessionStart hook installs a single *unevaluated* guard line, and the guard re-decides bot-vs-personal per command from the directory the command actually runs in.
Mid-session directory changes flip identity on the next command; there is no session-level verdict to go stale, and no `CwdChanged` plumbing is needed.

Do **not** centralize by moving the Variant A `env` block into user-level `~/.claude/settings.json`: settings `env` values are static strings and cannot be conditional, so the bot identity would activate in every project — other orgs, OSS, personal repos — which is exactly the ungated-global antipattern.

Register the hook in `~/.claude/settings.json` (applies to all projects; replace `<you>`, keep the path absolute):

```json
{
  "hooks": {
    "SessionStart": [
      { "hooks": [ { "type": "command", "command": "/Users/<you>/.config/acme-agent/bin/bot-env-hook.sh", "args": [] } ] }
    ]
  }
}
```

The hook entry uses exec form (`args: []`) so the absolute script path is passed directly instead of shell-tokenized.
Install `scripts/claude/bot-env-hook.sh` and `scripts/bot-env` from this skill's bundled resources.
Customize `bot-env` with the bot name, the bot noreply email, and the account→installation map (`ORG_INSTALLS`) — one `account:id` line per GitHub account the bot serves.
The map is also the activation gate: a repo whose remotes match a mapped account gets the bot verdict and that account's installation, per the SKILL Phase 3 `BOT_INSTALL_ID` selection contract (whose semantics — fail-closed resolution, clearing, ambiguity — live there, not here).
`BOT_REPOS`, empty by default, narrows that gate from accounts to named repositories; read the [opt-in repo list](#opt-in-repo-list) section before setting it.

`bot-env-hook.sh` installs one unevaluated guard line into `$CLAUDE_ENV_FILE`.
The guard line itself checks that `bot-env` exists and is executable before every Bash command, then captures `bot-env` output, aborts on script failure, and only then evaluates the emitted shell.
This placement is load-bearing because Claude Code treats `SessionStart` hook failures as non-blocking; a hook-time preflight that exits before installing the guard can still leave later Bash commands running with personal credentials.
A bare `eval "$(bot-env)"` also fails open because a crashed or missing script substitutes an empty string, the eval succeeds, and the command silently runs personal in an enrolled repo.
The bundled guard uses capture-then-eval plus explicit pre-command checks so missing, non-executable, crashed, or malformed `bot-env` stops the Bash command instead.
The `grep -qxF` guard keeps re-fires idempotent, and `>>` preserves other hooks' lines.
Do not also run the per-repo `session-env.sh` hook.

That fail-closed loudness has a blast radius worth stating plainly: the guard runs before *every* Bash command in *every* project, so a broken `bot-env` aborts every command in every Claude Code session on the machine until it is fixed.
That is the deliberate cost of never failing open.
`bot-env` makes no network calls of its own — the only network step is the token mint delegated to `bot-token`; keep it that way.
Re-run the Phase 5 Variant B checks after any change to `bot-env` before further agent work.
The guard also owns the identity env wholesale inside agent Bash commands: a personal verdict unsets `GH_TOKEN`, the `GIT_AUTHOR_*`/`GIT_COMMITTER_*` vars, and command-scope `GIT_CONFIG_*` even where you exported them yourself for unrelated purposes — user-set values of those variables do not survive into agent commands.
Variant A's blast radius is narrower, which is one more reason to prefer A when automatic enrollment is not worth this machine-wide coupling.

`bot-env` emits the complete Variant A-style bot env on a bot verdict.
It emits explicit `unset`s on a personal verdict so no bot env leaks if a harness ever reuses a shell across commands.
It reads null-delimited raw repository-local and enabled worktree-local `remote.*.url` and `remote.*.pushurl` values rather than `git remote -v`, whose output has already passed through `insteadOf` rewriting.
On each command, a local Git config query checks for URL rewrites or additional remote definitions from other scopes.
When present, the guard also asks Git for each local remote’s effective fetch and push URLs before choosing an identity, even in an otherwise personal checkout.
See the [decision table](#routing-decisions) for how the two passes interact.
The emitted block mirrors the Variant A env, with one difference in the rewrites: under a bot verdict `bot-env` routes **every** `github.com` remote in the repo through HTTPS, not only the matched account's.
It emits host-wide pairs (`git@github.com:`, `ssh://git@github.com/`, and the `https://github.com/` identity) plus one exact pair per raw remote value, each as both `insteadOf` and `pushInsteadOf`.
The exact pairs are load-bearing, not cosmetic: git's rewrite match is literal, case-sensitive, and longest-prefix-wins across every config scope, so a verbatim pair for `git@github.com:Acme/x.git` covers the case variant GitHub accepts, and a verbatim pair for an https remote outranks any prefix rule in the user's own config — including the common force-SSH rewrite of `https://github.com/` — which would otherwise take the bot verdict yet let the push silently ride the personal SSH key.
Routing the unmapped `github.com` remotes too (a fork's `upstream`) is deliberate: on SSH they would push with the personal key under the bot's authorship, whereas over HTTPS they reach the installation boundary and fail loudly.
Remotes on other hosts are left alone, because the credential helper is host-gated and would only refuse them.
One shape rewrites cannot win: a rule in your own git config whose base is a remote's complete URL ties the exact pair on length, and git keeps the first-read rule, which is yours.
So before emitting anything `bot-env` asks git, with exactly the rewrites it is about to emit, where every remote that carries a `github.com` URL resolves in each configured direction (`git remote get-url --all` for remotes with a fetch URL, `--all --push` for all), and aborts the command if any resolved URL is still a non-HTTPS `github.com` URL — the message names the remote and the URL, and the fix is to remove that rule.
Resolved URLs on other hosts pass through untouched, so a remote that fetches from GitHub and pushes elsewhere is not an error.
URLs typed on the command line rather than configured as remotes are outside that check: the host-wide and account-prefix pairs cover them against host-wide rules, but a host-wide force-SSH rule ties the host-wide identity pair for a non-mapped account's URL, so prefer configured remotes in agent commands.
An alias typed on the command line (`gh:acme/x.git`) has no host-wide pair either.
`GH_TOKEN` carries the freshly minted value because `bot-env` itself runs per command, with the same `BOT-TOKEN-MINT-FAILED` fail-closed sentinel.
SSH alias lookups are cached by host, user and port within one invocation.
Only use automatic routing with trusted Git and SSH configurations because alias discovery may execute a configured command even before an unrelated shell operation.
The credential helper's sentinel, wrong-host, and askpass rules are in SKILL Phase 3 Rules.
Two more refusals, for competing HTTP credentials, are in the decision table below.

### Routing decisions

Rows that begin "List empty" describe the default configuration, and rows that begin "List set" replace them when `BOT_REPOS` has entries ([opt-in repo list](#opt-in-repo-list)).
Every other row applies in both.

| Situation | Verdict | Why |
| --- | --- | --- |
| Not a git repo (probe exits 128 **and** its stderr says `not a git repository`) | Personal | Unambiguous — nothing to attribute |
| Probe fails any other way (any other exit 128 — corrupt config, unsupported repository format, malformed inherited `GIT_CONFIG_*`, dubious ownership — or git missing, broken PATH) | Bot, stderr warning | Ambiguous — git exits 128 on every fatal error, so only the not-a-repository message may resolve personal |
| List empty: a locally configured remote resolves to a mapped account absent from that remote’s raw URLs | Abort before minting even in an otherwise personal repository | Replace the shorthand or conflicting rewrite with an explicit remote |
| Git cannot resolve a locally configured remote's destination | Abort before minting even in an otherwise personal repository | Replace the shorthand or conflicting rewrite with an explicit remote |
| Raw local URLs exist and neither pass finds an affiliation (list empty: a mapped account; list set: a listed repo) | Personal | No affiliation found |
| List empty: any raw local remote URL or push URL is in the org | Bot | The raw remote is the repo-intrinsic signal and cannot be hidden by `insteadOf` output rewriting |
| A remote reaches GitHub through `ssh.github.com:443` or an ssh alias (`Host gh` → `HostName github.com`) known to the ssh git would use (`GIT_SSH_COMMAND`, else `core.sshCommand`, else `GIT_SSH`, else `ssh` — git's own order) | Same as a `github.com` remote | The destination, not the literal host, decides; `bot-env` asks that ssh with `-G` and canonicalisation off, so OpenSSH itself opens no connection and does no DNS lookup; a `Match exec` block still runs its command on every agent command, a non-OpenSSH `core.sshCommand` (plink, tsh) may misparse `-G` or try to connect, and an alias whose GitHub-ness appears only after DNS canonicalisation is not recognised; a literal `github.com` or `ssh.github.com` host is taken as GitHub without consulting ssh, so a `Host github.com` stanza that changes `HostName` is a transport override, not a different destination |
| An ssh host with no dot in its name that the lookup cannot resolve (ssh missing or failing) | Command aborts, stderr names the remote and host | An alias-shaped host may be GitHub; routing it as another host would push with the personal key |
| List empty: git repo with zero remotes | Bot, stderr warning | Ambiguous — could be org work just initialized |
| List set: a raw local remote URL or push URL is a listed repo | Bot, that repo's account's installation | The list replaces the account match as the affiliation test; only listed repos select the installation |
| List set: remotes name a mapped account but no listed repo, or the repo has zero remotes | Personal, no warning | Opt-in — only a listed remote enrolls a repo; this is the list's cost, not an ambiguity |
| List set: a remote on a mapped account whose path does not name exactly one repository (`git@github.com:acme`, `acme/widgets/extra`, a percent-encoded or doubled-slash path) | Command aborts, stderr names the remote | It cannot be called unlisted, and a bot verdict would have no listed repo to take the installation from; use a canonical `account/repo` remote |
| List set: a locally configured remote resolves to a listed repo absent from that remote's raw URLs | Abort before minting even in an otherwise personal repository | The list-empty rewrite row, by repository instead of by account; a rewrite that reveals an unlisted repo is not an affiliation |
| Any raw local remote URL or push URL is empty | Bot if otherwise undetermined, one stderr warning | Ambiguous — an empty configured value cannot establish non-org affiliation |
| A raw config record is valueless or malformed | Bot if otherwise undetermined, one stderr warning | Ambiguous — a record without the key/value separator cannot establish non-org affiliation |
| Raw local remote query fails | Bot, stderr warning | Ambiguous — cannot rule out org work |
| A remote's effective fetch or push URL is still a non-HTTPS `github.com` URL after the bot rewrites (a rule in your own config matches its complete URL) | Command aborts, stderr names the remote and URL | A push there would ride the personal SSH key under the bot's authorship; remove the rule — destinations on other hosts are not checked |
| A raw or effective GitHub HTTP(S) URL contains userinfo, including a username alone | Abort on a bot verdict or during explicit transport verification, leaving personal verdicts unchanged | Prevent credentials from entering rewrite values or competing with the helper without printing them |
| A git config `http.extraHeader` (any URL scope git applies to an http or https github.com URL, whatever its path, username or port, including a raw GitHub remote's target and the URLs the rewrites produce) sets `Authorization:`, or a key with an `Authorization:` header whose scope git cannot evaluate (a malformed scope such as `%zz`) | Command aborts, stderr names the key; for an unevaluable scope or remote URL it says to remove or correct the key or remote | git sends the header on every request, so the bot helper is never asked; remove the rule |
| `~/.netrc` (or `_netrc`) has a `machine github.com` or `default` entry | Command aborts, stderr names the file | git enables curl's netrc lookup, which answers before any credential helper |
| `bot-env` is missing, non-executable, crashes, or emits invalid shell after the guard is installed | Command aborts | Undetermined identity must stop the Bash command, not fall through to personal credentials |
| Token mint fails | Bot env with invalid sentinel | `gh` and pushes fail loudly; never fall through to personal credentials |

Ambiguity that permits a verdict resolves toward the bot because the two wrong outcomes are not symmetric: wrong-way-bot fails loudly (bot-authored commits are amendable, pushes 403 against the installation boundary) while wrong-way-personal is silent misattribution in the human's name.
Two expected, harmless quirks of running per command: the ambiguity warnings (`no remotes`, `git probe failed`) print on *every* command in such a directory, not once — that repetition is the signal, kept stateless deliberately; and inside a bare repo or a `.git` directory `--is-inside-work-tree` exits 0 rather than 128, so the decision falls through to the remote check (an org-remoted bare repo still resolves to bot), which is why the table's personal row keys on git's not-a-repository message rather than on the exit status alone.
For the same reason, do not gate on a local repo allowlist by default: an enrolled repo missing from the list silently works as the human.
`bot-env` ships one anyway, off by default, for setups where the account-wide gate is too broad; the [opt-in repo list](#opt-in-repo-list) section is its home.
Do not check the installation list per command over the network: slow, flaky, and redundant — the token already enforces it server-side, and a not-yet-installed org repo simply fails at first push, which is the "enroll me" signal.

One gap the guard cannot see: the verdict binds to the directory a command *starts* in, so a compound command that crosses repos — `cd <org-repo> && git commit` from a personal directory, or `git -C <org-repo> ...` — carries the starting directory's identity into the target repo, and the personal→org direction of that is silent human attribution.
Keep cross-repo git commands out of agent sessions: change directory in one command, commit in the next, and the per-command re-decision covers it.
The split works when the `cd` stays inside the session's directory tree; a `cd` outside it is reset on 2.1.296, so start the session in the repository instead (Status).

### Opt-in repo list

`ORG_INSTALLS` is keyed by account, so mapping an account enrolls every repository whose remotes name it.
For a personal account that can be too broad: a clone of an upstream project with a fork remote under your account, a repository where you want your own identity, and (through the zero-remotes row) every local-only repository all get the bot.
`BOT_REPOS` in `bot-env` turns the gate into opt-in per repository:

```sh
BOT_REPOS="
acme/widgets
acme/gadgets
"
```

One lowercase `account/repo` per line, without `.git`, and the account must be in `ORG_INSTALLS`.
A malformed or duplicate entry, or one whose account is unmapped, aborts every command with a message naming the entry, exactly as a bad `ORG_INSTALLS` entry does.
There is no wildcard: the list applies to every mapped account once it has one entry, so an account you want enrolled wholesale needs each repository listed.
A wiki is its own repository (`acme/widgets.wiki`) and needs its own entry.

The verdicts are the "List set" rows of the [decision table](#routing-decisions), which is their home.
A remote matches an entry when its whole path, lowercased, with trailing slashes and one `.git` removed, equals the entry.
An unlisted remote on a second mapped account therefore neither changes the installation id nor triggers the two-account refusal.
Static-adapter verification (`bot-env --check-transport`) has no automatic verdict and does not apply the list, though an invalid entry aborts it like any other command.

This reverses the gate's fail direction for unlisted repositories, deliberately.
A repository you meant to enroll but left off the list works as the human, silently: the agent's commits carry your name and your signing key, and `gh` uses whatever personal login is stored.
Nothing fails to tell you, which is exactly the outcome the account-wide gate exists to prevent, so leave the list empty unless opt-in is what you want.
If you set it, run the Phase 5 checks in each repository you add, with the list-set expectations under [Verification](#verification--claude-code-specifics).
Two cases the script cannot see offline: a remote still pointing at a renamed or transferred repository's old name pushes through GitHub's redirect but does not match the new entry, and a repository created without remotes stays personal until a listed remote is added.
Keep each remote on the canonical `account/repo` and update the list and the remote together.

The list controls where the bot identity activates, not what the bot may write: the installation's repository selection is still the only enforcement.

Prefer this list to moving the hook into each project's `.claude/settings.local.json`.
That file is normally gitignored, so a new worktree or fresh clone has no copy and works as the human with no signal, and it ties routing to where the session started; the list matches on the remote, so it covers worktrees and clones and keeps the per-command decision.

Migrating from Variant A: delete the bot stanza from every per-repo `.claude/settings.local.json` (the whole file if that is all it held) and retire the per-repo `session-env.sh` hook registration — leftovers would pin a stale static identity regardless of what the guard decides.
The idempotence check matches the exact guard-line text, so after changing `bot-env-hook.sh` start fresh sessions: a resumed session appends the new line while the old one still runs.

### Why a hook and not a PATH-shimmed `gh`

The obvious approach — drop a `gh` wrapper on `PATH` via a shell rc file — fails under Claude Code and wastes hours.
Claude Code builds a *shell snapshot* at session start by sourcing `$HOME/.zshrc` from a **non-login** shell, then **freezes `PATH`** into that snapshot and replays it for every Bash command.

Consequences that defeat the rc-file approach:

- `.zprofile` is never sourced (non-login shell).
- `ZDOTDIR` is ignored — the snapshot hardcodes `$HOME/.zshrc`, not `$ZDOTDIR/.zshrc`.
- Even a correctly-placed `PATH` prepend is frozen at snapshot time, before the per-project `env` (and any marker it sets) is applied.

`CLAUDE_ENV_FILE` is the supported escape hatch: Claude Code provides it to `SessionStart`/`CwdChanged`/`Setup`/`FileChanged` hooks and sources the file's contents before every Bash command, *after* the snapshot — so an `export GH_TOKEN=...` there reliably reaches `gh`.
The hooks reference documents availability of `CLAUDE_ENV_FILE` for `SessionStart`, `Setup`, `CwdChanged`, and `FileChanged` hooks; the per-command evaluation is the probe above.

Only fall back to a PATH shim if the harness sources a predictable rc file without freezing `PATH`.

## Verification — Claude Code specifics

Run these together with the SKILL's Phase 5 checks; the Phase 5 activation check ("run your adapter's activation checks first") resolves here.

In a fresh agent session in an opted-in repo, the hook approval prompt appears on first run.

- `echo "${GH_TOKEN:0:4}"` → `ghs_`, the expected prefix after the SessionStart hook.

Variant B additionally (the gate and its fail direction):

- Agent session in a non-org repo → `echo "${GH_TOKEN:-unset}"` → `unset`; `git config --show-scope credential.helper` → osxkeychain at `global` scope; test commit authored as you and signed — the guard emitted only `unset`s (`GH_TOKEN`, the four identity vars, `BOT_INSTALL_ID`, `GIT_CONFIG_PARAMETERS`, `GIT_CONFIG_COUNT`, and each `GIT_CONFIG_KEY_n`/`GIT_CONFIG_VALUE_n`), so no bot env leaks in.
- Collaborated path under the guard (the interaction worth proving for Variant B, since the guard re-sets the bot identity every command): in an org repo, `~/.config/acme-agent/bin/as-me git commit --allow-empty -m 'as-me test'` → author is you, while `echo "${GH_TOKEN:0:4}"` still prints `ghs_`.
  `as-me` strips the four identity vars for that one command (falling back to global `user.*`) on top of the env the guard just set — authorship escapes, auth stays the bot.
- Zero-setup enrollment regression (the incident class Variant B exists for; list empty only — with `BOT_REPOS` set the repo must also be added to the list, and a clone made before that is personal): enroll a fresh repo on the App, clone it, and run the bot-identity checks above (GH_TOKEN prefix, credential.helper scope, commit author) in a first-ever session there — they must pass with no per-repo file of any kind.
- Broken-guard regression: temporarily move or chmod away `~/.config/acme-agent/bin/bot-env`; the next Bash command in a Claude Code session must abort with the guard error instead of running with personal credentials.
- Ambiguity direction (list empty): in a scratch `git init` repo with no remotes, the next command warns on stderr and `git var GIT_AUTHOR_IDENT` shows the bot — ambiguity resolved toward the bot, never silently personal.
- Opt-in list (only with `BOT_REPOS` set; "org repo" in the other checks then means a listed repo): in a clone of a listed repo the bot-identity checks above pass; in a clone of an unlisted repo on a mapped account, and in a scratch `git init` repo with no remotes, `echo "${GH_TOKEN:-unset}"` prints `unset` with no warning and a test commit is authored as you; then add a duplicate line to `BOT_REPOS` and confirm the next command aborts naming the entry, and remove it.
- Mid-session flip: move the session's working directory from a personal repo to an org repo — the very next command shows `ghs_` and the bot author; the reverse direction shows them gone.
  Inside the session's directory tree only (Status).
- Mixed-case remote regression: in an org repo whose remote spells the host or org with different case (`git@github.com:Acme/x.git`), `GIT_SSH_COMMAND=/usr/bin/false git ls-remote origin` still succeeds — `bot-env` emitted a literal rewrite pair for that remote, covering git's case-sensitive `insteadOf` match.
- Force-SSH rewrite regression (network-free): with `url.ssh://git@github.com/.insteadOf = https://github.com/` in your global git config and an org remote written as `https://github.com/acme/x.git`, an agent command's `git ls-remote --get-url origin` and `git remote get-url --push origin` both print the https URL — the exact pairs outrank the global rule.
- Exit-128 regression: in an org repo, append `[broken` to `.git/config`; the next agent command warns `ambiguous, using the bot identity` and `echo "$GIT_AUTHOR_NAME"` prints the bot (git itself cannot read the broken config, so `git var` would fail here); restore the file afterward.
- Tie regression (network-free): add `[url "ssh://git@github.com/acme/x.git"] insteadOf = https://github.com/acme/x.git` to your global git config in a repo whose origin is that https URL; the next agent command aborts naming `origin` and the ssh URL, and removing the rule restores routing.
- Upgrade re-probe: after every Claude Code upgrade, re-run the per-command evaluation probe (a `SessionStart` hook writing a fresh stamp to `$CLAUDE_ENV_FILE`, four Bash calls, four different stamps) and the mid-session flip before relying on Variant B; the hooks reference does not promise per-command evaluation, so a release can change it without changing the reference.

## Common Mistakes — Claude Code mechanisms

These pitfalls name Claude Code mechanisms specifically; the harness-neutral mistakes stay in the SKILL.

| Mistake | Reality |
| --- | --- |
| Activating `gh` via a PATH shim in shell dotfiles | Claude Code freezes PATH into a snapshot built from a non-login `$HOME/.zshrc` (ignores `.zprofile` and `ZDOTDIR`); inject `GH_TOKEN` via a SessionStart hook writing `$CLAUDE_ENV_FILE` instead |
| Putting `GH_TOKEN` directly in `settings.local.json` `env` | It is a static field; the token expires hourly — mint it per command via the hook + `$CLAUDE_ENV_FILE` |
| Treating `settings.local.json` scoping as a security boundary | It is routing for the well-behaved path; the App installation list is the boundary |
| Centralizing by moving the static env block to user-level `settings.json` | Static env cannot be conditional — the bot activates in every project including other orgs and personal repos; centralize with the per-command guard (Variant B) |
| Treating a failing `SessionStart` preflight as a blocking control | Claude Code can continue after hook startup failure; install the guard first, and make the guard fail inside each Bash command when `bot-env` is unavailable |
| A bare `eval "$(bot-env)"` guard line | Fails open: a crashed or missing script evals the empty string and the session silently runs personal in an enrolled repo; capture the output and abort the command on script failure |
| Trusting the canonical `insteadOf` pair against mixed-case SSH remotes | git's `insteadOf` match is literal and case-sensitive while GitHub accepts `git@github.com:Acme/`, so the repo gets the bot verdict but pushes ride the personal SSH key; normalize remotes in Variant A, and in Variant B `bot-env` emits a verbatim pair for every raw `github.com` remote |
| Compound agent commands that cross repos (`cd <org-repo> && git commit`, `git -C <org-repo>`) | The Variant B verdict binds to the directory the command starts in, so the personal→org direction is silent human attribution; the remedy and its cwd scope are stated once in the Variant B section above (see also Status) |
| Re-deciding identity with `CwdChanged`/stdin-cwd plumbing | Unneeded — `$CLAUDE_ENV_FILE` contents run before every Bash command in that command's shell and cwd, so a per-command guard tracks directory changes by construction |
| Running a `!` command to act as the human (`! gh auth login`, `! gh pr review --approve`, `! git commit`, `! git push`) | Claude Code runs `!` through the same shell path as Bash tool calls, so under Variant B the guard runs first and a `!` command starting in a bot-verdict directory gets the bot env: `gh` rides the bot's `GH_TOKEN`, commits get the bot author unsigned, and github.com pushes ride the bot helper over HTTPS; a `!` command is therefore not the personal terminal that [Mixed Contribution](../../SKILL.md#mixed-contribution--collaborated-work-as-you) and the [procedural approval mitigation](../approval-laundering.md#procedural) assume |
| Running Variant A and Variant B together | The per-repo static env pins a stale identity regardless of what the guard decides; pick one and migrate by deleting the per-repo stanzas |
