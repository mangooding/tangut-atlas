"""Candidate functions and agreement of the two independently defined tests."""
from collections import Counter
import argparse
from loss11 import check,read,chars,T
from gate11 import rules

# Examples motivated by word and manuscript evidence, not all mandatory starters.
CASES=[
('𗙀','表意','𘠬','赐、赏','𗼧','瓜州残款第二位，词936、4566，《立》⑤15B5b。','中件也见于别义字，删本次宽案，所需关系消失。'),
('𘒏','表意','𘧉𘣇','军、战事','𘒚','司名第三位，词711步兵、3885战败、5502胜败。','共首而异读。早见“军”不能证明“败”由它直接分化。'),
('𗦳','表音','𘢌𘡅','局部同音','𗩖𗧼𘁜','同切，前两件只在前三字相同。词418、7734、7485。','第四字同切而形异。不能按官称改写草书。'),
('𘝻','表音','𘪸','汉语对音','𗂧','词357靖郭君、1754典属国、1755丁固，《掌中珠》左注20.1.4、26.3.3。','国字与本字李栏各读不同。独用对音与入字表音分开判断。'),
('𗦻','表意','𘤅','名、姓','𗼣','词420国名，词11230宗姓，刻①89B12a。','据笔码截取，不能据此把同件都读为名。'),
('𘉋','表意','𘥷','数八','𘊝','凉州碑17，词13685八百、13678八十。','可据词中所指确定数义，是否先于百字未定。'),
('𘝣','表意','𘪰','浊、污','𘝤𗇻𗃓','词1816浊酒、1971污泥、2200水浊、17736秽浊。','另见涕字，不能通训为浊。'),
('𗈖','构件','𘣫','成系列的共件','𗹑𗹒𗹏','同件在正德与悖德两词并见。字头参李氏1555。','不宜以责骂释政，也不能据字族密度为本字拟音。'),
('𘂆','构件','𘤧','一件可独用','𘂤𗡱𗡶','Or.12380/1842 的05:20及05:11，另见3495的02:08。','共件不能推出同读。'),
('𘚿','表音','𘩞𘣩','姓氏用字','𗌰','拜寺沟F027尾行，词17173。','姓氏有音译，尚无证据分定各件的读音。'),
('𘓦','构件','𘧛','两字共首','𘓧','刻①68A31a，德行集第16条，异写F1537。','释义有别，仅供考察一组起字能否换位。')]
def run(save):
    a={r['字']:r for r in read('gate11')}
    manuscript={t['字']:t for t in read('ms11')}
    b=[]
    for x,k,p,g,ref,source,limit in CASES:
        t=a[x]
        assert p in t['构件序'] and set(ref)<=a.keys()
        c=manuscript.get(x,{})
        b.append([x,k,p,g,ref,t['最少解'],t['无式'],t['牵连数'],t['见组'],c.get('英藏位置',''),source,limit])
    check('origins11','字 试分 据形 所取 参看 最少解 无式 牵连数 见组 英藏 据例 限制',b,save)
    early=[]
    for x,t in a.items():
        if t['无式']=='1' and t['见组'] in ('瓜','碑'):
            early.append([x,t['构件序'],t['见组'],t['牵连数'],t['牵连字'],chars(set(t['牵连字'])&T.keys())])
    check('origins11_early','字 构件序 见组 牵连数 牵连字 第十一轮',early,save)
    q=read('eleventh_cycles')[-1]
    assert q['取法']=='全'
    ops=rules()
    order=[]
    for x,y in q['选法共有先后'].split():
        c,d=a[x],a[y]
        order.append([x,y,int(x in d['须经字']),int(y in c['须经字']),c['见组'],d['见组'],' '.join(ops.get(y,[])),int(d['无式'])])
    check('origins11_order','先字 后字 全表同向 全表逆向 先字见 后字见 全表另准式 后字无式',order,save)
    print('local',Counter((r[2],r[3])for r in order))
    print('early',len(early),'productive',sum(int(t[3])>0 for t in early))
    print('comparison',[(x,y)for x,y,u,v,*_ in order if u or v])

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    run(p.parse_args().write)
