from pathlib import Path
import json
root=Path(__file__).resolve().parent
import duckdb as db,cv2 as cv,numpy as np
cv.setNumThreads(1)
def run():
    cords={};err=[]
    for f in ['luo_preface','luo_glossary']:
        prev=None
        for k,p,r in db.execute("select id,page,image from read_parquet(?) order by id", [str(root/(f+'.parquet'))]).fetchall():
            if p!=prev:
                im=cv.imdecode(np.frombuffer((root/'zzz'/f'{p:05}.jpg').read_bytes(),np.uint8),0)
                patch=im[310:1660,225:1875]
                small=cv.resize(patch,None,fx=.5,fy=.5,interpolation=cv.INTER_AREA)
                prev=p
            a=cv.imdecode(np.frombuffer(r['bytes'],np.uint8),0)
            b=cv.resize(a,None,fx=.75,fy=.75,interpolation=cv.INTER_AREA)
            z=cv.resize(b,None,fx=.5,fy=.5,interpolation=cv.INTER_AREA)
            x,y=cv.minMaxLoc(cv.matchTemplate(small,z,cv.TM_CCOEFF_NORMED))[3]
            x=max(0,2*x-5);y=max(0,2*y-5)
            h,w=b.shape
            _,v,_,(u,t)=cv.minMaxLoc(cv.matchTemplate(patch[y:y+h+11,x:x+w+11],b,cv.TM_CCOEFF_NORMED))
            if v<.85:x=y=0;_,v,_,(u,t)=cv.minMaxLoc(cv.matchTemplate(patch,b,cv.TM_CCOEFF_NORMED))
            cords[k[-10:]]=[225+x+u,310+y+t,w,h,round(v,3)]
            if v<.83:err.append((k,round(v,3)))
    print(len(cords),len(err),err[:7])
    (root/'xy5.json').write_text(json.dumps(cords),'utf8')
if __name__=='__main__':run()
