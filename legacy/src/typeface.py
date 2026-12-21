from pathlib import Path
from struct import unpack_from
b=(Path(__file__).parent/'font.ttf').read_bytes()
def val(at,fmt='H',raw=b):
    return unpack_from('>'+fmt,raw,at)[0]
tables={b[i:i+4]:val(i+8,'I') for i in range(12,12+16*val(4),16)}
cp=tables[b'cmap']
sub=[cp+val(i+4,'I') for i in range(cp+4,cp+4+8*val(cp+2),8)]
st=next(i for i in sub if val(i)==12)
index={}
for i in range(st+16,st+16+12*val(st+12,'I'),12):
    start,end,gid=unpack_from('>III',b,i)
    for cp in range(start,end+1):
        index[chr(cp)]=gid+cp-start
def off(gid):
    return tables[b'glyf']+val(tables[b'loca']+4*gid,'I')
em=val(tables[b'head']+18)
def shape(gid):
    offset=off(gid)
    n=val(offset,'h')
    i=offset+10
    if n<0:
        paths=[]
        while True:
            flags,child=unpack_from('>HH',b,i)
            i+=4
            assert flags & 2 and not (flags & (8|64|128)), (flags,child)
            dx,dy=unpack_from('>hh' if flags&1 else '>bb',b,i)
            i+=4 if flags&1 else 2
            for path in shape(child):paths.append([(x+dx,y+dy,f) for x,y,f in path])
            if not flags&32:break
        return paths
    ends=unpack_from('>'+str(n)+'H',b,i)
    i+=2*n
    i+=2+val(i)
    flags=[]
    while len(flags)<ends[-1]+1:
        f=b[i];i+=1
        flags.append(f)
        if f&8:
            flags.extend([f]*b[i]);i+=1
    def axis(a,s):
        nonlocal i
        v=0
        for f in flags:
            if f & a:
                v+=b[i] if f&s else -b[i];i+=1
            elif not f&s:
                v+=val(i,'h');i+=2
            yield v
    xs=list(axis(2,16));ys=list(axis(4,32))
    points=list(zip(xs,ys,(f&1 for f in flags)))
    return [points[start:end+1] for start,end in zip([0]+[k+1 for k in ends],ends)]
def bounds(cont):
    xs,ys,_=zip(*cont)
    return (min(xs),max(xs),min(ys),max(ys))
def pathdata(cont):
    def mid(p,q):return ((p[0]+q[0])/2,(p[1]+q[1])/2,1)
    def xy(p):return '%g %g'%p[:2]
    if not cont[0][2]:
        if cont[-1][2]:cont=cont[-1:]+cont[:-1]
        else:cont=[mid(cont[-1],cont[0])]+cont
    path='M'+xy(cont[0])
    prev=None
    for p in cont[1:]+cont[0:1]:
        if p[2]:
            if prev:path+='Q'+xy(prev)+' '+xy(p)
            elif p is not cont[0]:path+='L'+xy(p)
            prev=None
        else:
            if prev:path+='Q'+xy(prev)+' '+xy(mid(prev,p))
            prev=p
    return path+'Z'
if __name__=='__main__':
    print(em)
    for c in '𗘋𗘎𗘍𗋯𗶠𘍵𗫈𘍺𘙮𗵒𘂲𗹭𗣛𗄳𗅋𗉖𗎆𗎈𗎄𗎇𗎋𘍹𘎃𘍼𘍽𘊚𗟋𗞭𗵃𗛟':
        print(c, ' '.join('%d-%d'%bounds(t)[:2] for t in shape(index[c])))
