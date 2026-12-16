#!/usr/bin/env python3
"""Generate account-specific ASCII sources and install commands; no server access."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render(template, user, library):
    return template.replace("@IFS@", f"/home/{user}/office").replace("@LIB@", library)


def validate(user, library):
    if not re.fullmatch(r"[A-Z][A-Z0-9]{0,7}", user):
        raise ValueError("Use a PUB400 user ID of 1-8 letters/digits, beginning with a letter.")
    if not re.fullmatch(re.escape(user) + r"[A-Z0-9]{1,2}", library):
        raise ValueError("Use an existing private library assigned to this user (e.g. USERID2).")
    if len(library) > 10:
        raise ValueError("Library name exceeds the IBM i 10-character limit.")


def generate(user, library, output):
    user, library = user.upper(), library.upper()
    validate(user, library)
    output = Path(output)
    if output.exists():
        raise FileExistsError(f"{output} already exists; choose a new output directory.")
    files = {}
    for path in sorted((ROOT / "src").iterdir()):
        if not path.is_file():
            continue
        data = render(path.read_text(encoding="ascii"), user, library)
        if "@IFS@" in data or "@LIB@" in data:
            raise ValueError(f"Unresolved template in {path.name}")
        if any(len(line) > 100 for line in data.splitlines()):
            raise ValueError(f"Source line too long in {path.name}")
        files[path.name] = data
    instructions = render((ROOT / "docs" / "COMMANDS.txt").read_text(encoding="ascii"), user, library)
    instructions = instructions.replace("@USER@", user)
    (output / "src").mkdir(parents=True, exist_ok=False)
    for name, data in files.items():
        (output / "src" / name).write_text(data, encoding="ascii", newline="\n")
    (output / "INSTALL.txt").write_text(instructions, encoding="ascii", newline="\n")
    return len(files)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--user", required=True, help="Your existing PUB400 sign-on ID")
    p.add_argument("--library", required=True, help="Your existing empty private IBM i library")
    p.add_argument("--output", type=Path, default=ROOT / "build", help="New local output directory")
    args = p.parse_args()
    try:
        count = generate(args.user, args.library, args.output)
    except (ValueError, OSError) as exc:
        p.error(str(exc))
    print(f"Generated {count} source files in {args.output / 'src'}")
    print(f"Follow {args.output / 'INSTALL.txt'}; upload only generated src files.")


if __name__ == "__main__":
    main()
