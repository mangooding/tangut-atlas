"""Repair the Chromium PDF mapping at a UTF-16 boundary in Noto Serif Tangut.

Usage: python scripts/pdf17.py path/to/chromium.pdf path/to/output.pdf
With pypdf, set citation metadata and verify Tangut character extraction.
Only edit two-entry CMap ranges that cross a low-surrogate boundary.
"""
import re
from pathlib import Path
import argparse
from pypdf import PdfReader, PdfWriter

PAIR = re.compile(rb'(?mi)^([ \t]*)<([0-9a-f]{4})> +<([0-9a-f]{4})> +<(d8[0-9a-f]{2}dfff)>[ \t]*$')

def repair(writer):
    edited = 0
    visited = set()
    for page in writer.pages:
        for f in page['/Resources']['/Font'].values():
            font = f.get_object()
            if '/ToUnicode' not in font or 'NotoSerifTangut' not in str(font.get('/BaseFont')):
                continue
            stream = font['/ToUnicode']
            if id(stream) in visited:
                continue
            visited.add(id(stream))
            data = stream.get_data()
            fixes = []
            def split(m):
                a, b = (int(t,16) for t in m.group(2,3))
                if b != a+1:
                    return m.group(0)
                start = bytes.fromhex(m[4].decode()).decode('utf-16-be')
                end = chr(ord(start)+1)
                if not 0x17000 <= ord(end) <= 0x18dff:
                    return m.group(0)
                fixes.append(b'<'+m[3]+b'> <'+end.encode('utf-16-be').hex().encode()+b'>')
                return m[1]+b'<'+m[2]+b'> <'+m[2]+b'> <'+m[4]+b'>'
            data = PAIR.sub(split, data)
            if fixes:
                assert data.count(b'endcmap')==1
                add = str(len(fixes)).encode()+b' beginbfchar\n'+b'\n'.join(fixes)+b'\nendbfchar\n'
                stream.set_data(data.replace(b'endcmap',add+b'endcmap'))
                edited += len(fixes)
    return edited

def build(src, out):
    assert src.resolve()!=out.resolve()
    writer=PdfWriter(clone_from=PdfReader(src))
    print('Repaired mappings',repair(writer),flush=True)
    writer.add_metadata({'/Author':'万彬','/Title':'西夏文构形回推的证据与限度——以《文海》九十条拆字说解与四百零九个待考字为中心','/Subject':'西夏文造字谱 · 十六订稿 v1.16.0','/Keywords':'西夏文, 文海, 反切, 掌中珠, 省形, Tangut'})
    with out.open('wb') as f:
        writer.write(f)
    return out

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path)
    ap.add_argument('output',type=Path)
    if not __debug__:ap.error('Assertions required')
    opt=ap.parse_args()
    book=PdfReader(build(opt.source,opt.output))
    ref=Path(__file__).resolve().parents[1]/'paper'/'tangut.html'
    sections=ref.read_text('utf8').split('<section>')[1:]
    assert len(book.pages)==len(sections)==206
    for i,(s,page) in enumerate(zip(sections,book.pages),1):
        text=page.extract_text()
        assert '十六订稿'in text and not any(0xd800<=ord(c)<0xe000 for c in text),i
        missing={c for c in s if 0x17000<=ord(c)<=0x18dff}-set(text)
        assert not missing,(i,missing)
    print('Pages checked',len(sections))
