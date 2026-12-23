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
    "ways20 route20 date20_heads reverse20 ring19_heads reverse19 unlock19_heads burn19_heads role19 eighteenth gate18 gate18_order gate18_pairs root18 small18_order small18_forms family18_heads family18_full family18_join "
    "seventeenth gate17 gate17_order gate17_pairs solo17 swap17 family17_heads frames17_order frames17_groups "
    "sixteenth gate16 gate16_order chain16_order gate16_pairs pieces16_unique hand16_solo role16_roots pieces16_order return16_order pieces16_pairs "
    "fifteenth gate15 gate15_order reduce15_seed reduce15_order three15_parts role15_at "
    "fourteenth gate14 gate14_order return14 carry14_roles carry14_order prior14_groups colophon14_at "
    "thirteenth gate13 gate13_order witness13_at witness13_roles bundle13_roots bundle13_joint epoch13_reverse "
    "twelfth gate12 joint12 contrary12 twig12_roots roots12 ink12 "
    "eleventh gate11 gua11_path ms11 origins11 "
    "tenth early10 tenth_order early10_basis tenth_swaps "
    "seed_order seed_status ninth_gaps ninth ninth_order ninth_required motives_cases minor9_cases redivide_cases indica_cases motives_near "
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
    featured = {'ways20':'第二十轮 · 十四字试排','route20':'5,989 字 · 两套推导逐轮表','cycle20_summary':'六字三十二法与七组取舍','route20_cases':'九种新取法的 512 个子集','route20_min':'最少改七处的两案','route20_swap':'单取平定与独去平定','ways20_three':'碾压、设置和摆正','phon20_axes':'按加件方位比全音与共切','phon20_old':'文海取整及反取','hard20_cold':'未释字和寒、冬、冰','hard20_group':'幸、悟与喜、甘','early20_plate':'1149 年后序五处字位','date20':'各组先见与最少给字','date20_heads':'5,989 字 · 实见和须经','reverse20':'兼静后二十八对逆见','joint20':'极小联合阻断','reverse20_cases':'两组三字合禁','reverse20_poly':'三十二处限制的所有取舍','triple19_cases':'三字合禁 · 凉州碑 𗡼','ring19_heads':'第十九轮 · 十六字互待','burn19_cases':'烧糊与四个反例','burn19_keys':'六字三十二法','ring19':'七字六十四法','unlock19_heads':'圈外取形与原案互校','reverse19':'二十九对逆见','reverse19_groups':'十八个迟见的字','time19':'契年与分组先后','role19':'全形入字与共切','hard19_cut':'冬草合音对照','hard19_first':'幸 · 首九笔相同的四十八对','late19_options':'七种宽取与别解','early19_sources':'大安钱、印背与黑水城契','eighteenth':'第十八轮 · 八字考按','hard18_hold':'𗀦 · 撤段复验','hard18_front':'幸 · 七对分调','hand18_parts':'杂字列件与例字','family18_position':'冷、知、草去例后再检','family18_full':'整组同切同音的七组','root18':'二十八字与整作旁','small18_order':'选形后四轮推演','root18_path':'乐字八种起点','gate18':'十七订取件谱','date18':'纪年顺逆','seventeenth':'第十七轮 · 21 字考按','roots17':'两份起字表的交集','roots17_ban':'虫和类 · 阶段试禁','roots17_insect':'虫字一族','roots17_stele':'白 · 六个碑字','hard17_luck':'幸 · 切字与调类','family17_heads':'四组共切字','family17_hold':'遮一字试读','frames17_order':'保留层次的逐轮取形','frames17_groups':'83 组补段','solo17':'107 个独件','swap17':'异写同时替换','hand17_hits':'刻本及写本的字位','date17':'月诗刻款与先见','gate17_order':'十六订谱 · 书证先后','gate17_pairs':'两订谱的依赖','return17_seed':'632 个出处','sixteenth':'第十六轮 · 33 字考按','rare16_luck':'幸 · 大幸的对照','other16_orders':'配 · 三切字六种取法','pieces16_unique':'355 独见段逐一比对','pieces16_pairs':'受阻十四组的双件','pieces16_order':'纯形逐轮推导','role16_roots':'二十八个单件字','role16_at':'同切、同音和同义','return16_seed':'637 个出处的给法','return16_order':'69 整字和 568 段','gate16':'十五订谱 · 5,989 字','gate16_order':'四组文献先见','chain16':'草名供者的对照','chain16_order':'换供者后依序推演','hand16_solo':'锦合辞中的独见段出处','date16':'按纪年分组','fifteenth':'第十五轮 · 46 字考按','rare15_luck':'幸 · 音证归栏','rare15_lower':'悟 · 七处反切下字','reduce15_seed':'643 个起点的整字与形段','reduce15_order':'68 整字和 575 段的逐字推导','reduce15':'撤案后能否推通','three15_order':'长形先写，短形另拼','three15_reverse':'长形先写，三字径省','three15_parts':'三字分供六个长形','date15':'先见顺序和起字下限','role15_at':'形段的位置与音义','hand15_pieces':'《碎金》残页的正文位置','gate15':'十四订谱 · 5,989 字','gate15_order':'四组先见下的逐字推导','fourteenth':'第十四轮 · 59 字考按','rare14_luck':'幸的字书记录','twins14':'悟与幸 · 35 组对照','tail14':'幸的两个末件','return14':'能否写回 53 字','carry14_order':'595 整字和 49 形段的逐字推演','carry14_roles':'53 旧段的音义关系','prior14_groups':'逆见 14 组，局部与整形','gate14':'十三订谱 · 5,989 字','gate14_order':'十三订依四组先见推演','colophon14_at':'《同义》题记与《碎金》署名','catalog14_diff':'俄藏 6382 两目异读','thirteenth':'第十三轮 · 77 字考按','rare13_luck':'幸 · 十词五句','gate13':'十二订谱 · 5,989 字','gate13_order':'依文献次序推演 · 5,989 字','epoch13_reverse':'16 对逆见与 14 组','bundle13_roots':'整批替换 53 字','gate13_joint':'60 项合禁复核','witness13_roles':'初文与共件','permute13':'四组材料的二十四种排列','twelfth':'第十二轮 · 95 字考按','spot12_notes':'少证 15 字','contrary12':'16 对逆见逐对考按','joint12':'112 字 · 两字合禁','twig12_roots':'72 字 · 形段代用','gate12':'5,989 字 · 第十二轮','roots12':'表意、表音与共件十四组','ink12':'押上文字、契尾与题名','lock12_family':'十三个共尾字',
                'eleventh':'第十一轮 · 117 字考按','hard11_rare':'8 个少证字的补按','gap11_scan':'笔形与构件复查','gua11_sound':'瓜州司名与反切','origins11':'初文与共件 · 11 组','gate11':'5,989 字 · 禁字与必经','gate11_pairs':'取法变动与必经关系','gua11_compare':'必经与先见逐对比较','ms11':'英藏对音与草书位置',
                'tenth':'第十轮 · 137 字复核','rare10_notes':'少证 19 字逐字考按','early10':'5,989 字 · 书证与推导','early10_basis':'表意、表音与构件例证','early10_gua':'瓜州所缺三字与三套取法','tenth_order':'409 字 · 第十轮次序','tenth_swaps':'逐一换去的 39 字','early10_sensitivity':'取件先后与材料取舍',
                'seed_status':'五法逐字对勘 · 389 字恒取','seed_order':'5,989 字 · 最少起字及推导','seed_blocks':'起字下限与选择表','seed_modes':'五种规则的最少起字','ninth_gaps':'137 字所缺的形段和供字','ninth_fixed':'全表必含的供字','ninth_control':'原对与形段对照','ninth':'第九轮 · 171 字','ninth_order':'409 字 · 第九轮次序','minor9_notes':'旁证最少的 22 字','motives_audit':'能拼全的 122 字','redivide_scan':'须重分的 49 字','indica_frames':'释中三字依次取件','indica_lines':'梵夏对读与长注','ninth_required':'三十二种条件的先后关系','indica_compete':'六对供字的竞争者','ninth_bypass':'能否从上一层直取','ninth_keys':'起点逐解','ninth_modes':'五项条件逐一取舍','eighth':'第八轮 · 207 字','order_full':'第八轮 · 取件顺序','order_required':'八解所需的先后','order_modes':'三类旁证逐项检验','order_cross':'原来三十二解的去留','order_keys':'全部起点组合','lineage_split':'拆一字的两件分用','lineage_sanskrit':'梵语换末','lineage_loops':'五对互借的书证','lineage_locations':'凉州碑与掌中珠','scarce_notes':'少证 28 字考按','lineage_segments':'207 字全部分界','seventh':'第七轮 · 239 字','strata':'第七轮取件层次','anchors':'五对互借 · 全部选法','suppliers':'供字与替换','few_notes':'少证 32 字考按','tone_seed':'六字音表','tone_test':'六字以外的检验','word_abb':'叠词与共尾','palm_edits':'掌中珠校记','palm_pairs':'同注异字','sixth':'第六轮 · 283 字','least':'旁证最少的 38 字','conditional':'四字与六字的分层检验','crossings':'三栏声韵对读','paired_words':'双字同加','fifth':'第五轮 · 294 字','forty':'旁证最少的 40 字','basis':'基础字与构件',
                'inventory':'总字目','bridges':'取件试案','offset_examples':'前后加件'}
    template = Path(__file__).with_name('tables.html').read_text('utf8')
    front, back = template.split('<!--DATA-->')
    # Stream one table at a time and never truncate a working copy on failure.
    temp = ROOT / 'tables.html.tmp'
    keys = list(featured)+sorted(p.stem for p in (ROOT/'data').glob('*.tsv') if p.stem not in featured)
    with temp.open('w', encoding='utf8', newline='\n') as out:
        out.write(front+'{')
        for i,k in enumerate(keys):
            with (ROOT/'data'/(k+'.tsv')).open(encoding='utf-8-sig',newline='') as f:
                grid = list(csv.reader(f,delimiter='\t'))
            assert grid and all(len(r)==len(grid[0]) for r in grid), k
            row = [featured.get(k,names.get(k,'附表')),grid]
            out.write((',' if i else '')+json.dumps(k)+':')
            out.write(json.dumps(row,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'))
        out.write('}'+back)
    temp.replace(ROOT/'tables.html')
    assert len(data['reverse19'])==29==len({r[1] for r in data['reverse19']})
    assert len(data['route20']) == 11978
    for label in ('无年代','后序纸券'):
        assert {r[1] for r in data['route20'] if r[0]==label} == {r[0] for r in data['date20_heads']}
    for name, n in [('ways20',14),('date20_heads',5989),('reverse20',17),('ring19_heads',16),('burn19_heads',18),('reverse19',18),('unlock19_heads',16),('role19',39),('eighteenth',8),('gate18',5989),('gate18_order',5989),('root18',28),('small18_order',5989),('small18_forms',200),('family18_heads',14),('seventeenth',21),('gate17',5989),('frames17_order',5989),('family17_heads',14),('solo17',107),('gate17_order',5989),('sixteenth',33),('gate16',5989),('gate16_order',5989),('chain16_order',5989),('pieces16_unique',355),('role16_roots',28),('pieces16_order',5989),('return16_order',5989),('fifteenth',46),('gate15',5989),('gate15_order',5989),('reduce15_seed',643),('reduce15_order',5989),('fourteenth',59),('gate14',5989),('gate14_order',5989),('return14',53),('carry14_roles',53),('carry14_order',5989),('thirteenth',77),('gate13',5989),('gate13_order',5989),('bundle13_roots',53),('witness13_roles',14),('twelfth',95),('gate12',5989),('joint12',112),('twig12_roots',72),('roots12',14),('ink12',56),('eleventh',117),('gate11',5989),('gua11_path',5989),('ms11',297),('origins11',11),('tenth',137),('early10',5989),('tenth_order',409),('early10_basis',10),('tenth_swaps',39),('seed_status',5989), ('seed_order',5989), ('ninth_gaps',137), ('inventory', 6177), ('review', 409), ('proposals', 24), ('control', 90), ('recheck', 385), ('third', 336), ('judgments', 32), ('basis', 75), ('ninth',171), ('ninth_order',409), ('eighth',207), ('order_full',409), ('seventh', 239), ('few_notes', 32), ('sixth', 283), ('least', 38), ('fifth', 294), ('forty', 40), ('strokes', 40), ('fourth', 304), ('rare_notes', 45)]:
        if len({r[0] for r in data[name]}) != n:
            raise ValueError(f'Check {name} and update the edition counts')
    src = Path(__file__).with_name('viewer.html').read_text('utf-8-sig')
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    temp = ROOT / 'index.html.tmp'
    temp.write_text(src.replace('<!--TABLES-->', payload), encoding='utf-8', newline='\n')
    temp.replace(ROOT / 'index.html')


if __name__ == '__main__':
    build()
