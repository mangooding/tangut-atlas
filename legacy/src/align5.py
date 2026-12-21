from pathlib import Path
import json,sys,re,collections
from collections import Counter,defaultdict
root=Path(__file__).resolve().parent
J=lambda k:json.loads((root/(k+'.json')).read_text('utf8'))
L=J('luo_glossary');W=J('zzz_wb');T=J('zzz_typeset');P=J('luo_preface');D=J('d5')
F={x for x,r in D['rec'].items()if r['t']==6};G=D['grid']
ts=lambda s:sum(0x17000<=ord(x)<0x18800 or 0x18d00<=ord(x)<0x18d30 for x in s)
roles={'han_phonetic':'h','tangut_word':'w','han_word':'g','tangut_phonetic':'s'}
def group(rows):
 out=[];order='hwgs'
 for k,p,l,r,s in rows:
    tag=(roles[r] if r!='heading' else 'w'if ts(s)else 'g')
    if not out or p!=out[-1]['p'] or order.index(tag)<=order.index(last) or (r=='heading')!=head:
        head=r=='heading';out.append(dict(p=p,l=l,k=int(k[-3:]),h='',w='',g='',s='',id={},head=head))
    d=out[-1];d[tag]=s;d['id'][tag]=int(k[-3:]);last=tag
 return out
ll=group(L);ww=group(W)
def summary():
 print(len(ll),len(ww))
 for j in range(7,42):
    a=[t for t in ll if t['p']==j-1];b=[g for g in G if g['n']==j and g['i']]
    if len(a)!=len(b):
        print(j,len(a),len(b),' '.join(v['g']or v['w'] for v in a),' / ',' '.join(v['g']or v['w']for v in b))
 print(Counter(''.join(k for k in 'hwgs'if t[k])for t in ll))
if __name__=='__main__':summary()
def oldkey(g):return '%d.%d.%d'%(g['n'],g['c'],g['i'])
xy=J('xy5')
def getxy(t,i):
 return xy['p%04d_c%03d'%(t['p'],t['id'][i])]
def align():
 by=defaultdict(list);fails=[]
 for t in ll:
    matched=[]
    for i in t['id']:
        x,y,w,h,s=getxy(t,i);a=x+w/2;b=y+h/2
        opt=[]
        for g in G:
            if g['n']!=t['p']+1 or not g['i']:continue
            u,v,r,d=g['box'];dist=max(abs((a-u)/r-.5),abs((b-v)/d-.5))
            opt.append((dist,oldkey(g)))
        dis,k=min(opt);matched.append(k)
    k=Counter(matched).most_common(1)[0][0]
    if len(set(matched))>1 or dis>.55:fails.append((t['p']+1,t['k'],t['g'],k,matched))
    t['old']=k;by[k].append(t)
 return by,fails
by,fails=align()
