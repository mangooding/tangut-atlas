"""反切取件复核。Python 3.10+，离线只读。运行 python scripts/fan.py。

fanqie.tsv 给出 348 条记录及原项目可比标记。phonetic.tsv 取这些记录用到的
615 字，按码位排序。供人重取字段的依据如下。

* 字形从魏安 TangutIDS.txt 的第三列按原顺序取部件，舍去布局算子。
  https://babelstone.co.uk/Tangut/TangutIDS.txt
* 检字号取 TangutSources-18.0.0.txt 的 kTGT_RSUnicode。© 2026 Unicode, Inc.
  https://www.unicode.org/Public/18.0.0/ucd/TangutSources.txt
  https://www.unicode.org/terms_of_use.html
* 反切、综合韵和声调据 https://github.com/nkay0/Tangut-rhyme-dictionaries-data
  韵、调取「総合韻」「声調」，只录下文逐例比较的目标字和下字，空栏表示未摘录。
  0 是原表的标记，不能据此确定具体调值。合编首行、次行对应原表 A、B。

可在命令行后追加三个本地文件路径（按上述顺序），逐字段比对源表。
末端序列无法复现部位的上下、左右与重叠。检字号匹配仅作事后核查。
"""
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "data"

# 两个对照字及其反切所需的另七个字。同上三种资料，不计入 348 行。
EXTRA = {
    "𘜌": ("655.16", "𘪎𘩔", "57", "2"),
    "𗦡": ("141.12", "𘢌𘩔", "57", "2"),
    "𗽕": ("263.12", "𘤆𘫿𘠢", "57", "2"),
    "𗃁": ("2.14", "𘠁𘪎𘤘", "20", "2"),
    "𗁡": ("2.9", "𘠁𘪏", "", ""),
    "𘁂": ("281.9", "𘤘𘢌", "20", "2"),
    "𗾥": ("766.11", "𘫽𘦢", "20", "2"),
}
CONTROLS = [
    ("𘜌", "合编首行 A01.013", "𘜉", "𗦡"),
    ("𘜌", "合编次行 A01.013", "𗀱", "𗽕"),
    ("𗃁", "合编首行 A01.012", "𗁡", "𘁂"),
    ("𗃁", "合编次行 A01.012", "𗀱", "𗾥"),
]


def table(path, sep="\t"):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        yield from csv.reader(f, delimiter=sep)


def check_sources(paths, facts, cases):
    ids, source, phon = paths
    leaves = {x: "".join(y for y in s if ord(y) >= 0x18800)
              for _, x, s in table(ids) if x in facts}
    indices = {chr(int(r[0][2:], 16)): r[2] for r in table(source)
               if len(r) == 3 and r[1] == "kTGT_RSUnicode"}
    readings, rows = defaultdict(list), Counter()
    for r in list(table(phon, ","))[1:]:
        x = r[1]
        readings[x].append(tuple(r[22:24]))
        for col, name in ((27, "文海"), (35, "合编首行"), (37, "合编次行")):
            loc = name + " " + r[21 if col == 27 else 33]
            rows[x, loc, r[col], r[col + 1]] += 1
    for x, (index, seq, rhyme, tone) in facts.items():
        assert (index, seq) == (indices[x], leaves[x]), x
        if rhyme:
            assert readings[x] == [(rhyme, tone)], x
    missing = Counter(cases) - rows
    assert not missing, missing
    print("所引字形、检字号、韵调和反切均与给定源表相符。")


def subsequence(part, full):
    """逐件向前读取，允许跳过，禁止倒序或重复利用同一位置。"""
    it = iter(full)
    return all(c in it for c in part)


def assignments(z, upper, lower, count):
    """穷举不为空的两组位置。各组的内部顺序均按原字保留。"""
    for mask in range(1, (1 << len(z)) - 1):
        count["全部"] += 1
        a = "".join(c for i, c in enumerate(z) if mask & (1 << i))
        b = "".join(c for i, c in enumerate(z) if not mask & (1 << i))
        ordered = mask == (1 << len(a)) - 1
        count["前后"] += int(ordered)
        if subsequence(a, upper) and subsequence(b, lower):
            if not ordered:
                yield "交错", a, b
            elif a in upper and b in lower:
                yield "连续", a, b
            else:
                yield "隔取", a, b


def index_check(facts, x, u, v):
    """检号 r 从 1 开始。上字主检件对首件，或下字主检件对末件。"""
    def main_part(y):
        return chr(0x18800 + int(facts[y][0].split(".")[0]) - 1)

    z = facts[x][1]
    assert len(z) >= 2
    first, last = z[0] == main_part(u), z[-1] == main_part(v)
    complete = []
    if first and z[1:] in facts[v][1]:
        complete.append(("上", z[0], z[1:]))
    if last and z[:-1] in facts[u][1]:
        complete.append(("下", z[:-1], z[-1]))
    return first or last, complete


def main():
    data = list(table(BASE / "fanqie.tsv"))[1:]
    raw = list(table(BASE / "phonetic.tsv"))[1:]
    facts = {x: tuple(values) for x, *values in raw}
    assert len(raw) == len(facts) == 615
    assert set(facts) == {w for x, _, u, v, _ in data for w in (x, u, v)}
    assert not set(facts).intersection(EXTRA)
    facts.update(EXTRA)
    if len(sys.argv) == 4:
        check_sources(sys.argv[1:], facts, [tuple(t[:4]) for t in data] + CONTROLS)
    elif len(sys.argv) != 1:
        sys.exit("用法：python scripts/fan.py [TangutIDS.txt TangutSources.txt rhyme.csv]")

    status = {x: label for x, _, label, *_ in list(table(BASE / "inventory.tsv"))[1:]}
    cases = []
    for x, loc, u, v, allowed in data:
        ok = all(status[q] == "纳入" for q in (x, u, v))
        assert int(allowed) == int(ok), (x, loc)
        if ok:
            cases.append((x, loc, u, v))
    size = len(data), len({t[0] for t in data})
    usable = len(cases), len({t[0] for t in cases}), len({(x, u, v) for x, _, u, v in cases})
    assert size == (348, 228) and usable == (343, 225, 298)
    print("反切 %d 行、%d 字。可比 %d 行、%d 字，按目标与上下字去重为 %d 组。" % (*size, *usable))

    masks, direct, indices = Counter(), [], []
    one_side = 0
    for x, loc, u, v in cases:
        for kind, a, b in assignments(facts[x][1], facts[u][1], facts[v][1], masks):
            direct.append((x, loc, u, v, kind, a, b))
        any_hit, pairs = index_check(facts, x, u, v)
        one_side += int(any_hit)
        indices.extend((x, loc, u, v, *pair) for pair in pairs)
    assert masks == {"全部": 1618, "前后": 534}
    assert direct == [("𗖯", "文海 Z.20.142", "𗖛", "𗶴", "隔取", "𘡒", "𘣘𘡯")]
    assert one_side == 11
    assert indices == [
        ("𘜊", "合编首行 A01.023", "𘜉", "𘋮", "上", "𘪎", "𘦛"),
        ("𘜋", "合编首行 A01.014", "𘜉", "𗶕", "上", "𘪎", "𘧩"),
    ]
    print("非空二分 {全部} 次，其中上前下后 {前后} 次。连续 0，隔取 1，交错 0。".format(**masks))
    for x, loc, u, v, kind, a, b in direct:
        print(f"  {x} {loc} {u}{v} {kind} {a}＋{b}")
    print(f"主检件至少合一端 {one_side} 行。另一端连续可取 {len(indices)} 行。")
    for x, loc, u, v, side, a, b in indices:
        print(f"  {x} {loc} {u}{v} {side}字主检件，{a}＋{b}")

    print("综合韵／声调比较。最后四行是独立列出的对照，未计入上列总数。")
    for x, loc, u, v in [t for t in cases if t[0] in "𗖯𘜊𘜋"] + CONTROLS:
        _, pairs = index_check(facts, x, u, v)
        assert bool(pairs) == (x in "𘜊𘜋𘜌" and loc.startswith("合编首行"))
        target, lower = facts[x][2:], facts[v][2:]
        assert (target == lower) == (x != "𗖯")
        label = "主检件可拼全" if pairs else "主检件未拼全"
        print(f"  {loc} {x} {'/'.join(target)} ← {u}{v} 下字 {'/'.join(lower)}  {label}")
    print("𗶴 声调栏 0，未据此判定调类。检字号、复形与读音均不能单独证明造字先后。")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
