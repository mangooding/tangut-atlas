from typeface import shape,index,pathdata
# The coloured outlines belong to the same typeset glyphs as the catalogue.
mark={'𗎗':[0,8],'𗔵':[0,1],'𗗒':[0,1,2],'𗟐':[0],
'𗧤':'M0 -100H420V245L367 264L375 279H443V455H376V543H461V890H0Z',
'𘗋':[0,1],'𗃏':[2],'𗒴':[0,1],
'𗤰':'M593 223L593 266L630 517V850H990V-100H598Z',
'𗘋':[2],'𗘎':'M0 -100H358V62H494V700H458V880H0Z',
'𗋯':'M0 -110H230V158L280 178L288 208L360 266V350H274V840H0Z',
'𗇣':[0],'𗇳':[0],'𗛦':[0],'𗎖':[1,4,6]}
def marked():
    outs=[]
    for c,m in mark.items():
        ident='p'+hex(ord(c))[2:]
        paths=list(map(pathdata,shape(index[c])))
        if type(m)==str:
            full=''.join(paths)
            content=f'<path d="{full}"/><clipPath id="{ident}m"><path d="{m}"/></clipPath><path d="{full}" fill="var(--new,currentColor)" clip-path="url(#{ident}m)"/>'
        else:
            a=''.join(t for j,t in enumerate(paths) if j not in m)
            b=''.join(t for j,t in enumerate(paths) if j in m)
            content=f'<path d="{a}"/><path d="{b}" fill="var(--new,currentColor)"/>'
        outs.append(f'<g id="{ident}" fill="currentColor" transform="translate(0 876) scale(1 -1)">{content}</g>')
    return ''.join(outs)
