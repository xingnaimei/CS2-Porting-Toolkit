"""Check quoted texture paths in text VMAT files under a content root."""
import argparse
import re
from pathlib import Path, PurePosixPath

PAIR = re.compile(r'^\s*"(Texture[^"]*)"\s+"([^"]+)"', re.I)


def check(root):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)
    files = refs = 0
    issues = []
    for material in sorted(root.rglob("*.vmat")):
        files += 1
        name = material.relative_to(root)
        if not material.resolve().is_relative_to(root):
            issues.append(f"{name}: outside root")
            continue
        try:
            lines = material.read_text(encoding="utf-8-sig").splitlines()
        except (UnicodeError, OSError) as error:
            issues.append(f"{name}: {error}")
            continue
        for number, line in enumerate(lines, 1):
            match = PAIR.match(line)
            if not match:
                continue
            value = match[2].replace(chr(92), "/")
            if not PurePosixPath(value).suffix:
                continue
            refs += 1
            if ":" in value or value.startswith("/") or ".." in value.split("/"):
                reason = "invalid path"
            else:
                target = (root / value).resolve()
                if not target.is_relative_to(root):
                    reason = "outside root"
                elif target.is_file():
                    continue
                else:
                    reason = "missing locally"
            issues.append(f"{name}:{number}: {reason}: {value}")
    return files, refs, issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    try:
        count, refs, issues = check(parser.parse_args().root)
    except OSError as error:
        parser.error(str(error))
    for issue in issues:
        print(issue)
    print(f"VMAT={count} references={refs} issues={len(issues)}")
    raise SystemExit(1 if issues else 0 if refs else 2)
