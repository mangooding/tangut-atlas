"""Check the two registers of Tang.25, ode 3, against British Library Or.12380/226.
Only lexical keys, character locations and aggregate counts are distributed.
"""
import argparse
import re
from pathlib import Path

from hand16 import digest
from nucleus15 import U, read, check, chars
from revisit import inputs

POEM = 'https://wikisource.org/w/index.php?oldid=1186555'
SCROLL = 'https://www.babelstone.co.uk/Blog/2015/04/hundred-dharmas-of-mahayana.html'
FOLIOS = 'https://www.babelstone.co.uk/Publications/The_Ode_on_Monthly_Pleasures_SOAS_2013.pdf'
TRIO = '𗲚𗲛𗲰'


def stanzas(p):
    html = (p/'hand17o3.html').read_text('utf-8-sig')
    assert '1186555' in html and 'Tang.25' in html
    s = re.findall(r'<span class="Tangut"[^>]*>(.*?)</span>', html, re.S)
    assert len(s) == 34 and s[2] == '𗼑𗼑𗫉𗊱𘈩𗱊'
    # The last 𘃪 of the tail-title line is also repeated at the head of the
    # colophon in the web transcription. Count it only once (West 2013, p.10).
    assert s[31] == '𘘦𗞞𗫉𗐱' and s[32].endswith('　𘃪') and s[33][0] == '𘃪'
    part = s[3:31] + [s[33]]
    assert digest(part) == '7b4e1bfe2246704cb528aa4b9809e25dce6356681d87d80b6106757a69b16610'
    return part


def ode(p):
    """Return (1387 positions of verse including four opening lines, 15 of colophon)."""
    s = stanzas(p)
    return ''.join(s[:-1]), s[-1]


def scroll(p):
    page = (p/'hand17bl4.html').read_text('utf-8-sig')
    assert 'K.K.II.0284.l' in page
    tab = page.split('<caption>Transcription of Or.12380/226</caption>')[1].split('</table>')[0]
    left = [v.split('</td>')[0] for v in re.findall(r'<tr[^>]*>(.*?)</tr>', tab, re.S)]
    blocks = [''.join(c for c in v if 0x17000 <= ord(c) <= 0x18dff) for v in left]
    assert not any(blocks[:81]) and len(blocks) == 108
    assert digest(blocks[81:]) == '3de56f3a8151d7d2bedf61d44d88ca493f1e758bb17fd2c60f85324c4cd9e1b1'
    return blocks[81:]


def study(p, save):
    s, b = stanzas(p), scroll(p)
    work, end = ode(p)
    assert len(work) == 1387 and len(end) == 15 and len(''.join(b)) == 113
    assert work[354:358] == '𗲛𗝝𘘞𗳝' and work[426:428] == end[8:10] == '𗥃𗼑'
    # The manuscript list gives the units 4..9 in 14..19, the
    # decade sign in 20, and 1..4 in 21..24. Check against the six items.
    ten = b[6][1]
    nums = ''.join(t[2] for t in b[7:10]) + ''.join(t[1] for t in b[:6]) + ten
    assert nums == '𘈩𗍫𘕕𗥃𗏁𗤁𗒹𘉋𗢭𗰗'
    assert all(t[0] == ten for t in b[:6])
    assert all(t[:2] == nums[1]+ten for t in b[6:11]) and b[10][2] == nums[3]
    assert ''.join(t[0] for t in b[14:20]) == nums[:6]
    assert b[25][2] == '𘊝'
    meta = [
        ['hand17o3.html',digest(s),'俄藏唐25第3篇，起四句与十二月甲乙二十四段、尾款一段',
         '乾祐十六年四月刻款，纸本刷印年未定',POEM,FOLIOS+'#page=6'],
        ['hand17bl4.html',digest(b),'英藏Or.12380/226转录表首栏，自十四项至终字，含两个空行',
         '黑水城半草书残卷，无纪年',SCROLL,'']]
    check('hand17_sources','文件 所取文字散列 选段 年代 出处 对勘',meta,save)

    _,_,_,words,_ = inputs(p)
    index = {x['word']:(i,x['explanationCN']) for i,x in enumerate(words,1)}
    assert [index[end[a:b]][0] for a,b in [(1,3),(3,5),(5,7),(8,10),(11,14)]] == [12093,11288,9040,6732,2884]
    assert index[work[354:356]][0] == 9434
    months = []
    start = 1 + sum(map(len,s[:4]))
    def numbers(t):
        return ' '.join(str(nums.index(x)+1) if x in nums else '·' for x in t)
    for i in range(12):
        a, z = s[4+2*i:6+2*i]
        lhs, rhs = a[:4], z[:z.index('𗼑')+1]
        assert lhs[2:] == '𘘞𗳝' and len(rhs) == 2 + (i == 10)
        if 1 <= i <= 9:
            assert rhs[0] == nums[i]
        if i == 10:
            assert rhs[:2] == ten + nums[0]
        months.append([i+1,start,lhs,*index[lhs],numbers(lhs[:2]),
                       start+len(a),rhs,*index[rhs],numbers(rhs[:-1])])
        start += len(a) + len(z)
    assert start == len(work)+1 and [r[5] for r in months[7:11]] == ['2 4','4 5','2 5','5 6']
    check('hand17_months','月序 甲起格 甲月名 甲合编号 甲释 甲前两字对写本数词 乙起格 乙月名 乙合编号 乙释 乙月前对写本数词',months,save)

    pending = {r['字'] for r in read('sixteenth') if r['级别'] == '待证'}
    single = {r['字']:r['独件'] for r in read('pieces16_unique') if r['独件']}
    pairs = {c:r['组'] for r in read('pieces16_pairs') for c in r['成员']}
    assert len(pending) == 21 and len(single) == 85 and len(set(pairs.values())) == 14
    focus = pending | set(single) | set(pairs) | set('𘓦𘓧') | set(nums) | set("𗏭𗏵𗏸𗏖𗏣𗏺𗏽𗐀𘒶𘒷𘒸")
    names = ['起句'+str(i) for i in range(1,5)] + [str(i)+'月'+k for i in range(1,13) for k in '甲乙']
    hits, totals = [], []
    for title, rows, labels in [('月月乐诗',s[:-1],names),('月月乐诗款',[end],['跨6b1、6b2']),
                                ('百法本母',b,['转录表'+str(i) for i in range(81,108)])]:
        text = ''.join(rows)
        used = set(text)
        assert not used & (pending | set('𘓦𘓧𗲚𗲰'))
        totals.append([title,len(text),sum(x in U for x in text),len(used & U),chars(used-U),
                       chars(used & pending),chars(used & set('𘓦𘓧')),chars(used & set(TRIO)),
                       chars(used & single.keys()),chars(used & pairs.keys())])
        assert len(labels) == len(rows)
        offset = 0
        for label,row in zip(labels,rows):
            for j,x in enumerate(row,1):
                if x in focus:
                    hits.append([title,label,j,offset+j,x,f'U+{ord(x):X}',single.get(x,''),
                                 pairs.get(x,''),nums.index(x)+1 if x in nums else ''])
            offset += len(row)
    assert len(totals[0][-2]) == 16 and totals[0][-1] == '𗒹𗲛𗵅'
    assert totals[2][-2:] == ['𘊝','𗒹'] and work.count('𗲛') == 1
    check('hand17_counts','范围 格 本表格 本表字 表外字 待证二十一 幸悟 同切三字 独件八十五 双件组成员',totals,save)
    check('hand17_hits','范围 分段 段内格 范围内格 字 码 独件 双件组 同形数词',hits,save)
    print('Months:',len(months),'positions:',len(hits),'counts:',[r[:4] for r in totals])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:
        parser.error('Assertions required')
    args = parser.parse_args()
    study(args.inputs,args.write)
