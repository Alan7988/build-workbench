"""Exercise the installer in a new, private temporary home. No network needed."""
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def check(home):
    env = dict(os.environ, USERPROFILE=str(home), HOME=str(home),
               CODEX_HOME=str(home / ".codex"), CLAUDE_CONFIG_DIR=str(home / ".claude"),
               PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    with zipfile.ZipFile(root / "portable" / "build-workbench.zip") as archive:
        expected = {name: archive.read(name) for name in archive.namelist()}

    def invoke(args, success):
        proc = subprocess.run([sys.executable, "-B", str(root / "scripts" / "install.py"), *args],
                              cwd=home, env=env, capture_output=True, encoding="utf-8")
        if (proc.returncode == 0) != success:
            raise SystemExit(proc.stdout + proc.stderr)
        return proc.stdout + proc.stderr

    def contents(parent):
        return {p.relative_to(parent).as_posix(): p.read_bytes()
                for p in parent.rglob("*") if p.is_file()}

    for args, parent in [
        (["--client", "codex"], home / ".agents" / "skills"),
        (["--client", "claude"], home / ".claude" / "skills"),
        (["--skills-dir", str(home / "自定 路径")], home / "自定 路径"),
    ]:
        if "Missing or different" not in invoke(args + ["--check"], False) or parent.exists():
            raise SystemExit("Read-only check changed a missing directory")
        invoke(args, True)
        invoke(args + ["--check"], True)
        invoke(args, True)
        if contents(parent) != expected:
            raise SystemExit("Installed files and ZIP differ")
        sample = parent / "build-workbench" / "SKILL.md"
        sample.write_bytes(sample.read_bytes() + b"\n# Custom local note\n")
        before = contents(parent)
        for cmd in [args, args + ["--check"]]:
            if "No existing files replaced" not in invoke(cmd, False) or contents(parent) != before:
                raise SystemExit("An existing change was lost or went undetected")

    legacy = home / ".codex" / "skills" / "build-workbench"
    legacy.mkdir(parents=True)
    (legacy / "SKILL.md").write_bytes(b"legacy")
    before = contents(home)
    if "Existing copy" not in invoke(["--client", "codex"], False) or contents(home) != before:
        raise SystemExit("Existing legacy copy was not protected")
    print("OK: three isolated destinations, read-only checks, ZIP parity, repeat installs and conflicts")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="workbench-check-") as tmp:
        check(Path(tmp))
