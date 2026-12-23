"""Set the seventeenth revision metadata and verify Tangut extraction."""
from pathlib import Path
import argparse
from pypdf import PdfReader, PdfWriter
from pdf17 import repair

def build(src, out):
    assert src.resolve()!=out.resolve()
    writer=PdfWriter(clone_from=PdfReader(src))
    print('Repaired mappings',repair(writer),flush=True)
    writer.add_metadata({'/Author':'万彬','/Title':'西夏文构形回推的证据与限度——以《文海》九十条拆字说解与四百零九个待考字为中心','/Subject':'西夏文造字谱 · 十七订稿 v1.17.0','/Keywords':'西夏文, 文海, 反切, 掌中珠, 省形, Tangut'})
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
    assert len(book.pages)==len(sections)==218
    for i,(s,page) in enumerate(zip(sections,book.pages),1):
        text=page.extract_text()
        assert '十七订稿'in text and not any(0xd800<=ord(c)<0xe000 for c in text),i
        missing={c for c in s if 0x17000<=ord(c)<=0x18dff}-set(text)
        assert not missing,(i,missing)
    print('Pages checked',len(sections))
