import re,sys
sys.path.insert(0,'.')
import giangdien as G
s=open('nen.py').read(); head,rest=s.split('# 1 hero',1); hero=rest.split('# 2 nave',1)[0]
a=hero.index("b+=church("); hero=hero[:a]+'''
T='<g transform="translate(380 82) scale(1.04)">'
b+=foliage(1000,760,260,420,34,'#4f8460',12)+foliage(1640,740,170,90,40,'#4f8460',12)
b+=R(0,866,1800,134,'#d9d2c6')+R(0,866,1800,5,'#efe8db')
for x in range(-600,2500,210): b+=f'<path d="M{1120+(x-1120)*.55:.0f} 868L{x} 1000" stroke="#3f3e40" stroke-width="2" opacity=".55"/>'
for y in(886,914,955): b+=R(0,y,1800,2,'#a79e90','opacity=".45"')
for x,bb,w,t in[(560,868,16,330),(430,868,22,290),(270,885,30,220)]: b+=tree(x,bb,w,t,'#3f6f55',190)
b+=T+G.church_front()+'</g>'
L=tree(70,960,46,130,'#2f5f49',330,150,90,19); Rt=foliage(1815,60,150,75,62,'#2f5f49',17)
d+=G.defs()
save('hero',1800,1000,d,b)
def raw(n,body): open(f'img/{n}.html','w').write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1000" viewBox="0 0 1800 1000"><defs>{F}{GL}{G.defs()}{G.LIGHTDEFS}</defs>{body}</svg>')
raw('left',L); raw('right',Rt); raw('lights',T+G.lights()+'</g>')
'''
exec(compile(head+hero,'x','exec'))
