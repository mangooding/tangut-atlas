"""Cases where graphic replaceability and written usage can be compared."""
from twig12 import B,read,check,chars,G
from collections import Counter
import argparse

EX=[
('𗈖','共件','𘣫','𗹑𗹏𗹒','正、悖、政','词10603、10568及刻①12B33b','共一件即可恢复十九字，不能同释为责骂。'),
('𘓧','共件','𘧛','𘓦','幸与悟','N4522 页612；刻①68A31a','形可由悟省一画另取六码，仍无同词或同段证。'),
('𗫘','共件','𘡩𘧀','𗫗','末两件','禁字试验与第十二轮少证表','只牵连一字，未能由供形推义。'),
('𘖂','共件','𘤘𘠴','𗅠𗌝𘙦𗫕𘎜','獐、牛等十三字','俄影34.B16a.29、碑65、词8964','与牛合禁才有阻碍，不能将十三字一律归为兽名。'),
('𗃡','表音','𘠈𘠶','𗃵','冠与宫','词635、638、667、669，四栏同音','也可能取覆盖义。'),
('𗲾','表音','𘢺𘠡','𗐾','猿与宋、孙','词1183、3144、3145，明切20.262','整字与增件并存，注字不能用来定先后。'),
('𘛦','表音','𘦁','𗫈𗦖','朝夕、今、宫','词13411、4182、4486，明切47.272','前二字同切同音，宫异读。'),
('𘞈','表音','𘪽𘫵','𗟓','田单、丹阳','词12761、12779、5348、17973','两字共承31.113，读音和用法可合，不能定谁先谁后。'),
('𗌝','表音','𘣍𘤘𘠴','𘙦','龟、角等','词2293、12056、465，四栏同音','共末三件也见于异读的荡漾用字。'),
('𗙀','表意','𘠬','𗼧','赏、赐','瓜州残款、《立》⑤15B5b','牵连关系由帝敕的试案引入。'),
('𗍠','表意','𘨊','𗙏','琴与声','词2486，碑10','两字可以连用，共件仍可由声入琴。'),
('𘙰','表意','𘨻𘦜','𗴮','同与类','词9761、16972','两序均有，同词不能定向。'),
('𘅙','表意','𘫿𘡤','𘅤','迹与书写','词16139、2879，俄藏4597署职','两字李音只差声调，亦有声音联系。'),
('𘕕','表意','𘦅','𘖻','三与三棱镞','碑5、木牌开工日、词18265','按词义反看禁字次序的一说，所据含汉译。')]
def run(save):
    g={r['字']:r for r in read('gate12')}
    assert B=={x for x,r in g.items()if r['今有牵连无式']=='1'}
    assert all(g[x]['牵连字']==G[x]['牵连字']for x in B)
    rows=[]
    for x,k,q,others,m,e,n in EX:
        assert q in g[x]['构件序']and all(q in g[y]['构件序'] for y in others)
        rows.append([x,k,q,others,m,e,n,g[x]['见组'],g[x]['最少解'],int(x in B)])
    check('roots12','字 试分 共形 参字 所指 依据 限制 见组 最少解 入72',rows,save)
    cycles=read('twelfth_cycles')[-1]['选法共有先后'].split()
    check('roots12_order','甲 乙 必经同向 必经逆向 甲见 乙见',[[x,y,int(x in g[y]['须经字']),int(y in g[x]['须经字']),g[x]['见组'],g[y]['见组']]for x,y in cycles],save)
    print(Counter(t[1]for t in EX),[x+y for x,y in cycles if x in g[y]['须经字']])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    run(p.parse_args().write)
