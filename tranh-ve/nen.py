import math,random
r=random.Random(11)
def lerp(a,b,t): return '#'+''.join(f"{int(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}" for i in(1,3,5))
def lg(i,stops,x2=0,y2=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in stops)+'</linearGradient>'
def rg(i,stops): return f'<radialGradient id="{i}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in stops)+'</radialGradient>'
F='<filter id="b2"><feGaussianBlur stdDeviation="2"/></filter><filter id="b6"><feGaussianBlur stdDeviation="6"/></filter><filter id="b20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .55 0"/></filter>'
GL=rg('warm',[(0,'#ffe2a6',.95),(.35,'#f6bf6c',.55),(1,'#f0a850',0)])
def save(n,w,h,defs,body):
    open(f'img/{n}.html','w').write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{F}{GL}{defs}</defs>{body}<rect width="{w}" height="{h}" filter="url(#gr)" opacity=".16" style="mix-blend-mode:overlay"/></svg>')
def R(x,y,w,h,f,e=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {e}/>'
def Pa(d,f,e=''): return f'<path d="{d}" fill="{f}" {e}/>'
def C(x,y,q,f,e=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.1f}" fill="{f}" {e}/>'
def arch(x,y,w,h,f,e=''): return Pa(f"M{x-w/2:.1f} {y:.1f}V{y-h+w/2:.1f}A{w/2:.1f} {w/2:.1f} 0 0 1 {x+w/2:.1f} {y-h+w/2:.1f}V{y:.1f}z",f,e)
def cross(x,y,h,f,t=5): return R(x-t/2,y-h,t,h,f)+R(x-h*.3,y-h*.72,h*.6,t,f)
def ridge(b,a,p,w,h,step=16): return f"M0 {h}"+''.join(f"L{x} {b+a*math.sin(x/p)+a*.45*math.sin(x/(p*.37)+1)+r.uniform(-1.6,1.6):.0f}" for x in range(0,w+step,step))+f"L{w} {h}z"
def foliage(cx,cy,n,sx,sy,f,s=10,e=''):
    return f'<g fill="{f}" {e}>'+''.join(f'<ellipse cx="{(x:=r.gauss(cx,sx)):.0f}" cy="{(y:=r.gauss(cy,sy)):.0f}" rx="{s*r.uniform(.7,1.5):.0f}" ry="{s*.38:.0f}" transform="rotate({r.randint(20,150)} {x:.0f} {y:.0f})"/>' for _ in range(n))+'</g>'
def tree(x,b,w,top,f,n=170,sx=95,sy=62,s=13):
    return Pa(f"M{x-w/2} {b}Q{x-w*.3} {(b+top)/2} {x-w*.22} {top}H{x+w*.22}Q{x+w*.35} {(b+top)/2} {x+w*.6} {b}z",f)+f'<path d="M{x} {top+130}Q{x-50} {top+50} {x-95} {top-10}M{x} {top+90}Q{x+45} {top+30} {x+90} {top-30}" stroke="{f}" stroke-width="{w*.24:.0f}" fill="none"/>'+foliage(x,top-10,n,sx,sy,f,s)
def church(cx,g,k,wall,sh,roof,lit):
    X=lambda v:cx+v*k; Y=lambda v:g-v*k; P=lambda pts:"M"+"L".join(f"{X(a):.1f} {Y(b):.1f}" for a,b in pts)+"z"
    s=Pa(P([(-190,0),(-190,150),(-62,232),(62,232),(190,150),(190,0)]),wall)
    s+=Pa(P([(-204,142),(-62,236),(-62,252),(-210,154)]),roof)+Pa(P([(204,142),(62,236),(62,252),(210,154)]),roof)
    s+=Pa(P([(62,0),(62,232),(190,150),(190,0)]),sh,'opacity=".45"')
    s+=R(X(-62),Y(392),124*k,392*k,wall)+R(X(18),Y(392),44*k,392*k,sh,'opacity=".5"')
    for y in(248,330,392): s+=R(X(-70),Y(y+7),140*k,9*k,sh)
    s+=Pa(P([(-68,399),(0,500),(68,399)]),roof)+cross(cx,Y(496),58*k,roof,5*k)
    for x in(-176,-120,120,176): s+=R(X(x)-6*k,Y(160 if abs(x)>150 else 196),12*k,(160 if abs(x)>150 else 196)*k,sh,'opacity=".55"')
    s+=arch(X(-22),Y(342),26*k,40*k,'#22323a')+arch(X(22),Y(342),26*k,40*k,'#22323a')
    s+=C(X(0),Y(288),27*k,sh)+C(X(0),Y(288),22*k,lit)
    for a in range(8): s+=f'<line x1="{X(0):.1f}" y1="{Y(288):.1f}" x2="{X(22*math.cos(a*math.pi/4)):.1f}" y2="{Y(288+22*math.sin(a*math.pi/4)):.1f}" stroke="{sh}" stroke-width="{2.6*k:.1f}"/>'
    s+=arch(X(0),Y(0),78*k,142*k,sh)+arch(X(0),Y(0),62*k,130*k,lit)
    for x in(-148,-92,92,148): s+=arch(X(x),Y(34),32*k,88*k,sh)+arch(X(x),Y(37),24*k,80*k,lit)+R(X(x)-1.2*k,Y(117),2.4*k,80*k,sh)+R(X(x)-12*k,Y(78),24*k,2.4*k,sh)
    for i in range(3): s+=R(X(-90-i*16),Y(-i*7),(180+i*32)*k,7*k,lerp(wall,sh,.2+i*.25))
    return s
# 1 hero
d=lg('sky',[(0,'#1d3a4c',1),(.38,'#5b7f8a',1),(.62,'#c9b79a',1),(.8,'#f0c88f',1)])+lg('mist',[(0,'#f4dcb8',0),(.5,'#f1dcc0',.55),(1,'#f1dcc0',0)])+lg('dark',[(0,'#0b1a22',0),(.55,'#0b1a22',.72),(1,'#0b1a22',.97)])+lg('path',[(0,'#ffd891',.8),(1,'#f0b867',0)])
b=R(0,0,1800,1000,'url(#sky)')+f'<ellipse cx="1210" cy="600" rx="620" ry="420" fill="url(#warm)"/>'
for y,x,l,o in[(170,300,560,.3),(240,900,700,.28),(320,120,460,.3),(365,1250,520,.35)]: b+=f'<ellipse cx="{x+l/2}" cy="{y}" rx="{l/2}" ry="13" fill="#f6dfc0" opacity="{o}" filter="url(#b6)"/>'
b+=Pa(ridge(560,34,210,1800,1000),'#8fa09a','filter="url(#b2)" opacity=".85"')+R(0,520,1800,150,'url(#mist)')
b+=Pa(ridge(622,28,150,1800,1000),'#5d7a74')+foliage(500,628,500,560,13,'#4d6b66',9)+R(0,590,1800,150,'url(#mist)')
b+=Pa(ridge(694,16,120,1800,1000),'#35534f')+foliage(700,696,700,640,12,'#2c4945',11)
b+=church(1210,800,1.02,'#d9d0bf','#7d8784','#36474c','#ffd78e')+f'<ellipse cx="1210" cy="735" rx="170" ry="120" fill="url(#warm)" opacity=".7"/>'
b+=Pa(ridge(812,7,140,1800,1000),'#1c3533')+Pa("M1160 812H1260L1400 1000H980z",'url(#path)','opacity=".28" filter="url(#b20)"')
for x in range(0,1800,9): b+=f'<path d="M{x} 1000Q{x+r.uniform(-5,5):.0f} 860 {x+r.uniform(-14,14):.0f} {r.uniform(820,870):.0f}" stroke="#152a2a" stroke-width="2.4" fill="none" opacity=".7"/>'
for x,bb,w,t in[(560,835,16,330),(430,850,22,290),(270,880,30,220),(1650,850,24,270)]: b+=tree(x,bb,w,t,'#17302f',190)
b+=tree(70,960,46,130,'#0c1d22',330,150,90,19)+tree(1775,960,44,140,'#0c1d22',300,125,90,19)
b+=R(0,560,1800,440,'url(#dark)')
save('hero',1800,1000,d,b)
# 2 nave
b=R(0,0,1800,900,'#0d171c'); vx,vy=900,470; Z=[1,1.28,1.65,2.1,2.7,3.5,4.5,5.8]
def sec(z): s=1/z; return vx-760*s,vx+760*s,vy+400*s,vy-150*s,760*s,330*s
for i,z in enumerate(Z):
    x0,x1,yb,yt,rx,ry=sec(z);t=i/(len(Z)-1);c=lerp('#17242a','#d9ab6a',t**1.25)
    b+=Pa(f"M{x0:.0f} {yb:.0f}V{yt:.0f}A{rx:.0f} {ry:.0f} 0 0 1 {x1:.0f} {yt:.0f}V{yb:.0f}z",c)
    w=64/z
    for sd,x in((1,x0),(-1,x1)):
        cc=lerp('#22333a','#ecc78c',t**1.1); xx=x if sd>0 else x-w
        b+=R(xx,yt,w,yb-yt,cc)+R(xx+(w*.62 if sd>0 else 0),yt,w*.38,yb-yt,lerp(cc,'#ffe3b0',.28))+R(xx-w*.16,yt-14/z,w*1.32,16/z,lerp(cc,'#ffe9c4',.3))+R(xx-w*.16,yb-26/z,w*1.32,26/z,lerp(cc,'#0d171c',.3))
    b+=f'<path d="M{x0:.0f} {yt:.0f}A{rx:.0f} {ry:.0f} 0 0 1 {x1:.0f} {yt:.0f}" fill="none" stroke="{lerp("#2c4048","#ffe2ac",t**1.1)}" stroke-width="{26/z:.1f}"/>'
    if i<len(Z)-1:
        n=sec(Z[i+1]);
        for a,bx in((x0+w,n[0]),(x1-w,n[1])):
            m=(a+bx)/2;ww=abs(bx-a)*.52
            if ww>5: b+=arch(m,vy+70/z,ww,270/z,lerp('#5f7f8c','#ffe9be',t),'opacity=".85"')+f'<ellipse cx="{m:.0f}" cy="{vy-60/z:.0f}" rx="{ww*1.5:.0f}" ry="{210/z:.0f}" fill="#cfe3ea" opacity=".10" filter="url(#b20)"/>'
x0,x1,yb,yt,rx,ry=sec(5.8)
b+=f'<ellipse cx="900" cy="440" rx="330" ry="290" fill="url(#warm)"/>'
b+=arch(900,yb,150,190,'#fff0cd')+cross(900,vy+22,92,'#6b4526',7)+R(855,vy+42,90,24,'#fffaf0')+R(866,vy+64,68,8,'#c79a5c')
for x in(846,954): b+=R(x-1.5,vy+18,3,26,'#fffaf0')+C(x,vy+14,4,'#ffce62')
b+=Pa(f"M868 {yb:.0f}H932L1090 900H710z",lerp('#17242a','#e2b373',.55),'opacity=".75"')+Pa(f"M880 {yb:.0f}H920L985 900H815z",'#ffe0a0','opacity=".30" filter="url(#b6)"')
zs=[4.6-.0*i for i in range(1)]
z=4.6
while z>.95:
    s=1/z;t=min(1,(z-.95)/3.65);y=vy+400*s;c=lerp('#0b1418','#7a5531',t**.9)
    for sd in(-1,1):
        a=vx+sd*150*s;q=vx+sd*640*s;l,ri=min(a,q),max(a,q)
        b+=R(l,y-118*s,ri-l,118*s,c)+R(l,y-122*s,ri-l,7*s,lerp(c,'#ffd999',.55))+R(a-(0 if sd>0 else 16*s),y-134*s,16*s,134*s,lerp(c,'#ffd999',.28))
    z*=.862
b+=R(0,0,1800,900,'url(#vg)')
save('nave',1800,900,'<radialGradient id="vg" cy=".52" r=".72"><stop offset=".35" stop-color="#0a1318" stop-opacity="0"/><stop offset="1" stop-color="#0a1318" stop-opacity=".82"/></radialGradient>',b)
def lant(cx,cy,q,a='#c4452c',c='#f0b24a',op=1):
    s=C(cx,cy,q*2.1,'url(#warm)',f'opacity="{.6*op}"');pt=lambda R_,t:(cx+R_*math.sin(t),cy-R_*math.cos(t))
    for i in range(5):
        t=2*math.pi*i/5;A=pt(q,t);L=pt(q*.4,t-.628);Q=pt(q*.4,t+.628)
        for p,f in((L,a),(Q,c)): s+=Pa(f"M{A[0]:.1f} {A[1]:.1f}L{p[0]:.1f} {p[1]:.1f}L{cx} {cy}z",f)
    return s+C(cx,cy,q*.17,'#fff1cf')
# 3 hang đá
d=lg('n',[(0,'#0d1b2c',1),(1,'#29405a',1)])
b=R(0,0,1200,900,'url(#n)')+''.join(C(r.uniform(0,1200),r.uniform(0,420),r.uniform(.8,2.3),'#f3e8cf',f'opacity="{r.uniform(.3,.9):.2f}"') for _ in range(120))
b+=Pa("M60 900Q90 560 250 420Q340 300 520 290Q640 230 780 300Q960 340 1020 520Q1130 640 1150 900z",'#1a2529')+foliage(600,350,420,150,32,'#22342f',15)
b+=Pa("M260 900Q250 610 390 500Q590 390 800 500Q940 610 930 900z",'#5e3b20')+f'<ellipse cx="600" cy="740" rx="420" ry="300" fill="url(#warm)"/>'
for i in range(150): x=r.uniform(270,920);b+=f'<path d="M{x:.0f} {r.uniform(810,890):.0f}l{r.uniform(-50,50):.0f} {r.uniform(-14,14):.0f}" stroke="{r.choice(["#e2b05c","#b98439","#f3cf86"])}" stroke-width="3"/>'
def fig(x,g,h,rob,veil,fl):
    m=lambda v:x+fl*v*h
    return C(m(.05),g-h*.84,h*.2,'#ffe3a1','opacity=".4"')+Pa(f"M{m(-.36):.0f} {g}Q{m(-.34):.0f} {g-h*.5:.0f} {m(-.1):.0f} {g-h*.74:.0f}Q{m(.12):.0f} {g-h*.74:.0f} {m(.2):.0f} {g-h*.5:.0f}L{m(.34):.0f} {g-h*.42:.0f}L{m(.3):.0f} {g-h*.33:.0f}Q{m(.24):.0f} {g-h*.2:.0f} {m(.36):.0f} {g}z",rob)+C(m(.06),g-h*.84,h*.105,'#b98258')+Pa(f"M{m(.1):.0f} {g-h*.96:.0f}Q{m(-.12):.0f} {g-h*1.0:.0f} {m(-.1):.0f} {g-h*.8:.0f}Q{m(-.22):.0f} {g-h*.62:.0f} {m(-.26):.0f} {g-h*.42:.0f}L{m(.02):.0f} {g-h*.7:.0f}Q{m(-.02):.0f} {g-h*.86:.0f} {m(.1):.0f} {g-h*.96:.0f}z",veil)
b+=fig(420,850,270,'#31506f','#e9e0cd',1)+fig(790,850,310,'#6a4226','#8a5b33',-1)
b+=Pa("M520 850L548 762H662L690 850H672L655 800H555L538 850z",'#4a2d18')+Pa("M530 768Q605 720 680 768Q605 790 530 768z",'#f0cd82')+f'<ellipse cx="606" cy="752" rx="38" ry="14" fill="#fff6e2"/>'+C(574,748,11,'#d3a077')+f'<ellipse cx="605" cy="745" rx="150" ry="95" fill="url(#warm)" opacity=".8"/>'
b+='<path d="M640 0V120" stroke="#c9b98f" stroke-width="2"/>'+lant(640,205,92)
save('hangda',1200,900,d,b)
# 4 sách và nến
d=lg('w',[(0,'#22343c',1),(1,'#4a4a43',1)])+lg('tb',[(0,'#7c5534',1),(1,'#3a2618',1)])+lg('pg',[(0,'#e9dcc2',1),(.5,'#fff9ea',1),(1,'#d9c7a5',1)],1,0)
b=R(0,0,1200,800,'url(#w)')+arch(330,520,250,430,'#6f8f99','opacity=".5" filter="url(#b6)"')+R(0,540,1200,260,'url(#tb)')
for i in range(14): b+=f'<path d="M0 {555+i*18}Q600 {550+i*18+r.uniform(-6,6):.0f} 1200 {557+i*18}" stroke="#2c1b10" stroke-width="1.4" opacity=".35" fill="none"/>'
b+=f'<ellipse cx="560" cy="712" rx="370" ry="30" fill="#1c110a" opacity=".6" filter="url(#b6)"/>'+Pa("M210 690L300 560Q430 530 560 575Q690 530 820 560L910 690Q730 650 560 706Q390 650 210 690z",'#5a2320')+Pa("M232 676L312 556Q440 522 560 572V694Q400 640 232 676z",'url(#pg)')+Pa("M888 676L808 556Q680 522 560 572V694Q720 640 888 676z",'url(#pg)')
for i in range(8):
    y=572+i*12.5;k=i*10
    b+=f'<path d="M{330-k} {y}Q{440-k*.4:.0f} {y-18} {535} {y+14}M{790+k} {y}Q{680+k*.4:.0f} {y-18} {585} {y+14}" stroke="#8a7a60" stroke-width="2.6" fill="none" opacity=".65"/>'
b+=Pa("M556 572H572L578 740L566 728L552 742z",'#a3302a')
b+=C(985,330,330,'url(#warm)')+R(950,400,70,250,'#f3e6cb')+R(1000,400,20,250,'#c9b48c')+f'<ellipse cx="985" cy="400" rx="35" ry="9" fill="#fff6df"/><ellipse cx="985" cy="654" rx="82" ry="16" fill="#a77c43"/>'+Pa("M985 398V380",'none','stroke="#2c1b10" stroke-width="4"')+Pa("M985 300Q1012 350 985 386Q958 350 985 300z",'#ffd163')+Pa("M985 335Q998 362 985 384Q972 362 985 335z",'#fff6dc')
save('giaoly',1200,800,d,b)
# 5 đèn sao
d=lg('n',[(0,'#10202f',1),(.7,'#31495a',1),(1,'#6b6a5e',1)])
b=R(0,0,1200,800,'url(#n)')+Pa(ridge(640,18,120,1200,800),'#182a30')+church(900,735,.62,'#a9a698','#59676a','#1c2b31','#ffd78e')+f'<ellipse cx="900" cy="690" rx="140" ry="100" fill="url(#warm)" opacity=".7"/>'+Pa(ridge(728,5,90,1200,800),'#0d191e')
b+='<path d="M-20 70Q330 250 640 130T1220 90M-20 260Q240 420 520 300" stroke="#c9b98f" stroke-width="2.5" fill="none"/>'
for x,y,q in[(110,205,62),(300,262,78),(505,250,66),(705,190,56),(905,170,48),(1090,165,42),(90,395,46),(330,430,58)]: b+=f'<path d="M{x} {y-q}V{y-q-34}" stroke="#c9b98f" stroke-width="2"/>'+lant(x,y,q)
save('densao',1200,800,d,b)
# 6 bàn thợ
d=lg('w',[(0,'#2b4149',1),(1,'#46564f',1)],1,1)+lg('win',[(0,'#dbe7e4',1),(1,'#f7dfb0',1)])+lg('tb',[(0,'#a87749',1),(1,'#4d311c',1)])+lg('ray',[(0,'#ffeec8',.5),(1,'#ffeec8',0)],1,1)
b=R(0,0,1000,1200,'url(#w)')+arch(300,640,330,540,'#1f3036')+arch(300,628,300,516,'url(#win)')+R(296,112,8,516,'#1f3036')+R(150,300,300,8,'#1f3036')+R(150,460,300,8,'#1f3036')
b+=Pa("M160 260L450 180L1000 800V1000H620z",'url(#ray)','filter="url(#b6)"')
b+=R(0,850,1000,70,'url(#tb)')+R(0,846,1000,9,'#d9a870')+R(0,920,1000,280,'#2a1b11')+R(90,920,80,280,'#3f2817')+R(820,920,80,280,'#3f2817')
b+=Pa("M770 430H806V800H960V836H770z",'#c08a4f')+''.join(R(770,446+i*18,20 if i%4==0 else 11,2.5,'#4d311c') for i in range(20))
b+=Pa("M160 846V800Q165 776 200 778H470Q505 782 508 806V846z",'#8a5a33')+Pa("M205 780Q196 730 226 716Q250 714 246 740Q240 760 256 780z",'#5e3a20')+Pa("M330 782L372 694L392 700L366 782z",'#cfd6d4')+Pa("M420 780Q414 744 440 742Q462 746 456 780z",'#5e3a20')
for x,y in[(560,832),(604,838),(530,840)]: b+=f'<path d="M{x} {y}q14 -26 30 -6q4 14 -12 10" stroke="#e8c391" stroke-width="6" fill="none"/>'
b+=Pa("M592 846Q572 770 606 730H646Q680 770 660 846z",'#dfe5df')+Pa("M634 846Q668 770 640 730H646Q680 770 660 846z",'#8fa09c')
for x2,y2 in((540,430),(615,350),(680,470)):
    b+=f'<path d="M626 732Q{(626+x2)/2+8:.0f} 600 {x2} {y2+30}" stroke="#4f7352" stroke-width="7" fill="none"/>'
    for a in(-70,-35,0,35,70): b+=f'<ellipse cx="{x2}" cy="{y2-34}" rx="15" ry="46" fill="{"#fffdf4" if abs(a)<50 else "#e4e6da"}" transform="rotate({a} {x2} {y2+10})"/>'
    b+=C(x2,y2-4,8,'#e6b34a')
for a,q in((-32,150),(28,140),(-12,170)): b+=f'<ellipse cx="626" cy="{732-q/2}" rx="15" ry="{q/2}" fill="#5c8260" transform="rotate({a} 626 732)"/>'
save('xuongmoc',1000,1200,d,b)
