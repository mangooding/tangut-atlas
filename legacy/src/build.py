from typeface import shape,index,pathdata
from count import *
from html import escape
import re
ROOT=base.parent
# Keep the glyph outlines intact. Mark corresponding contours in the two ink colours.
mark={
 '𗘋':('2',''),'𗘎':('','', 'M0 -100H358V62H494V700H458V880H0Z','a'),
 '𘍵':('014',''),'𘍺':('014','235'),
 '𗫈':('','', 'M561 100V306L550 321L552 376L640 444L643 596L613 611V865H1000V-100H580V100Z','b'),
 '𗶠':('0123','456'),'𗢨':('01',''),
 '𗹭':('012',''),'𗣛':('134','02'),
 '𗅋':('3',''),'𗉖':('','02'),'𗄳':('2','01'),
 '𘙮':('124',''),'𗵒':('','', 'M0 507H373V472H437V394H498V355H513V218H415V-90H0Z','b'),
 '𘂲':('123','045'),
 '𗎆':('04',''),'𗎄':('02',''),'𗎇':('03',''),
 '𗎋':('','', 'M0 865H424L408 653L348 618L319 613V-100H0Z','a'),
 '𘍹':('014',''),'𘎃':('017',''),'𘍼':('026',''),'𘍽':('026',''),
 '𗟋':('237',''),'𗞭':('237',''),
 '𘊚':('','', 'M517 865H1000V-100H568V346H517Z','a'),
 '𘡗':('0123456789',''),'𘦮':('0123456789',''),'𘦁':('','0123456789')
}
defs={}
def glyph(c,mode=''):
    assert len(c)==1 and c in index,c
    code='g%x'%ord(c)
    if code not in defs:
        paths=shape(index[c])
        data=[pathdata(p) for p in paths]
        hue=mark.get(c,('',''))
        def add(h,part):
            col='currentColor' if h=='ink' else 'var(--'+h+',currentColor)'
            return '<path fill="'+col+'" d="'+part+'"/>'
        if len(hue)>2:
            path=''.join(data)
            block=f'<clipPath id="{code}clip"><path d="{hue[2]}"/></clipPath>'+add('ink',path)+f'<g clip-path="url(#{code}clip)">'+add(hue[3],path)+'</g>'
        else:
            assign=['a' if str(i) in hue[0] else 'b' if str(i) in hue[1] else 'ink' for i in range(len(data))]
            block=''.join(add(h,''.join(p for j,p in enumerate(data) if assign[j]==h)) for h in ['ink','a','b'] if h in assign)
        defs[code]=f'<g id="{code}" transform="translate(0 876) scale(1 -1)">{block}</g>'
    return f'<svg viewBox="0 0 1000 1000" role="img" aria-label="{c}" class="tg {mode}"><title>{c} · U+{ord(c):X}</title><use href="#{code}"/></svg>'
def refs(s):
    return ''.join(f'<a class="cite" aria-label="来源 {v}" href="#r{v}">{v}</a>' for v in s.split(','))
def fig(s):
    parts=s.split('/')
    c,name=parts[:2]
    tag=parts[2] if len(parts)>2 else ''
    return '<div class="sample">'+glyph(c)+f'<b>{name}</b><small>{tag}</small></div>'
def grid(s):
    return ''.join(fig(t) for t in s.split(','))
def scriptreplace(m):
    tag,txt=m.group(1),m.group(2)
    return {'g':glyph,'f':grid,'r':refs}[tag](txt)
items,main=test()
ss=[main,test(('tr','layout','n'))[1],test(('tr','ty'))[1],test(ignore=hot)[1],test(drop=6)[1]]
s=(base/'read.html').read_text(encoding='utf-8')
s=re.sub(r'\{\{([gfr]):([^}]*)\}\}',scriptreplace,s)
s=s.replace('@GLYPHS@',''.join(defs.values())).replace('@DATA@',json.dumps(items,separators=(',',':'))).replace('@CHECKS@',json.dumps(ss,separators=(',',':')))
s=s.replace('@RECIPE@',escape((base/'count.py').read_text(encoding='utf-8')))
assert '@GLYPHS@' not in s and '{{g:' not in s
target=ROOT/'西夏文的造字历程.html'
target.write_text(s,encoding='utf-8')
print('Written',target.name,target.stat().st_size,'bytes, distinct glyphs',len(defs))
