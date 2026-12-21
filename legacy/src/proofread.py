from lineage import *
from PIL import Image,ImageFont,ImageDraw
tg=ImageFont.truetype(str(base/'font.ttf'),36)
h=ImageFont.truetype('msyh.ttc',13)
cm=load('ccidx')['meanings']['zh']
isolated=valid-{x for ab in list(E)+swap for x in ab}
def chart(n,qs):
 chosen={}
 for q in qs:
  for x in sorted(valid):
   if any(q in w for w in cm.get(x,[])):chosen.setdefault(x,q)
 print('chart',n,len(chosen))
 img=Image.new('RGB',(1120,65*((len(chosen)+13)//14)),'white');dr=ImageDraw.Draw(img)
 for i,(x,q) in enumerate(chosen.items()):
  xx=i%14*80;yy=i//14*65
  dr.text((xx+14,yy),x,font=tg,fill='black')
  dr.text((xx+2,yy+37),q+str(ord(x)-0x17000),font=h,fill='red' if x in isolated else 'navy')
 img.save(base/f'check{n}.png')
if __name__=="__main__":
 chart(1,'日月星虎龍鳥牛馬魚蟹獅金銀鐵錫銅琉璃瑪瑙玉珊瑚珠琥珀茶果梨橘桃梅葡萄櫻杏柿棗李榴花炭煤')
 chart(2,'喉咽額面耳聾塞髮頭眉毛眼睫項背肩脊脅肋心肺膽腎脾肝腹肚腰膝腿股腳掌手爪指骨筋肉血痰唾涕脈身病坐')
