import re,sys
sys.path.insert(0,'.')
import giangdien as G
# Khung 2880x1000, trục nhà thờ (x=1120) nằm chính giữa: thấy từ x=-320 tới x=2560
head=open('nen.py').read().split('# 1 hero',1)[0]; hero='''
T='<g transform="translate(380 82) scale(1.04)">'
b=R(-320,866,2880,134,'#d9d2c6')+R(-320,866,2880,5,'#efe8db')
for x in range(-2700,4940,210): b+=f'<path d="M{1120+(x-1120)*.55:.0f} 868L{x} 1000" stroke="#3f3e40" stroke-width="2" opacity=".55"/>'
for y in(886,914,955): b+=R(-320,y,2880,2,'#a79e90','opacity=".45"')
b+=T+G.church_front()+'</g>'
def raw(n,body): open(f'img/{n}.html','w').write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="2880" height="1000" viewBox="-320 0 2880 1000"><defs>{F}{GL}{G.defs()}{G.LIGHTDEFS}</defs>{body}</svg>')
raw('hero',b); raw('lights',T+G.lights()+'</g>')
'''
exec(compile(head+hero,'x','exec'))
