"""检索贻安堂本。以图像亮度计算印刷字局部梯度，只输出坐标和待核候选。"""
from pathlib import Path
import numpy as np, os,sys,json,hashlib
from PIL import Image, ImageFont
root=Path(__file__).resolve().parent
def original(n):
    im=Image.open(root/'zzz'/f'{n-1:05}.jpg')
    assert im.width==2150
    return np.asarray(im.convert('L'))
def norm(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-6)
def feature(ch):
    h,w=ch.shape
    i,j=np.where(ch>.34)
    if not len(i):return None
    y,b,x,r=i.min(),i.max()+1,j.min(),j.max()+1
    q=ch[y:b,x:r];h,w=q.shape
    if h<8 or w<6:return None
    a=(np.arange(52,dtype='f')+.5)*h/52-.5
    z=(np.arange(52,dtype='f')+.5)*w/52-.5
    a=np.clip(a,0,h-1.01);z=np.clip(z,0,w-1.01)
    u=a.astype(int);v=z.astype(int)
    q=q[u,:]*(1-(a-u))[:,None]+q[u+1,:]*(a-u)[:,None]
    q=q[:,v]*(1-(z-v))+q[:,v+1]*(z-v)
    q=np.pad(q,2)
    ink=q.reshape(14,4,14,4).mean((1,3)).flatten()
    ink=norm(ink-ink.mean())
    gy,gx=np.gradient(q)
    mag=np.hypot(gx,gy)
    theta=np.arctan2(gy,gx)*6/np.pi
    a=np.zeros((56,56,6))
    j,k=np.indices((56,56));b=np.floor(theta).astype(int)
    a[j,k,b%6]=mag*(1-theta+b);a[j,k,(b+1)%6]=mag*(theta-b)
    H=a.reshape(7,8,7,8,6).sum((1,3))
    H=np.pad(H,((1,1),(1,1),(0,0)))
    H=(H[1:-1,1:-1]+.23*(H[:-2,1:-1]+H[2:,1:-1]+H[1:-1,:-2]+H[1:-1,2:]))
    H=norm(np.sqrt(H+.05).reshape(-1,6)-.5).reshape(-1)
    H=norm(H-H.mean())
    return np.r_[ink*.78,H].astype('f')
def ref():
    font=[]
    for name in ['font.ttf','wu-font.ttf']:
        f=ImageFont.truetype(str(root/name),59)
        rows=[]
        for i in range(6136):
            m=f.getmask(chr(0x17000+i),'L')
            w,h=m.size
            q=feature(np.asarray(m,dtype='f').reshape(h,w)/255)if h else None
            rows.append(q if q is not None else np.zeros(490,'f'))
        font.append(np.stack(rows))
    np.save(root/'templates.npy',np.stack(font))
def runs(v):
    return np.flatnonzero(np.diff(np.r_[0,v,0])).reshape(-1,2)
def block(a,region,meta,samples):
    x,y,r,b=map(int,region)
    s=a[y:b,x:r].astype('f')
    z=(s<151).sum(axis=1)
    pos=runs(z>=2)
    q=[]
    for u,w in pos:
        if w-u<2 and max(z[u:w])<7:continue
        if q and (u-q[-1][1]<=4 and w-q[-1][0]<=80 or u-q[-1][1]<=11 and w-q[-1][0]<=65):
            q[-1][1]=w
        else:q.append([u,w])
    for i,(t,btm) in enumerate(q):
        if btm-t<26:continue
        if btm-t>84:
            edges=[t]
            for v in np.linspace(t,btm,round((btm-t)/65)+1)[1:-1]:
                l=int(v)-11;edges.append(l+z[l:l+23].argmin())
            edges.append(btm)
        else:edges=[t,btm]
        for u,w in zip(edges,edges[1:]):
            area=np.clip((184-s[u:w])/103,0,1)
            if area.size<850 or area.mean()<.045:continue
            vector=feature(area)
            if vector is not None:samples.append((meta+[x,y+int(u),r-x,int(w-u)],vector))
def bounds(a,n):
    two=[]
    for model,sl in [([318,546,774,1001],(287,1025)),([1067,1298,1527,1757],(1030,1795))]:
        v=(a[445:1531]<139).sum(axis=0)
        xx=[]
        for i,x in enumerate(model):
            lo=x-30;hi=x+31
            w=v[lo:hi]
            j=w.argmax()+lo
            if v[j]>317:xx.append((i,j))
        off=np.median([x-model[i]for i,x in xx]) if len(xx) else 0
        c=[]
        for i,x in enumerate(model):
            est=int(round(x+off))
            l=est-14;r=est+15
            j=l+v[l:r].argmax()
            c.append(j if v[j]>270 else est)
        two.append(c)
    return two
def skip(n,c):
    return (n==8 and c!=5 or n==9 and c in [2,3,5] or n==14 and c==6 or n==16 and c in [1,4,6] or n==22 and c in [2,5] or n==24 and c==2 or n==30 and c>3 or n==41 and c==6)
def fields(n,c):
    if n<24 or n in [26,27,28,29,30,37] or n==24 and c==1 or n==31 and c in [2,4] or n==32 and c>=3 or n==33 and c<=3 or n==38 and c in [1,2] or n==40 and c==1: return 5
    return 3
def extract():
    samples=[]
    for n in range(8,42):
        a=original(n);two=bounds(a,n)
        for c in range(1,7):
            if skip(n,c):continue
            j=2-(c-1)%3;xs=two[int(c<=3)]
            L=xs[j];R=xs[j+1];width=R-L
            for slot,kind in [(2,'词'),(0,'注')]:
                k=L+width*(slot+.5)/4
                score=(a[452:1510]<138).sum(0)
                vv=np.convolve(score,np.ones(5),'same')
                left=round(k-width/8);right=round(k+width/8)
                if slot==0:left+=5
                else:left+=int((vv[left-11:left+13]).argmin())-11
                right+=int(vv[right-11:right+13].argmin())-11
                if not 40<=right-left<=74:left=round(k-27);right=left+55
                block(a,[left,444,right,1530],[n,c,kind],samples)
    meta=[m for m,t in samples]
    X=np.stack([t for m,t in samples])
    print(len(X),flush=True)
    np.save(root/'queries.npy',X)
    with (root/'meta.json').open('w',encoding='utf8')as f:json.dump(meta,f,ensure_ascii=False)
def rank():
    F=np.load(root/'templates.npy')
    X=np.load(root/'queries.npy')
    out=[]
    for j in range(0,len(X),400):
        m=X[j:j+400]
        p,q=(m@a.T for a in F)
        out.append(.7*np.maximum(p,q)+.3*p)
    T=np.vstack(out)
    print(T.shape)
    np.save(root/'relevance.npy',T.astype('f'))
if __name__=='__main__':
    if not (root/'templates.npy').exists():ref()
    extract()
    rank()
