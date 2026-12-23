# Nhà thờ Giang Điền, toạ độ theo ảnh chụp 1360x905; nét nghiêng do ống kính được dựng thẳng lại.
import math,random
CX=712
def pts(l): return "M"+"L".join(f"{x:.1f} {y:.1f}" for x,y in l)+"z"
def P(d,f,e=''): return f'<path d="{d}" fill="{f}" {e}/>'
def B(x0,y0,x1,y1,f,e=''): return f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}" fill="{f}" {e}/>'
def Ln(l,c,w,e=''): return f'<path d="{"M"+"L".join(f"{x:.1f} {y:.1f}" for x,y in l)}" fill="none" stroke="{c}" stroke-width="{w}" {e}/>'
def El(x,y,a,b,f,e=''): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{f}" {e}/>'
INN=lambda d:401+(d-50)*(127/148)            # mép trong của mái
def defs():
    g=lambda i,a,s:f'<linearGradient id="{i}" {a}>'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{p}"/>' for o,c,p in s)+'</linearGradient>'
    v='x1="0" y1="0" x2="0" y2="1"';h='x1="0" y1="0" x2="1" y2="0"'
    return (g('gRoof',v,[(0,'#8d959c',1),(.3,'#b9bfc3',1),(1,'#d3d4d1',1)])+g('gWall',v,[(0,'#d9cdbb',1),(.35,'#efe5d3',1),(1,'#e2d4be',1)])
     +g('gGlass',v,[(0,'#111c5c',1),(1,'#22349a',1)])+g('gLit',v,[(0,'#2c47c4',1),(.55,'#4a6bea',1),(1,'#9db6ff',1)])
     +g('gSof',v,[(0,'#7d7066',1),(1,'#b5a693',1)])+g('gLow',v,[(0,'#7d7268',1),(.25,'#b0a294',1),(1,'#cabdac',1)])
     +g('gCol',h,[(0,'#f4ebdc',1),(.55,'#ddd0bd',1),(1,'#9d9183',1)])+g('gTL',h,[(0,'#bdb8b6',1),(1,'#d6d0ca',1)])+g('gTR',h,[(0,'#8b8587',1),(1,'#a39c9b',1)])
     +g('gDoor',v,[(0,'#ffdf9c',1),(1,'#f2ae58',1)])+g('gPor',v,[(0,'#ffd999',.6),(1,'#ffc879',.18)]))
def arch_window(fill):
    d=f"M{CX-48} 549V{INN(48):.0f}Q{CX-22} 377 {CX} 376Q{CX+22} 377 {CX+48} {INN(48):.0f}V549z"
    s=P(d,fill)
    f='#e9e4da'
    for dx,w in((-48,3.4),(-26,3.4),(0,1.7),(26,3.4),(48,3.4)):
        top={48:INN(48),26:381,0:376}[abs(dx)]
        s+=B(CX+dx-w/2,top,CX+dx+w/2,549,f)
    for y in(415,450,486,523): s+=B(CX-48,y-.9,CX+48,y+.9,f)
    return s
def side_window(sg,fill):
    a,m,b=127,148,169; X=lambda d:CX+sg*d
    s=P(pts([(X(a),549),(X(a),INN(a)),(X(b),INN(b)),(X(b),549)]),fill)
    for d,w in((a,3),(m,1.7),(b,3)): s+=B(X(d)-w/2,INN(d),X(d)+w/2,549,'#e9e4da')
    s+=B(min(X(a),X(m)),491,max(X(a),X(m)),492.8,'#e9e4da')+B(min(X(a),X(b)),528,max(X(a),X(b)),529.8,'#e9e4da')
    return s
def door(x0,x1,n,glass):
    w=x1-x0; s=B(x0,599,x1,619,'#1b1a26')+Ln([(x0,620),(x1,620)],'#d8ccba',2)
    s+=B(x0-2.5,623,x1+2.5,704,'#86402f')+B(x0+1,627,x1-1,681,glass)+B(x0+1,681,x1-1,703,'#7f96a0')
    for i in range(1,n): s+=B(x0+w*i/n-1,627,x0+w*i/n+1,681,'#8f8a86')
    for i in range(1,n): s+=B(x0+w*i/n-.7,599,x0+w*i/n+.7,619,'#6d6660')
    return s+B(x0+1,652,x1-1,653.6,'#8f8a86')
DOORS=[(541,584,2),(665,773,4),(858,911,2)]
COLS=[(601,613),(823,838),(971,985),(1042,1054)]
def portico(glass):
    s=B(490,596,962,706,'url(#gLow)')
    s+=''.join(Ln([(490,y),(962,y)],'#8d8072',.5,'opacity=".45"') for y in range(606,706,8))+''.join(Ln([(x,600),(x,706)],'#8d8072',.5,'opacity=".35"') for x in range(498,962,10))
    for x in(494,618,626,647,812,804,787,953): s+=B(x-2.5,596,x+2.5,706,'#d9ccba')+B(x+1.2,596,x+2.5,706,'#94887b')
    for a in DOORS: s+=door(*a,glass)
    for x in(511,593,846,928): s+=B(x-5,606,x+5,625,'#17171b')+El(x,612,2.6,2.6,'#3a3a40')+El(x,619,3.2,3.2,'#3a3a40')
    for x in(511,916): s+=B(x-1,649,x+23,675,'#5b5048')+B(x+1.5,651.5,x+20.5,672.5,'#d5d4d2')+El(x+11,660,3.5,5,'#aaa8a6')
    for x in(636,783): s+=B(x,653,x+13,664,'#a69a88')+Ln([(x+2,656.5),(x+11,656.5)],'#6e6458',1)+Ln([(x+2,660.5),(x+11,660.5)],'#6e6458',1)
    return s
def tower():
    cx=1162
    def edge(y):
        t=(y-160)/(560-160); return cx-31-10*t, cx-5-1*t, cx+31+10*t
    def L(u,y): a,b,_=edge(y); return a+(b-a)*u,y
    def F(u,y): _,b,c=edge(y); return b+(c-b)*u,y
    def oval(M,u0,u1,y0,y1,n=28):
        # bo tròn hai đầu, hai cạnh thẳng
        um,uw=(u0+u1)/2,(u1-u0)/2; r=[]
        for i in range(n):
            a=2*math.pi*i/n; c,s=math.cos(a),math.sin(a)
            r.append(M(um+uw*math.copysign(abs(c)**.62,c),(y0+y1)/2+(y1-y0)/2*math.copysign(abs(s)**.9,s)))
        return pts(r)
    sh=lambda M,d:(lambda u,y:(M(u,y)[0]+d,y))
    lf=pts([L(0,205),L(1,160),L(1,556),L(0,556)]); ff=pts([F(0,160),F(1,170),F(1,556),F(0,556)])
    lo=[(.17,.8,316,403),(.17,.8,427,502)]; fo=[(.2,.84,314,391),(.2,.84,426,489)]
    bell=lambda M:pts([M(.14,206),M(.5,192),M(.86,206),M(.86,302),M(.14,302)])
    low=lambda M,a,b:pts([M(.18,a),M(.84,a),M(.84,b),M(.18,b)])
    # thành trong của các ô trống, lệch sang phải để thấy bề dày
    s=P(lf+''.join(oval(sh(L,4.5),*o) for o in lo),'#5f5a5d','fill-rule="evenodd"')+P(ff+''.join(oval(sh(F,4.5),*o) for o in fo),'#544f54','fill-rule="evenodd"')
    s+=P(lf+''.join(oval(L,*o) for o in lo),'url(#gTL)','fill-rule="evenodd"')
    s+=P(bell(F),'#2e2b32')
    for x,y,k in((.5,226,1),(.45,250,1.25),(.55,281,1.25)):
        a,b=F(x,y); s+=P(f"M{a-7*k} {b+11*k}Q{a-5*k} {b+7*k} {a-4.5*k} {b}Q{a} {b-6*k} {a+4.5*k} {b}Q{a+5*k} {b+7*k} {a+7*k} {b+11*k}z",'#6f7780')+Ln([(a-7*k,b+11*k),(a+7*k,b+11*k)],'#a9b0b5',1.4)+El(a,b+12.5*k,1.6,1.6,'#c2925a')
    s+=P(low(F,396,412),'#4a454b')+P(low(F,500,521),'#7b6250')+P(low(F,528,556),'#7b6250')
    s+=P(ff+''.join(oval(F,*o) for o in fo)+bell(F)+low(F,396,412)+low(F,500,521)+low(F,528,556),'url(#gTR)','fill-rule="evenodd"')
    for y in(219,243,272,299): s+=P(pts([F(.1,y),F(.9,y),F(.9,y+5),F(.1,y+5)]),'#b9b1ad')+Ln([F(.1,y+5.5),F(.9,y+5.5)],'#3d393f',1)
    for y in(392,411,490,521): s+=P(pts([F(.08,y),F(.92,y),F(.92,y+5.5),F(.08,y+5.5)]),'#b9b1ad')
    s+=Ln([L(1,160),L(1,556)],'#e6e0d8',1.3)+Ln([L(0,205),L(1,160),F(1,170)],'#ece7df',1.6)
    r=random.Random(3)
    for _ in range(46):
        u,y=r.random(),r.uniform(205,540); x,_y=L(u,y); s+=Ln([(x,y),(x,y+r.uniform(6,26))],'#7d777a',.8,'opacity=".28"')
    # thánh giá trắng trên đỉnh
    x=cx-3; s+=P(pts([(x-3.5,166),(x+3.5,166),(x+3,122),(x-3,122)]),'#f4f6f7')+P(pts([(x+.8,166),(x+3.5,166),(x+3,122),(x+.8,122)]),'#bcc8d0')+P(pts([(x-19,133),(x+19,133),(x+19,140),(x-19,140)]),'#f4f6f7')+B(x-19,138,x+19,140,'#bcc8d0')
    return s
def fascia(x0,x1,y0,y1,seed):
    r=random.Random(seed); s=B(x0,y0,x1,y1,'#8d5238'); x=x0
    while x<x1:
        w=r.uniform(7,15); m=y0+(y1-y0)*r.uniform(.35,.65)
        for a,b in((y0+1.5,m-.5),(m+.5,y1-.8)):
            j=r.uniform(-2.5,2.5); s+=P(pts([(max(x0,x+.5),a),(min(x1,x+w-.5+j),a),(min(x1,x+w-.5),b),(max(x0,x+.5+j),b)]),r.choice(['#a8643f','#96543a','#b5744c','#8a4d3a','#9f6a52','#ad5f45','#7f4b3c']))
        x+=w
    return s+B(x0-1,y0-2,x1+1,y0+1,'#4e4a4c')+B(x0,y1-1.2,x1,y1,'#5c3527')
def rail(top,h,step=5.2):
    s='';acc=0
    for (x0,y0),(x1,y1) in zip(top,top[1:]):
        n=max(1,int(abs(x1-x0)/step))
        for i in range(n+1):
            t=i/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t; big=i in(0,n); s+=Ln([(x,y),(x,y+h)],'#5d6b7c' if big else '#76859a',2.6 if big else 1.1)
    return s+Ln(top,'#aab7c6',2.8)+Ln([(x,y+6) for x,y in top],'#76859a',1.3)+Ln([(x,y+h-3) for x,y in top],'#76859a',1.3)
def bush(x,y,q,c='#3f6b45',l='#6b9a58'): return El(x,y,q,q*.78,c)+El(x-q*.22,y-q*.24,q*.66,q*.46,l,'opacity=".75"')
def joseph(x=325):
    # tượng Thánh Giuse trên bệ đá
    s=P(f"M{x-17} 716Q{x-20} 690 {x-15} 678Q{x} 672 {x+15} 677Q{x+19} 692 {x+17} 716z",'#a0714c')+P(f"M{x+2} 716Q{x-2} 694 {x+4} 677L{x+15} 677Q{x+19} 692 {x+17} 716z",'#7f5638')+B(x-14,671,x+13,679,'#e8ecef')+B(x-13,673.5,x+4,677.5,'#2d4c93')
    s+=P(f"M{x-11} 671Q{x-13} 640 {x-9} 622Q{x-6} 613 {x} 612Q{x+8} 613 {x+10} 623Q{x+12} 645 {x+10} 671z",'#f3f5f7')
    s+=P(f"M{x+2} 671Q{x+6} 645 {x+3} 616Q{x+9} 616 {x+10} 623Q{x+12} 645 {x+10} 671z",'#c3cdd6')
    for a,b in((-6,-7),(-1,0),(6,6)): s+=Ln([(x+a,634),(x+b,669)],'#aeb9c4',1)
    s+=P(f"M{x-9} 624Q{x-12} 634 {x-5} 639L{x+5} 633L{x+4} 629L{x-3} 632z",'#dde4ea')
    return s+El(x+1,605.5,5.2,6.6,'#f3f5f7')+P(f"M{x-3} 607Q{x+1} 618 {x+5} 607z",'#d2dae1')+P(f"M{x-4.6} 604Q{x+1} 595 {x+6.4} 604Q{x+1} 600 {x-4.6} 604z",'#c3cdd6')
def pine(x,y,k=1):
    s=Ln([(x,y),(x-6*k,y-25*k),(x+5*k,y-48*k),(x,y-78*k)],'#3b2b22',5*k)+Ln([(x-5*k,y-24*k),(x-32*k,y-36*k)],'#3b2b22',3*k)+Ln([(x+3*k,y-42*k),(x+30*k,y-50*k)],'#3b2b22',3*k)
    for dx,dy,w in((-34,-34,24),(30,-30,25),(-8,-20,26),(34,-50,20),(-30,-56,20),(4,-48,25),(-14,-68,18),(18,-68,16),(0,-84,14)):
        s+=El(x+dx*k,y+dy*k,w*k,8*k,'#24492f')+El(x+dx*k-2*k,y+dy*k-3*k,w*.8*k,4.6*k,'#55814d')
    return s
def relief():
    r=random.Random(8); s=B(1146,607,1266,688,'#e3dccd')+B(1146,683,1266,688,'#a89d8c')+B(1153,614,1259,680,'#2a231d')
    # mười ba dáng người của bức Tiệc Ly bằng đồng
    for i in range(13):
        x=1160+i*7.7; y=640+abs(i-6)*.6-(4 if i==6 else 0)
        s+=El(x,y,2.8,3.4,'#a5834e')+P(f"M{x-4} {y+20}Q{x-4} {y+4} {x} {y+4}Q{x+4} {y+4} {x+4} {y+20}z",r.choice(['#7c6038','#8b6d42','#6b522f']))
    return s+B(1157,660,1255,664,'#a5834e')+B(1157,664,1255,674,'#5d4729')+P("M1186 634Q1206 612 1226 634z",'#4a3922')+B(1166,688,1246,702,'#6f675e')+''.join(B(1170+i*7,691,1174+i*7,699,'#3b3733') for i in range(11))
def steps():
    s='';n=7;T,Bt=708,762; e=lambda t:(442-120*t,1014+146*t,646-9*t,790+11*t)
    for i in range(n):
        a,b=i/n,(i+1)/n; y0,y1=T+(Bt-T)*a**1.08,T+(Bt-T)*b**1.08; m=y0+(y1-y0)*.45
        l,rr,c,d=e(b)
        s+=B(l,y0,rr,m,'#e6b36a')+B(l,m,rr,y1,'#bd8540')+B(c,y0,d,m,'#b9546c')+B(c,m,d,y1,'#8d3950')+B(l,m-.9,rr,m+.5,'#f8e8c8')
    l,rr,c,d=e(1);a=e(0)
    return s+Ln([(a[2],T),(c,Bt)],'#f3dfc8',1.8)+Ln([(a[3],T),(d,Bt)],'#f3dfc8',1.8)+B(436,703,1020,709,'#33302f')
def church_front(glass='#1d1b33',win='url(#gGlass)'):
    m=lambda l:[(CX-x,y) for x,y in l]+[(CX+x,y) for x,y in reversed(l)]
    s=El(330,662,60,34,'#24432f')+El(1290,664,70,38,'#24432f')
    s+=tower()
    # mặt tiền phía trên mái hiên
    s+=P(pts(m([(205,552),(205,520),(50,390),(0,366)])),'url(#gWall)')
    for d in(74,100): s+=''.join(Ln([(CX+k*d,INN(d)),(CX+k*d,549)],'#b9ac98',.9) for k in(-1,1))
    s+=''.join(Ln([(CX+k*50,490),(CX+k*126,490)],'#b9ac98',.9) for k in(-1,1))
    s+=arch_window(win)+side_window(-1,win)+side_window(1,win)
    hood=f"M{CX-250} 508H{CX-212}L{CX} 297L{CX+212} 508H{CX+250}V526L{CX+224} 543L{CX+198} {INN(198):.0f}L{CX+50} 401Q{CX+22} 375 {CX} 374Q{CX-22} 375 {CX-50} 401L{CX-198} {INN(198):.0f}L{CX-224} 543L{CX-250} 526z"
    s+=f'<path d="M{CX-198} {INN(198)+7:.0f}L{CX-50} 408Q{CX-22} 383 {CX} 382Q{CX+22} 383 {CX+50} 408L{CX+198} {INN(198)+7:.0f}" fill="none" stroke="#5f5648" stroke-width="7" opacity=".28"/>'
    s+=P(hood,'url(#gRoof)')+Ln([(CX-198,INN(198)),(CX-50,401)],'#f6f1e8',2.4)+Ln([(CX+198,INN(198)),(CX+50,401)],'#f6f1e8',2.4)+f'<path d="M{CX-50} 401Q{CX-22} 375 {CX} 374Q{CX+22} 375 {CX+50} 401" fill="none" stroke="#f6f1e8" stroke-width="2.4"/>'
    s+=Ln([(CX-250,508),(CX-212,508),(CX,297),(CX+212,508),(CX+250,508)],'#6f777e',2)
    for k in(-1,1): s+=P(pts([(CX+k*250,526),(CX+k*224,543),(CX+k*198,INN(198)),(CX+k*205,522)]),'#8c9094')
    r=random.Random(5)
    for _ in range(120):
        d=r.uniform(4,205);k=r.choice((-1,1));y0=297+d*(211/212); s+=Ln([(CX+k*d,y0+2),(CX+k*d,y0+r.uniform(8,30))],'#6f777e',1,'opacity=".22"')
    s+=B(CX-2.6,306,CX+2.6,368,'#c23a45')+B(CX-19,320,CX+19,325,'#c23a45')+B(CX+1,306,CX+2.6,368,'#8f2632')+B(CX-19,323.6,CX+19,325,'#8f2632')
    # hiên trước
    s+=P(pts([(398,690),(414,592),(476,592),(476,690)]),'#cbbfae')+El(424,634,11,16,'#5d4a3a')+El(424,634,7,11,'#a58a5e')
    s+=B(476,592,490,706,'#7c8f77','opacity=".5"')+B(962,592,1118,706,'#8ea39a','opacity=".35"')
    s+=portico(glass)
    s+=P(pts([(342,572),(1130,572),(1090,600),(392,600)]),'url(#gSof)')
    s+=B(1003,596,1013,704,'#a08a76')
    for a,b in COLS: s+=B(a,596 if a<1000 else 594,b,706,'url(#gCol)')+(B((a+b)/2-.8,596,(a+b)/2+.8,706,'#9d9183') if b-a<16 and a<900 else '')
    for x in(402,419,431,446,457,470): s+=B(x,592,x+6,690,'url(#gCol)')
    s+=B(392,688,480,706,'#8f979c')
    # chân tháp và mái hiên bên phải
    s+=B(1121,570,1160,690,'#7d6350')+B(1160,570,1205,690,'#927763')+B(1168,578,1196,640,'#1f1b1c')
    s+=P(pts([(1118,573),(1340,573),(1270,598),(1118,598)]),'url(#gSof)')
    s+=fascia(1118,1340,551,573,2)+fascia(340,1132,548,572,1)
    for x in(352,1108,1330): s+=Ln([(x,548),(x,540)],'#3a3d42',1.8)+P(pts([(x-7,533),(x+7,533),(x+6,541),(x-6,541)]),'#3a3d42')+B(x-5,535,x+5,539.5,'#cfe0a8')
    s+=relief()
    s+=steps()
    # bồn cây hai bên
    s+=P("M180 762V738Q250 728 330 734L366 740L322 762z",'#4f7d42')+P("M1160 764V738Q1250 730 1362 736V764z",'#4f7d42')
    for x,y,q in((262,690,13),(268,712,11),(286,664,14),(293,692,15),(303,650,11),(352,700,14),(362,714,12)): s+=Ln([(x,y),(x+4,730)],'#3b2b22',2.5)+bush(x,y,q)
    s+=bush(238,722,18)+P("M284 728Q292 712 300 720Q308 710 318 728z",'#e5c652')+El(292,725,4,3,'#c95a80')+El(305,726,4,3,'#c95a80')+El(276,731,15,9,'#9b8a7a')+joseph()
    s+=pine(1098,722,1)+bush(1138,722,20,'#2f5738')+bush(1297,724,32)+bush(1348,722,24)+El(1240,735,19,9,'#8c7a70')
    s+=B(176,752,326,763,'#c79a66')+B(1158,755,1364,765,'#7c7068')
    return s+rail([(184,726),(326,726),(438,680),(458,680)],28)+rail([(1002,680),(1016,680),(1158,730),(1364,732)],28)
def lights():
    # ánh đèn, chồng khít lên bản trên
    s=arch_window('url(#gLit)')+side_window(-1,'url(#gLit)')+side_window(1,'url(#gLit)')
    s+=B(490,600,962,703,'url(#gPor)')+''.join(door(*a,'url(#gDoor)') for a in DOORS)
    for x in(560,650,718,790,884): s+=El(x,598,16,3,'#fff0c8')
    s+=El(CX,705,300,20,'url(#warm)')+El(CX,660,330,95,'url(#warm)','opacity=".55"')+El(CX,480,150,140,'url(#cool)','opacity=".6"')
    for a,b in COLS[:3]: s+=B(a,600,b,706,'url(#gCol)')
    return s+El(1164,250,16,58,'url(#warm)','opacity=".75"')
LIGHTDEFS='<radialGradient id="cool"><stop offset="0" stop-color="#86a4ff" stop-opacity=".55"/><stop offset="1" stop-color="#86a4ff" stop-opacity="0"/></radialGradient>'
