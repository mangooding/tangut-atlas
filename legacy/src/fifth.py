from edition5 import *
import gzip
def read5(x):return (root/('fifth.'+x)).read_text('utf8')
def load5():
    ev=J('evidence5')
    ev['ctrl']=J('ctrl5')
    assert len(set(v[0] for v in ev['ctrl'])-F)==90
    assert Counter(v[4]for v in ev['ctrl'])=={'同序':10,'另解':5,'未拼出':75}
    assert Counter(v[4]for v in ev['ctrl'] if v[3] and ' ' not in v[3])=={'同序':5,'另解':4}
    assert set(ev['rec'])==F
    assert ev['null'][:2]==[150,21]
    # Preserve the actual text of each of the four columns. Do not conflate line breaks with lexical boundaries.
    gs=edition()
    lex={t['form']:t for t in json.load(gzip.open(root/'tdo5.gz'))}
    ev['zh']={x:' ｜ '.join(v['zh']) for x,v in lex.items() if v['zh'] and v['zh']!=['暫無解釋']}
    ev['mixed']=[x for x in ev['zh']if any(t['name']=='zh'for t in lex[x]['sources'])]
    assert len(ev['zh'])==6086 and sum(x in ev['zh']for x in F)==383
    assert not {x for x in ev['zh'] if D['cross'][x][1] in ['空释','无索引']}
    assert len(xy)==2914 and len(P)==16 and len(L)==2898
    assert all(k[-10:] in xy for k,*_ in P+L)
    ev['terms']=defaultdict(list);ev['at']=defaultdict(list)
    ev['raw']={k[-10:]:[l or '',r or 'preface',t,*xy[k[-10:]]]for k,_,l,r,t in P+L}
    for j,g in enumerate(gs):
        k=oldkey(g)
        for no in g['pins']:ev['at'][no].append(k)
        if k=='11.4.3':g['h']='';g['kinds']['h']='空';g['note']+='图上未见汉字注音，旧稿的方框撤去。'
        if k in ['14.4.4','14.4.5','24.3.3']:g['kinds']['h']='空'
        if k in ['14.4.4','14.4.5']:
            g['note']+='另见图44补遗表第十页第一行第四、五列。'
            g['wit'].append(link(next(v for v in ww if v['p']==31 and v['g']==g['g'])))
        if k=='35.4.2':g['h']='兒丁谷吟';g['kinds']['h']='校';g['note']+='第二字旁有细笔，暂作丁。'
        if k=='40.3.1':g['note']+='左注第二字旧读 𗬡，今据两份录文改用 𗙚。两字均能音写“頻”，须核形。'
        if k=='41.2.1':g['note']+='第三字今取 𗥃（四），与俄藏本及数词义均合。旧录 𗲬 暂撤。'
        if k=='41.4.3':g['note']+='新录末字 𘘦 与“悔”的词义不合。合编词典另指 𘙙，留作校勘，不定为通行字义。'
        if k=='12.1.2':g['note']+='汉字注音首字待识。'
        if k in ['33.1.4','33.1.5']:g['note']+='本图官名排列与俄藏录文次序不同，依汉义而非相邻条号对齐。'
        if k=='39.1.2':g['g']='送與公房'
        if k=='30.4.1':g['kinds']['g']='题'
        # Tighten a shifted old box around the actual crop. Leave the neighbours available on the full photograph.
        if g['pins']and g['i']and k not in ('15.4.3','15.4.4','21.1.2','21.1.3'):
            boxes=[xy[n]for n in g['pins']]
            l,t,w,h=g['box'];top=min(a[1]for a in boxes);bottom=max(a[1]+a[3] for a in boxes)
            g['box']=[int(min(l,min(b[0]for b in boxes))),max(0,top-5),int(max(l+w,max(b[0]+b[2]for b in boxes))-min(l,min(b[0]for b in boxes))),bottom-top+10]
        for role in 'ws':
            for x in sorted(set(g[role])):
                if not ts(x):continue
                assert x in D['cross']
                ev['terms'][x].append([j,role])
    assert set(ev['raw'])==set(ev['at'])
    ev['retired']=[x for x,v in D['rec'].items() if v['r']and x not in gs[v['r'][0]]['w']+gs[v['r'][0]]['s']]
    assert set(ev['retired'])==set('𗬡𗲬𗽅𘞩')
    print('edition',len(ev['terms']),len(ev['mixed']),Counter(z['kinds'].get('h')for z in gs),sum(v['w']!=''and v['i']!=0 for v in gs),sum(v['s']!=''for v in gs))
    return ev,gs
def rev5(s,db):
    ev,gs=load5();db['five']=ev
    assert [oldkey(g)for g in db['four']['grid']]==[oldkey(g)for g in gs]
    assert F=={x for x,a in db['four']['rec'].items()if a['t']==6}
    db['four']['grid']=gs
    l=s.index('<div><p class="lead">');a=s.index('<section id="fourth">',l)
    b=s.index('<article id="reading4">',a);c=s.index('<section id="third">',b)
    rd=s[b:s.index('<p class="small">全书定位稿',b)]+read5('reader')+s[s.index('<div class="panel tpanel" id="reader4">',b):s.index('<details><summary>转写进度',b)]+'</article></section>'
    s=s[:l]+read5('inc')+rd+s[a:b]+'</section>'+s[c:]
    start=s.index(" const pair=(label,v)=>",s.index('function display4()'))
    end=s.index('function grid4(k)',start)
    s=s[:start]+" describe5(d,one);\n}\n"+s[end:]
    for k,v in [('510 字续校</title>','409 字复核与掌中珠校读</title>'),('<a href="#fourth">新考','<a href="#fifth">复核</a><a href="#fourth">新考'),('...fourFilters(x),','...fourFilters(x),...filter5(x),'),('DB.four.cross[x]?.[0]||""','DB.four.cross[x]?.[0]||"",DB.five.zh[x]||""'),('out+=fourShow(x);','out+=show5(x);out+=fourShow(x);'),('function plusrows(k){',"function plusrows(k){if(k==='rev5')return rows5();if(k==='raw5')return raw5();if(k==='links5')return links5();if(k==='txt4')return text5();if(k==='lex4')return lex5();"),("lex4:'全谱简释来源'","rev5:'409字逐字复核',raw5:'掌中珠原栏索引',links5:'取件候选双源表',lex4:'全谱中文对读'"),('id="opts4"','id="opts4"'),('startFourth();startThird();',read5('js')+'\nstart5();startFourth();startThird();'),('</style>',read5('css')+'</style>'),('<h2>一次省形','<p class="small">以下为 510 字阶段的旧结论。凡与新校读相异，以本页上方复核和各字卡为准。</p><h2>一次省形'),('仍未连线','上轮未连线'),('未找到能支持取件方向的资料。','510 字阶段尚无取件记录。'),('保留为未连线字，不作为初造字的证据。','本次检验见字卡上方。'),('图 40 的“以貧為醜”，左侧小字第二位试录为 L3364。','图 40 的“以貧為醜”，左侧小字第二位旧试读 L3364，本轮已改录 𗙚。'),('这个字也试读为','这个字也曾试读为'),('d.g,d.h,d.w,d.s,d.alt','d.g,d.h,d.w,d.s,...d.prior,d.alt')]:
        if k=='这个字也试读为'and k not in s:continue
        assert k in s,k
        s=s.replace(k,v)
    s=s.replace("function plusrows(k){","function plusrows(k){if(k==='check5')return [['字','原记录位置','原记录所引字','回推结果','比对','释文位置'],...V5.ctrl];")
    s=s.replace("rev5:'409字逐字复核'","check5:'90字回测',rev5:'409字逐字复核'")
    s=s.replace('图 40 注“貧”的字也试读为这个字，认字仍须独立核校。即使撤去这条书影试读，首行反切的形体关系仍成立。','图 40 注“貧”的字曾试读为这个字，现改录 𗙚。首行反切的形体关系仍成立。')
    return s
if __name__=='__main__':load5()
