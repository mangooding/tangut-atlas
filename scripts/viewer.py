"""Build the offline atlas with Python 3.10+ and the public TSV files only."""
from pathlib import Path
import csv
import re
import json

ROOT = Path(__file__).resolve().parents[1]
TABLES = (
    "inventory addition substitution near review proposals control "
    "cuts fanqie heads related palm_refs witness recheck sound_pairs word_pairs variants unplaced basis "
    "third joins changes judgments onsets series lost recut smallsets rime_sets "
    "fourth fourth_pairs fourth_reverse frames rare_index rare_notes squares tails family_test middle_test "
    "fifth forty bridges supplement strokes spellings contexts corner offset_examples labials repairs sixth least links traces flips crossings paired_words roots seventh few_notes tone_seed tone_cases word_cases strata suppliers "
    "eighth order_full lineage_routes lineage_locations resound_cases lexeme_cases scarce_cases lineage_cases"
).split()


def rows(name):
    with (ROOT / 'data' / (name + '.tsv')).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.reader(f, delimiter='\t')
        size = len(next(reader))
        for row in reader:
            if len(row) != size:
                raise ValueError(f'Check {name} line {reader.line_num}')
            yield row


def build():
    data = {name: list(rows(name)) for name in TABLES}
    docs = (ROOT/'data'/'README.md').read_text('utf8')
    names = {k:t.strip('。')[:24] for k,t in re.findall(
        r'\]\((\w+)\.tsv\) *\|[^|]+\| *([^|。\n]+)', docs)}
    featured = {'eighth':'第八轮 · 207 字','order_full':'四百零九字 · 取件顺序','order_required':'八解所需的先后','order_modes':'三类旁证逐项检验','order_cross':'原来三十二解的去留','order_keys':'全部起点组合','lineage_split':'拆一字的两件分用','lineage_sanskrit':'梵语换末','lineage_loops':'五对互借的书证','lineage_locations':'凉州碑与掌中珠','scarce_notes':'少证 28 字考按','lineage_segments':'207 字全部分界','seventh':'第七轮 · 239 字','strata':'第七轮取件层次','anchors':'五对互借 · 全部选法','suppliers':'供字与替换','few_notes':'少证 32 字考按','tone_seed':'六字音表','tone_test':'六字以外的检验','word_abb':'叠词与共尾','palm_edits':'掌中珠校记','palm_pairs':'同注异字','sixth':'第六轮 · 283 字','least':'旁证最少的 38 字','conditional':'四字与六字的分层检验','crossings':'三栏声韵对读','paired_words':'双字同加','fifth':'第五轮 · 294 字','forty':'旁证最少的 40 字','basis':'基础字与构件',
                'inventory':'总字目','bridges':'取件试案','offset_examples':'前后加件'}
    sheets = {}
    for k in list(featured)+sorted(p.stem for p in (ROOT/'data').glob('*.tsv') if p.stem not in featured):
        with (ROOT/'data'/(k+'.tsv')).open(encoding='utf-8-sig',newline='') as f:
            grid = list(csv.reader(f,delimiter='\t'))
        assert grid and all(len(r)==len(grid[0]) for r in grid), k
        sheets[k] = [featured.get(k,names.get(k,'附表')),grid]
    template = Path(__file__).with_name('tables.html').read_text('utf8')
    block = json.dumps(sheets,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    (ROOT/'tables.html').write_text(template.replace('<!--DATA-->',block),encoding='utf8',newline='\n')
    for name, n in [('inventory', 6177), ('review', 409), ('proposals', 24), ('control', 90), ('recheck', 385), ('third', 336), ('judgments', 32), ('basis', 65), ('eighth',207), ('order_full',409), ('seventh', 239), ('few_notes', 32), ('sixth', 283), ('least', 38), ('fifth', 294), ('forty', 40), ('strokes', 40), ('fourth', 304), ('rare_notes', 45)]:
        if len({r[0] for r in data[name]}) != n:
            raise ValueError(f'Check {name} and update the edition counts')
    src = Path(__file__).with_name('viewer.html').read_text('utf-8-sig')
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    (ROOT / 'index.html').write_text(src.replace('<!--TABLES-->', payload), encoding='utf-8', newline='\n')


if __name__ == '__main__':
    build()
