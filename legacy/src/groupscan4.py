from collections import defaultdict,Counter
from folio import *
from bookwork import eng,cnkeys,valid,sound,cc,pages,tags
cuts=pages('cut4');gr=pages('grid4')
m={(g['n'],g['c'],g['i']):g for g in gr}
X=norm(np.load(root/'query4.npy'));T=norm(np.load(root/'templates.npy'))
align=defaultdict(list);ix=defaultdict(int)
for j,(k,f,b)in enumerate(cuts):
 d=m[tuple(k)];key=tuple(k)+(f,);p=ix[key];ix[key]+=1
 h=d['h'] if f=='m' else d['g']
 if len(d[f])!=len(h) or not h or h[p] in '□…' or k[0]<7:continue
 align[f,h[p]].append(j)
def inspect():
 groups=[]
 for (f,t),jj in sorted(align.items(),key=lambda z:-len(z[1])):
    if len(jj)<4:continue
    sub=X[jj];sim=sub@sub.T
    ids=np.where(sim[sim.sum(0).argmax()]>.58)[0];aa=[jj[j] for j in ids]
    if len(aa)<3:continue
    Z=norm(X[aa].mean(0));a=np.maximum(T[0]@Z,T[1]@Z)
    top=a.argsort()[::-1][:8]
    gl=Counter(m[tuple(cuts[z][0])]['g'][i]for z in aa for i in range(len(m[tuple(cuts[z][0])]['g']))).most_common(1)[0][0]
    if f=='m':
        oth=sorted([ord(x)-0x17000 for x in valid if 0x17000<=ord(x)<0x187f8 and gl in cnkeys[x]],key=lambda z:-a[z])[:3]
    else:oth=sorted([ord(x)-0x17000 for x in valid if 0x17000<=ord(x)<0x187f8 and t in cnkeys[x] and '记音'in tags(x)],key=lambda z:-a[z])[:3]
    groups.append([f,t,aa,''.join(chr(z+0x17000)for z in dict.fromkeys(oth+list(map(int,top))))[:9],gl])
 (root/'types4.json').write_text(json.dumps(groups,ensure_ascii=False),encoding='utf8')
 from PIL import ImageDraw
 font=ImageFont.truetype(str(root/'font.ttf'),44)
 for f in 'ma':
    rows=[r for r in groups if r[0]==f]
    print(f,len(rows))
    for o in range(0,min(60,len(rows)),20):
        im=Image.new('L',(1160,56*10),255);d=ImageDraw.Draw(im)
        for j,(_,t,aa,cand,gl)in enumerate(rows[o:o+20]):
            u=j//10*580;v=j%10*56
            print(j+o,t,gl,len(aa),cand)
            for q,b in enumerate(aa[:2]):
                n,c,role,x,y,w,h=cuts[b][2];a=original(n)
                im.paste(Image.fromarray(a[y:y+h,x:x+w]).resize((51,49)),(u+q*53,v+4))
            d.text((u+105,v),str(j+o),fill=0)
            for ii,xx in enumerate(cand):d.text((u+127+ii*49,v),xx,font=font,fill=0)
        im.save(root/f'types{f}{o}.png')
if __name__=='__main__':inspect()
