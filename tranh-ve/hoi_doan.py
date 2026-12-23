src=open('nen.py').read()
exec(src[:src.index('# 1 hero')])
exec("def lant"+src.split("def lant",1)[1].split("\n# ",1)[0]) if "def lant" in src else None
# gian hàng
d=lg('n',[(0,'#0f1f30',1),(.6,'#2f4656',1),(1,'#76695a',1)])+lg('gd',[(0,'#5b4635',1),(1,'#17191b',1)])
b=R(0,0,1800,900,'url(#n)')+''.join(C(r.uniform(0,1800),r.uniform(0,300),r.uniform(.8,2.2),'#f3e8cf',f'opacity="{r.uniform(.2,.8):.2f}"') for _ in range(110))
b+=Pa(ridge(560,16,160,1800,900),'#1d3038')+church(900,625,.74,'#a9a698','#59676a','#1c2b31','#ffd78e')+f'<ellipse cx="900" cy="590" rx="190" ry="120" fill="url(#warm)" opacity=".6"/>'
b+=R(0,610,1800,290,'url(#gd)')
def nguoi(x,g,h,c,t,f='#1c1714'):
    return Pa(f"M{x-h*.15:.0f} {g}V{g-h*.62:.0f}Q{x-h*.14:.0f} {g-h*.78:.0f} {x} {g-h*.78:.0f}Q{x+h*.14:.0f} {g-h*.78:.0f} {x+h*.15:.0f} {g-h*.6:.0f}V{g}z",c)+R(x-h*.045,g-h*.84,h*.09,h*.1,t)+C(x,g-h*.89,h*.085,t)+Pa(f"M{x-h*.095:.0f} {g-h*.86:.0f}Q{x-h*.1:.0f} {g-h*1.0:.0f} {x} {g-h*1.0:.0f}Q{x+h*.1:.0f} {g-h*1.0:.0f} {x+h*.095:.0f} {g-h*.86:.0f}Q{x} {g-h*.95:.0f} {x-h*.095:.0f} {g-h*.86:.0f}z",f)
def lung(x,g,h,c,q,nu):
    s=''.join(Pa(f"M{x+a*h:.0f} {g-h*.5:.0f}h{h*.115:.0f}l{-h*.012:.0f} {h*.48:.0f}h{-h*.09:.0f}z",q)+f'<ellipse cx="{x+a*h+h*.055:.0f}" cy="{g-h*.008:.0f}" rx="{h*.06:.0f}" ry="{h*.022:.0f}" fill="#0e0c0b"/>' for a in(-.125,.01))
    s+=Pa(f"M{x-h*.13:.0f} {g-h*.42:.0f}L{x-h*.125:.0f} {g-h*.72:.0f}Q{x-h*.12:.0f} {g-h*.81:.0f} {x} {g-h*.82:.0f}Q{x+h*.12:.0f} {g-h*.81:.0f} {x+h*.125:.0f} {g-h*.72:.0f}L{x+h*.13:.0f} {g-h*.42:.0f}z",c)
    for k in(-1,1): s+=f'<path d="M{x+k*h*.125:.0f} {g-h*.75:.0f}Q{x+k*h*.2:.0f} {g-h*.6:.0f} {x+k*h*.16:.0f} {g-h*.45:.0f}" stroke="{c}" stroke-width="{h*.058:.0f}" fill="none" stroke-linecap="round"/>'+C(x+k*h*.158,g-h*.435,h*.026,'#9a6d4e')
    s+=R(x-h*.035,g-h*.86,h*.07,h*.07,'#9a6d4e')+f'<ellipse cx="{x}" cy="{g-h*.92:.0f}" rx="{h*.068:.0f}" ry="{h*.08:.0f}" fill="#120e0c"/>'
    if nu: s+=Pa(f"M{x-h*.068:.0f} {g-h*.92:.0f}H{x+h*.068:.0f}Q{x+h*.08:.0f} {g-h*.74:.0f} {x} {g-h*.71:.0f}Q{x-h*.08:.0f} {g-h*.74:.0f} {x-h*.068:.0f} {g-h*.92:.0f}z",'#120e0c')
    return s
def gian(x,g,w,c1,c2):
    s=R(x+14,g-330,w-28,330,'#2a1d14')+f'<ellipse cx="{x+w/2}" cy="{g-190}" rx="{w*.55:.0f}" ry="190" fill="url(#warm)"/>'
    for i in range(2): s+=R(x+40,g-262+i*52,w-80,7,'#7c5534')+''.join(R(x+52+k*31,g-262+i*52-r.uniform(18,30),19,24,r.choice(['#c4622d','#e2b05c','#5c8260','#a3302a','#e9dcc2'])) for k in range(int((w-110)/31)))
    for k in range(2): s+=nguoi(x+w*(.32+.36*k),g-60,220,['#e9e0cd','#b3392f'][k],'#c8956c')
    s+=R(x+8,g-120,w-16,120,'#7a4f2f')+R(x,g-132,w,16,'#b98450')
    for k in range(int((w-60)/46)):
        q=x+48+k*46; s+=f'<ellipse cx="{q}" cy="{g-134}" rx="19" ry="7" fill="#e9dcc2"/><ellipse cx="{q}" cy="{g-141}" rx="14" ry="9" fill="{r.choice(["#c4622d","#d99a3d","#5c8260","#a3302a"])}"/>'
    for q in(x+8,x+w-18): s+=R(q,g-390,10,390,'#4a3220')
    n=8;u=(w+60)/n
    for i in range(n): a=x-30+i*u; s+=Pa(f"M{x+20+i*(w-40)/n:.0f} {g-440}H{x+20+(i+1)*(w-40)/n:.0f}L{a+u:.0f} {g-345}Q{a+u:.0f} {g-318} {a+u/2:.0f} {g-316}Q{a:.0f} {g-318} {a:.0f} {g-345}z",c1 if i%2 else c2)
    return s
b+=gian(90,770,430,'#a3302a','#f0e4cb')+gian(1280,770,430,'#a3302a','#f0e4cb')
b+=gian(1640,810,460,'#d99a3d','#f0e4cb')+gian(-280,810,440,'#d99a3d','#f0e4cb')
for p in((-20,150,480,330,900,150),(900,150,1320,330,1820,130)):
    x0,y0,x1,y1,x2,y2=p; b+=f'<path d="M{x0} {y0}Q{x1} {y1} {x2} {y2}" stroke="#c9b98f" stroke-width="2.5" fill="none"/>'
    for i in range(1,13): t=i/13;X=(1-t)**2*x0+2*t*(1-t)*x1+t*t*x2;Y=(1-t)**2*y0+2*t*(1-t)*y1+t*t*y2; b+=C(X,Y+13,30,'url(#warm)')+C(X,Y+13,7,'#fff0c9')
for i,(x,g,h,c) in enumerate(((800,740,165,'#4f7396'),(850,744,150,'#c9b48c'),(1010,748,170,'#7f9a7f'),(610,800,235,'#d8cfba'),(695,812,222,'#a3302a'),(1120,815,235,'#4f6b7a'),(1205,808,215,'#d99a3d'),(565,880,280,'#39505c'),(1065,890,285,'#b9553a'))): b+=f'<ellipse cx="{x}" cy="{g}" rx="{h*.22:.0f}" ry="8" fill="#0c0f11" opacity=".5"/>'+lung(x,g,h,c,['#1b232a','#2a3440','#3a2d26'][i%3],i%2)
save('gianhang',1800,900,d,b)
# lớp giáo lý
d=lg('w',[(0,'#3c5560',1),(1,'#6f7f7c',1)])+lg('win',[(0,'#dbe7e4',1),(1,'#f7dfb0',1)])+lg('ray',[(0,'#ffeec8',.42),(1,'#ffeec8',0)],.6,1)+lg('fl',[(0,'#5d4a3a',1),(1,'#1a1815',1)])
b=R(0,0,1800,900,'url(#w)')+R(0,560,1800,340,'url(#fl)')+R(0,548,1800,14,'#2c3d44')
for x in(180,1620): b+=arch(x,470,230,390,'#22343c')+arch(x,460,204,368,'url(#win)')+R(x-4,95,8,365,'#22343c')+R(x-102,235,204,8,'#22343c')+R(x-102,345,204,8,'#22343c')
b+=Pa("M80 200L282 130L900 900H380z",'url(#ray)','filter="url(#b6)"')
b+=R(520,150,760,330,'#8a5a33')+R(538,168,724,294,'#1f3b38')+cross(900,140,96,'#c08a4f',11)
b+='<g stroke="#e9e6d8" stroke-width="5" fill="none" opacity=".75" stroke-linecap="round"><path d="M600 235H800M600 285H760M600 335H790M600 385H700"/><path d="M1010 385Q1010 300 1090 300Q1170 300 1170 385zM1090 300V240M1068 262H1112"/></g>'
b+=nguoi(1370,610,350,'#e9e6dc','#c8956c')+Pa("M1330 385L1370 345L1408 385L1378 372L1386 470L1370 480L1354 470L1362 372z",'#1d4e79')
b+=R(1430,520,230,14,'#a87749')+R(1444,534,14,110,'#5e3a20')+R(1632,534,14,110,'#5e3a20')+Pa("M1500 520Q1530 504 1550 514Q1572 504 1600 520z",'#f3e6cb')
KH=['#a3302a','#d99a3d','#1d4e79']
def em(x,g,k,m,nu):
    s=Pa(f"M{x-92*k:.0f} {g}Q{x-96*k:.0f} {g-120*k:.0f} {x-34*k:.0f} {g-136*k:.0f}H{x+34*k:.0f}Q{x+96*k:.0f} {g-120*k:.0f} {x+92*k:.0f} {g}z",'#ece8dc')
    s+=R(x-17*k,g-162*k,34*k,40*k,'#b98660')
    s+=C(x-50*k,g-196*k,11*k,'#b98660')+C(x+50*k,g-196*k,11*k,'#b98660')
    s+=Pa(f"M{x-52*k:.0f} {g-205*k:.0f}A{52*k:.0f} {56*k:.0f} 0 0 1 {x+52*k:.0f} {g-205*k:.0f}Q{x+50*k:.0f} {g-(120 if nu else 158)*k:.0f} {x} {g-(108 if nu else 150)*k:.0f}Q{x-50*k:.0f} {g-(120 if nu else 158)*k:.0f} {x-52*k:.0f} {g-205*k:.0f}z",'#1d1613')
    return s.replace('zzz','')+Pa(f"M{x-52*k:.0f} {g-134*k:.0f}Q{x} {g-112*k:.0f} {x+52*k:.0f} {g-134*k:.0f}L{x} {g-50*k:.0f}z",m)+(Pa(f"M{x-40*k:.0f} {g-190*k:.0f}Q{x} {g-90*k:.0f} {x+40*k:.0f} {g-190*k:.0f}z",'#1d1613') if nu else '')
for row,(g,k,n,x0,dx) in enumerate(((690,.62,7,330,190),(815,.86,6,250,260),(1000,1.2,5,180,360))):
    for i in range(n): b+=em(x0+i*dx,g,k,KH[row],(i+row)%2)
    for i in range(n): b+=R(x0+i*dx-dx*.42,g-34*k,dx*.84,16*k,'#a87749')+R(x0+i*dx-dx*.42,g-18*k,dx*.84,60*k,'#5e3a20')
save('lophoc',1800,900,d,b)
