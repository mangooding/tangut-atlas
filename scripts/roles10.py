"""Check the role comparison and the dependence of witness order on the Pearl columns."""
import argparse
from collections import Counter
from tenth import read,check,CORE,D

ROLES=[
 ('𗙏','表意','𘡢','声','𗙀𗙅','瓜州纪年用𗙀。碑段10有𗙏。刻①87A62b从鼻、语、音释哼。','年号中的赐字也有此件。不能逐处读为声。'),
 ('𗼻','表意','𘤆','地、地名','𗉔𗽝','瓜州二字与地字共件。文海①26A42b明称地名。','瓜州二字同见，并无先后。'),
 ('𘇹','表意','𘥖','线与编织','𘈀𘈂𘑯','刻①35B11a释线。词299、12167两种毛线，前字也共享𘤕。','同件又见于女儿及姻亲字。'),
 ('𘛉','构件','𘩡','器物','𘛆𘛈𘛇','刻①42B52a以器释桶。词3903汤桶、5157木檻、17219器皿。','本件尚见于非器物字。'),
 ('𘜦','构件','𘪘','急缓','𗇜𘜨𗙜𘜧','词17465、17466的四字共件，各词内两字又互释。','另有缓慢，不能把此件恒训为快。'),
 ('𗷭','构件','𘣟','两组记音字的共件','𗷲𗵧','合编A11.051、A12.141。两切下字逐次相同。','在全表有一百字用，不能一律释金属。'),
 ('𗽝','表音','𘤆𘩩','记瓜、寡之音','𗉔𘝸','瓜州司名，掌中珠11.2.1、19.5.3左注。','全字记音与末件是否表韵分开判断。'),
 ('𗍫','表意','𘠭𘥜','数二','𗯇','瓜州年款残文存二。碑段17。掌中珠14.5.1。','根下二的省合只能据释语推想。'),
 ('𗰭','表意','𘠛𘠛𘠒𘡃𘠁𘡃','日数中的十','𗰗','碑段17、27，拜寺沟F065开工日。','两字读音不同。不能据件数多寡排列。'),
 ('𘀮','表音','𘤕𘣃𘠢','同音字的异写参照','𘅈𗿓','West校订索引3932、5997、2240。前后两号在韵表同切。','不能给中间的5997移补原书反切。')
]


def run(save):
    letters={r['字']:r for r in read('early10')}
    check('early10_basis','字 类型 据形 所拟 参照 依据 限制 所检先见组 新法必给',
          [[*v,letters[v[0]]['首见组'],letters[v[0]]['新383']]for v in ROLES],save)
    assert Counter(letters[x]['首见组']for x in CORE)=={'瓜':1,'碑':43,'珠':70,'':275}
    assert sum(bool(letters[x]['首见组'])for x in CORE-D)==114
    rows=[]
    for kind in ['原对','例一','新案','前六对']:
        data=[r for r in read('early10_pairs')if r['组']==kind]
        for pick in ['四组','去左注','去珠']:
            def mark(x):
                if x not in letters:return -1
                t=letters[x]
                first=t['首见组']
                if first=='珠':
                    if pick=='去珠' or (pick=='去左注' and not (t['珠正文夏词'] or t['珠俄影夏词'])):return 0
                return ' 瓜碑牌珠'.index(first or ' ')
            cf=Counter()
            for t in data:
                i,j=mark(t['供字']),mark(t['本字'])
                tag=('供字表外' if i<0 else '皆缺' if i==j==0 else '仅本' if i==0 else
                     '仅供' if j==0 else '同组' if i==j else '供先见' if i<j else '本先见')
                if pick=='四组':assert tag==t['关系']
                cf[tag]+=1
            rows.append([kind,pick,*[cf[v]for v in '供先见 本先见 同组 仅供 仅本 皆缺 供字表外'.split()]])
    check('early10_sensitivity','据表 取材 供先见 本先见 同组 仅供 仅本 皆缺 供字表外',rows,save)
    print(rows[:3])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    run(p.parse_args().write)
