"""序文图 5 左与图 6 右。按每行版心及逐列位置切分，末字数单独调整。"""
from folio import *
def pre():
    arr=[];grid=[]
    for n,xs,counts in [(5,[488,428,374,316,260,205,150,94],[9,17,17,17,17,17,14,13]),(6,[1010,956,899,840,784,726,668,611],[14,15,17,17,17,17,16,15])]:
        a=original(n)
        for j,(cx,q) in enumerate(zip(xs,counts),1):
            xx=int((cx+152)*2150/1440); y=int((286 if n==5 else 288)*2150/1440)
            b=round(y+q*64.35)
            if n==5 and j==1:b=y+580
            grid.append(dict(n=n,c=j,i=0,g='',h='',w='',s='',m='',a='',box=[xx-39,y-6,78,b-y+18],src='西夏文序'))
            for u,v in zip(np.linspace(y,b,q+1)[:-1],np.linspace(y,b,q+1)[1:]):
                im=a[round(u):round(v),xx-36:xx+36].astype('f')
                t=feature(np.clip((184-im)/103,0,1))
                arr.append((len(grid)-1,t if t is not None else np.zeros(490,'f')))
    X=np.stack([t for j,t in arr]);T=np.load(root/'templates.npy')
    mat=np.maximum(X@T[0].T,X@T[1].T)
    for (j,t),s in zip(arr,mat):grid[j]['m']+=chr(int(s.argmax())+0x17000) if s.max()>.54 else '□'
    (root/'pre4.json').write_text(json.dumps(grid,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':pre()
