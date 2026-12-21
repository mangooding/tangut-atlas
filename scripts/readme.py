"""Typeset Tangut runs in GitHub Markdown. Only the maintainer needs Pillow.

Rerunning updates the inline images and makes any new Tangut prose visible.
The codepoints are preserved as HTML alt text. No system fonts are used.
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GLYPHS = ROOT/'assets'/'type'
FILES = [ROOT/f for f in ('README.md','data/README.md','NOTICE.md','legacy/README.md')]
RUN = re.compile(r'[\U00017000-\U00018aff\U00018d00-\U00018dff]+')
IMG = re.compile(r'<img src="(?:\.\./)?assets/type/([0-9A-F-]+)\.png"[^>]*>')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write',action='store_true')
    args = ap.parse_args()
    if args.write:
        from PIL import Image, ImageDraw, ImageFont
        GLYPHS.mkdir(exist_ok=True)
        font = ImageFont.truetype(str(ROOT/'assets'/'NotoSerifTangut.ttf'),104)
    unique = set()
    for f in FILES:
        src = f.read_text('utf8')
        prefix = '' if f.parent==ROOT else '../'
        def embed(m):
            chars = m[0]
            name = '-'.join(f'{ord(c):X}' for c in chars)
            alt = ' '.join('U+'+n for n in name.split('-'))
            path = GLYPHS/(name+'.png')
            if name not in unique and args.write:
                im = Image.new('RGB',(104*len(chars)+12,112),'#fbfaf5')
                draw = ImageDraw.Draw(im)
                for i,c in enumerate(chars):
                    if bytes(font.getmask(c))==bytes(font.getmask(chr(0x10ffff))):
                        raise ValueError(alt)
                    draw.text((6+104*i,94),c,font=font,fill='#153739',anchor='ls')
                im.save(path,optimize=True)
            unique.add(name)
            if not path.exists():
                raise FileNotFoundError(name)
            return (f'<img src="{prefix}assets/type/{name}.png" width="{26*len(chars)+3}" '
                    f'height="28" align="absmiddle" alt="{alt}">')
        plain = IMG.sub(lambda m:''.join(chr(int(c,16)) for c in m[1].split('-')),src)
        new = RUN.sub(embed,plain)
        if args.write:
            f.write_text(new,encoding='utf8',newline='\n')
        elif new!=src:
            raise ValueError(f'Unrendered run in {f}')
    print('Inline glyph images:',len(unique))


if __name__=='__main__':
    main()
