"""Layout aids for 32 codepoints missing in the bundled font. Needs fontTools."""
import argparse
import json
import re
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT/'assets'/'diagrams'
N = {'⿰':2,'⿲':3,'⿱':2,'⿺':2}


def parse(seq):
    x = next(seq)
    return (x, [parse(seq) for _ in range(N.get(x,0))])


def weight(node):
    c,children = node
    if c in '⿲⿰':
        return sum(map(weight,children))**0.77
    if c in '⿱⿺':
        return max(map(weight,children))
    if c=='𘠁':
        return 0.26
    if c in '𘠈𘠣𘠞𘠢𘠡':
        return 0.55
    if c in '𘢌𘠮𘠨𘠐':
        return 0.8
    return 1.15 if ord(c)>0x18a00 else 1


def layout(node,x,y,w,h):
    c,items = node
    if not items:
        yield (c,x,y,w,h)
    elif c=='⿱':
        top = h*(0.22 if items[0][0]=='𘠊' else 0.35)
        yield from layout(items[0],x,y,w,top-16)
        yield from layout(items[1],x,y+top+16,w,h-top-16)
    elif c=='⿺':
        yield from layout(items[0],x,y,w,h)
        yield from layout(items[1],x+w*0.38,y,w*0.62,h*0.64)
    else:
        unit = (w-25*(len(items)-1))/sum(map(weight,items))
        for sub in items:
            length = unit*weight(sub)
            yield from layout(sub,x,y,length,h)
            x += length+25


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    write = parser.parse_args().write
    if write:
        DEST.mkdir(exist_ok=True)
    html = Path(__file__).with_name('viewer.html').read_text('utf8')
    ids = json.loads(re.search(r'const missingIDS=(\{[^;]+\});',html)[1])
    assert len(ids)==32
    font = TTFont(ROOT/'assets'/'NotoSerifTangut.ttf')
    cmap = font.getBestCmap()
    glyphs = font.getGlyphSet()
    for char,s in ids.items():
        code = f'{ord(char):X}'
        seq = iter(s)
        tree = parse(seq)
        assert next(seq,None) is None and ord(char) not in cmap
        parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" fill="#213548">',
                 f'<title>U+{code} 构件拼排示意</title>',
                 f'<desc>{s}。仅示布局，非校定字形。Outlines from Noto Serif Tangut, Copyright 2022 The Noto Project Authors, SIL OFL 1.1 (../OFL.txt).</desc>']
        for c,x,y,w,h in layout(tree,36,45,928,910):
            glyph = glyphs[cmap[ord(c)]]
            b = BoundsPen(glyphs)
            glyph.draw(b)
            a,d,r,t = b.bounds
            pen = SVGPathPen(glyphs)
            glyph.draw(pen)
            sx,sy = w/(r-a),h/(t-d)
            parts.append(f'<path transform="matrix({sx:.6f} 0 0 {-sy:.6f} {x-a*sx:.3f} {y+t*sy:.3f})" d="{pen.getCommands()}"/>')
        data = '\n'.join(parts+['</svg>',''])
        file = DEST/(code+'.svg')
        if write:
            file.write_text(data,encoding='utf8',newline='\n')
        assert file.read_text('utf8')==data
    print(len(ids),'layout aids checked')


if __name__=='__main__':
    main()
