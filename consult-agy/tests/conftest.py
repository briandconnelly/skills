import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))


# Git exports these to hooks. Inherited, they would point the fixture commits
# below at the real repository's index.
for _name in [name for name in os.environ if name.startswith("GIT_")]:
    del os.environ[_name]


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True
    ).stdout


def init_repo(path: Path) -> Path:
    path.mkdir()
    git(path, "init", "-q", "-b", "main")
    git(path, "config", "user.name", "Test")
    git(path, "config", "user.email", "test@example.invalid")
    git(path, "config", "commit.gpgsign", "false")
    return path


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = init_repo(tmp_path.resolve() / "repo")
    (root / "app.py").write_text("value = 1\n")
    git(root, "add", "app.py")
    git(root, "commit", "-q", "-m", "first")
    return root


FAKE = """#!{python}
import json, os, sys, time
from pathlib import Path
if "--version" in sys.argv:
    print("9.9.9")
    sys.exit()
home = Path({home!r})
plan = json.loads((home / "plan.json").read_text())
files = {{
    str(p.relative_to(".")): p.read_text()
    for p in Path(".").rglob("*") if p.is_file()
}}
call = {{"argv": sys.argv[1:], "stdin": sys.stdin.read(), "cwd": os.getcwd(), "files": files,
        "pid": os.getpid(), "pwd": os.environ.get("PWD"),
        "parent": sorted(os.listdir(".."))}}
(home / "call.json").write_text(json.dumps(call))
for name, text in plan["edits"].items():
    Path(name).write_text(text)
time.sleep(plan["delay"])
sys.stdout.write(plan["stdout"].replace("{{cwd}}", os.getcwd()))
sys.stderr.write(plan["stderr"])
sys.exit(plan["code"])
"""


class FakeAgy:
    def __init__(self, home: Path):
        self.home = home
        self.answers("The answer.")

    def returns(self, stdout="", stderr="", code=0, delay=0, edits=None):
        plan = {
            "stdout": stdout,
            "stderr": stderr,
            "code": code,
            "delay": delay,
            "edits": edits or {},
        }
        (self.home / "plan.json").write_text(json.dumps(plan))

    def answers(self, response: str, *, status="SUCCESS", denied=(), **kwargs):
        body = {
            "status": status,
            "response": response,
            "usage": {"total_tokens": 1234},
            "denied_actions": [{"action": "command", "display_name": name} for name in denied],
        }
        self.returns(stdout=json.dumps(body), **kwargs)

    @property
    def called(self) -> bool:
        return (self.home / "call.json").exists()

    @property
    def call(self) -> dict:
        return json.loads((self.home / "call.json").read_text())


@pytest.fixture
def fake_agy(tmp_path: Path, monkeypatch) -> FakeAgy:
    home = tmp_path / "fake"
    home.mkdir()
    binary = home / "agy"
    binary.write_text(FAKE.format(python=sys.executable, home=str(home)))
    binary.chmod(0o755)
    monkeypatch.setenv("PATH", f"{home}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "state"))
    return FakeAgy(home)
