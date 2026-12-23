import sys
sys.path.insert(0,'.')
import giangdien as G
src=open('nen.py').read(); H=src[:src.index('# 1 hero')]
NEW='''
def church(cx,g,k,*_):
    q=.84*k; t=f'translate({cx-760*q:.1f} {g-762*q:.1f}) scale({q:.3f})'
    return f'<g transform="{t}"><g style="filter:brightness(.6) saturate(.85)">{G.church_front()}</g>{G.lights()}</g>'
'''
H=H.replace('<defs>{F}{GL}','<defs>{F}{GL}{G.defs()}{G.LIGHTDEFS}')+NEW
lant='def lant'+src.split('def lant',1)[1].split('\n# ',1)[0]
star=src.split('# 5 đèn sao',1)[1].split('# 6 ',1)[0]
exec(compile(H+lant+star,'a','exec'),{'G':G})
a2=open('hoi_doan.py').read(); body=a2.split('# gian hàng',1)[1]
exec(compile(H+lant+'\n'+body,'b','exec'),{'G':G})
