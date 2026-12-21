"""Verify user-supplied historic inputs. Nothing is fetched or written by default."""
from argparse import ArgumentParser
from pathlib import Path
import csv
import hashlib
import shutil


ROOT = Path(__file__).resolve().parent
STAGES = ("base", "cross", "analysis", "atlas", "regenerate")


def manifest(stage):
    with (ROOT / "inputs.tsv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if STAGES.index(row["stage"]) > STAGES.index(stage):
                continue
            name = Path(row["name"])
            if not name.parts or name.anchor or ".." in name.parts or "\\" in row["name"]:
                raise ValueError(row["name"])
            yield name, int(row["bytes"]), row["sha256"]


def checksum(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path, help="directory containing the selected inputs")
    cli.add_argument("--stage", choices=STAGES, default="base", help="cumulative, starting at base")
    cli.add_argument("--out", type=Path, help="create a new working directory outside this repository")
    args = cli.parse_args()
    source = args.source.resolve()
    if not source.is_dir():
        cli.error("source directory not found")
    rows = list(manifest(args.stage))
    failures = []
    for name, size, expected in rows:
        entry = source / name
        if not entry.is_file() or not entry.resolve().is_relative_to(source):
            failures.append(f"missing or external: {name}")
        elif entry.stat().st_size != size or checksum(entry) != expected:
            failures.append(f"wrong size or SHA-256: {name}")
    if failures:
        raise SystemExit("\n".join(failures))
    print(f"{args.stage}: {len(rows)} verified")
    if args.out is None:
        return
    target = args.out.resolve()
    if target.is_relative_to(ROOT.parent) or target.is_relative_to(source) or target.exists():
        cli.error("choose a new path outside the repository and the input directory")
    target.mkdir(parents=True)
    work = target / ".tangut"
    work.mkdir()
    # Avoid picking up local bytecode, downloaded files or ad hoc notes in src.
    for src in (ROOT / "src").iterdir():
        if src.is_file() and not src.is_symlink() and (
            src.suffix in {".py", ".js", ".css", ".inc", ".reader", ".cjs"}
            or src.name in {"proof26.json", "read.html", "proof.html", "atlas.in"}
        ):
            shutil.copyfile(src, work / src.name)
    for name, _, expected in rows:
        dest = work / name
        dest.parent.mkdir(exist_ok=True)
        shutil.copyfile(source / name, dest)
        if checksum(dest) != expected:
            raise SystemExit(f"copy failed verification: {name}")
    print(f"Offline working copy: {work}")


if __name__ == "__main__":
    main()
