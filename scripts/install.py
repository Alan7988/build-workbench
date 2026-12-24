"""Offline installation from a reviewed checkout. Python 3.9+, no dependencies."""
import argparse
import os
from pathlib import Path
from package import build


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    where = parser.add_mutually_exclusive_group(required=True)
    where.add_argument("--client", choices=["codex", "claude"])
    where.add_argument("--skills-dir", type=Path, help="Verified parent skills directory")
    parser.add_argument("--check", action="store_true", help="Verify only, no writes")
    args = parser.parse_args()
    parent = args.skills_dir
    if args.client == "codex":
        parent = Path.home() / ".agents" / "skills"
        legacy = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "skills" / "build-workbench"
        if legacy.exists() and legacy.resolve() != (parent / "build-workbench").resolve():
            raise SystemExit(f"Existing copy: {legacy}. Confirm active location before installing.")
    elif args.client == "claude":
        parent = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "skills"
    dest = parent.expanduser().absolute() / "build-workbench"
    _, files = build()
    if not files["SKILL.md"].startswith(b"---\nname: build-workbench\n"):
        raise SystemExit("Unexpected skill identity")
    exists = os.path.lexists(dest)
    if not exists and not args.check:
        dest.mkdir(parents=True, exist_ok=False)
        for name, body in files.items():
            out = dest / name
            out.parent.mkdir(parents=True, exist_ok=True)
            with out.open("xb") as stream:
                stream.write(body)
    mismatches = [n for n, body in files.items() if not (dest / n).is_file()
                  or (dest / n).read_bytes().replace(b"\r\n", b"\n") != body]
    if mismatches:
        raise SystemExit(f"Missing or different at {dest}: {mismatches}. No existing files replaced.")
    print("Verified" if exists else "Installed and verified", len(files), "files:", dest)
    print("Client discovery still needs confirmation.")


if __name__ == "__main__":
    main()
