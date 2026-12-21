from lineage import *
from typeface import index,shape,pathdata
import html,base64
names="""𗃎坚固 𗔹姓氏 𗲽拔出 𗟖菜名 𗄊全 𗩾极 𘑽转动 𗍱二 𗄭聚集 𗑈击 𗽐面积单位 𗆇医治 𗅁内 𗅦怒 𗆀盐 𗆔纪律 𗆕内脏 𗆦凹 𗋅混合 𗦬通常 𗊪国 𗌄骨 𗨴译音 𗵓宽 𗌽助词 𗑮小碟 𗛞树名 𗧢匈奴 𗎍厌 𗎖苦 𗛦菜名 𗇳厌恶 𗎃憎恶 𗇣憎恶 𗦠憎恶 𘗻憎恶 𗖊派遣 𗗀憔悴 𗗁羞愧 𗒍解决 𗗚海 𗒔姓氏 𗜋海棠 𗙯背 𗧥长 𘍈狂 𘘂恒久 𗚐柳 𗻮树名 𘇊壮丽 𗋲洗 𗩁柳 𗰱发生 𗜇木名 𗨣约定 𗼰地名 𗚕树名 𗺲蒺藜 𗾇痴 𗚪遣 𗾸疾病 𗿍鸟名 𗾈贤能 𗃤救济 𗦴煤 𗾡蜂 𗂖袋 𗿴乳头 𗲢虫 𘀈土 𗩙姓氏 𘀔蒲 𘀊姓氏 𗜯葡萄 𘀛污 𘀎暗 𗌈混乱 𗝥树 𗕭愚 𗪙俗 𗿵姓氏 𘂂神 𗌘酥油 𗞓樱桃 𗏼送回 𘇜姓氏 𘇝二 𘇞毛皮 𗣵姓氏 𘉟迫使 𘉡力 𘉣爱 𘉢威严 𘍕译音 𘎔弓 𗝫树名 𘎙姓氏 𘔥鹦鹉 𗎗寒 𗔵姓氏 𗗒地 𗟐橘 𘖆唱 𘖇礼仪 𘖈经历 𘘤皮 𗚴树名 𘘬酒 𘛣译音 𗞔香 𗶯御车
𗢨人 𗹭高 𘂆亦 𘃙独 𘇥跛 𘇰老 𘉋八 𘉝驱赶 𘋝梯 𘌂贡献 𘌢带 𘍐劳苦 𘍝圆 𘔧座 𘕰树 𘗐助词 𘗤五 𘙬虫 𘛵末 𘝣浊 𘝨时 𘝻姓氏 𘞆薄 𘞝唆使
𗘋七甲 𗘎七乙 𗘍青 𗋯湿 𗘘彩帛 𗒹七 𗸨七 𗢯舌 𗉼淡 𗗘甜 𗋔甜 𗋮蜜 𗗠舔 𗤰酸／醋 𗒴酿制 𘌍酒曲 𗗕变 𗗖菠菜 𗗡不净 𘄱译音 𗎄露 𗎆雪 𗎇背骨 𗎋不净 𗑂膜 𗎑雹 𗎓寒 𗎊腊月 𗎒寒 𗈋冬
𗍣折断 𗧤折下 𘗋切割 𗃏切割 𗢬聚积 𗰞暗 𗓰深 𗽼洞 𗰓如何 𗀀毒 𗚑树名 𗩄姓氏 𗇡夜更 𘄉暗 𗔣译音 𘗌甲胄 𘍞圆 𗜂园 𘍵悟 𘍺晓 𗫈今晨 𗢺前 𗶠坐 𗣛高姓 𗅋不 𗉖薄 𗄳厚 𘙮白 𗵒金 𘂲银 𘈩一 𗍫二 𘕕三 𗥃四 𗏁五 𗤁六 𗢭九 𗰗十 𗰭十 𗬕暗 𘚶风 𗗑居住 𗻵葱 𘔤暗 𗁃切 𗁟宝物 𗴿祈祷 𘀵行礼 𘙅腰带 𗧓我 𗍳你 𗣕人 𗸦人 𗮐乞求 𗁅手 𘌞秋 𗚳"""
cn={w[0]:w[1:] for w in names.split() if len(w)>1}
cn.update({'𘎢':'打击','𘏨':'宝','𘔭':'钱','𘔪':'安静','𗵐':'安','𘜶':'大'})
assert all(x in IDS for x in cn)
def key(x):
    return (0 if x=='𘔥' else 1 if x in both3 else 2 if x in all3 else 3 if x in rank[2] else 4 if x in valid and N[x]==1 else 5,ord(x))
def dataset():
    nodes=[]
    for x,s in sorted(IDS.items(),key=lambda p:key(p[0])):
        status=bad.get(x,'') or ('异体待比' if x in var else '拆分重合' if x in dups else '')
        nodes.append([x,s,sc(x),','.join(L(x)),cn.get(x,''),reading(x),tong(x),where(x),pos(x),
            W[x][0]['via'] if len(W[x])==1 else '',status,''.join(var.get(x,[])),
            N.get(x,0),sum(1<<j for j in range(3) if x in rank[j]),sum(1<<j for j in range(3) if x in both[j]),
            ','.join(sorted(set(r[9] for r in R[x] if r[9]))),int(x not in index)])
    def side(v):
        c,op,i,state=v
        return [c,('左右'[int(i>0)] if op in '⿰⿲' else '上下'[int(i>0)] if op in '⿱⿳' else '内' if i else '外') if op!='⿻' else '叠',state]
    edges=[[x,y,*side(v)] for (x,y),v in sorted(E.items())]
    return dict(nodes=nodes,edges=edges,swap=swap)
def diagnostics():
    assert len(IDS)==6169 and len(valid)==5989 and len(E)==2327
    assert all(x in cn for x in rank[2]|{x for x in valid if N[x]==1})
    assert all(y in cn for x in rank[2] for y in signals(x))
    assert all(y in valid and N[y]==N[x]+1 for x,y in E)
    assert all(x in valid and y in valid and toneq(x,y) for x,y in swap)
    assert all(str(v) for v in IDS.values())
    assert len(both3)==5 and len(all3)==11 and len(rank[2])==27
    assert len(twosound)==4 and len(two)==686
    assert {x for x in valid if x not in index}=={chr(i) for i in range(0x18D09,0x18D21)}
    assert all(not(set(leaves(x))-set(index)) for x in IDS)
    print('indexed',len(IDS),'Chinese keywords',len(cn),'connected',len(set(c for p in list(E)+swap for c in p)))
def through_four():
    diagnostics()
    s=(base/'atlas.in').read_text(encoding='utf8')
    from integrate import page
    records=dataset()
    s=page(s,records)
    from third import latest
    s=latest(s,records)
    from fourth import rev4
    s=rev4(s,records)
    return s,records

def build():
    from marked import marked
    s,records=through_four()
    from fifth import rev5
    s=rev5(s,records)
    s=s.replace('@@FIG@@',marked()).replace('@@DATA@@',json.dumps(records,ensure_ascii=False,separators=(',',':')))
    s=s.replace('@@FONT@@',base64.b64encode((base/'font.ttf').read_bytes()).decode('ascii'))
    s=s.replace('@@OFL@@',html.escape((base/'OFL.txt').read_text(encoding='utf8')))
    hashes='\n'.join(f'{hashlib.sha256((base/f).read_bytes()).hexdigest()}  {f}' for f in ['TangutIDS.txt','rhyme.csv','sup.json.gz','ids.json.gz','entries.json.gz','wenhai.json.gz','xh.txt'])
    s=s.replace('@@SOURCE@@',html.escape((base/'lineage.py').read_text(encoding='utf8'))).replace('@@HASH@@',hashes)
    assert '@@' not in s
    dest=base.parent/'西夏文造字谱.html'
    dest.write_text(s,encoding='utf8')
    print(dest.name,dest.stat().st_size)
if __name__=='__main__':build()
