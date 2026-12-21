"""Recover intermediate data from the previous stage, without network access."""
from argparse import ArgumentParser
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parent


def save(name, value):
    path = ROOT / f"{name}.json"
    if path.exists():
        if json.loads(path.read_text("utf-8")) != json.loads(json.dumps(value)):
            raise SystemExit(f"{name}: existing data differ. Use a fresh working copy.")
        print(name, "matches")
        return
    with path.open("x", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, separators=(",", ":"))
    print(name, "created")


def columns():
    import duckdb

    for name, count in (("luo_preface", 16), ("luo_glossary", 2898),
                        ("zzz_wb", 4053), ("zzz_typeset", 1085)):
        rows = duckdb.execute(
            "SELECT id,page,folio,role,text FROM read_parquet(?) ORDER BY id",
            [str(ROOT / f"{name}.parquet")],
        ).fetchall()
        if len(rows) != count or len(set(row[0] for row in rows)) != count:
            raise ValueError(f"{name}: unexpected number of rows or repeated ids")
        save(name, rows)


def snapshot():
    from atlas import through_four

    _, data = through_four()
    records = data["four"]
    if sum(v["t"] == 6 for v in records["rec"].values()) != 409:
        raise ValueError("unexpected cohort size")
    save("d5", {**records, "nodes": data["nodes"]})


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("step", choices=("columns", "snapshot"))
    opt = cli.parse_args()
    {"columns": columns, "snapshot": snapshot}[opt.step]()
