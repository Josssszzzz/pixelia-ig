"""Personajes de caricatura con esqueleto: poses, emociones, boca con la voz."""
import math, cairocffi as C
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
INK=hx("1B1622"); PI=math.pi
def mez(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def osc(c,k=.22): return mez(c,hx("1a1038"),k)

# manos (izq x,y, der x,y), inclinacion, cabeza, bajar cuerpo
POSES={
 "idle":(-128,-296,128,-296,0,0,0),"hablar":(-128,-296,185,-520,.02,.03,0),"explicar":(-195,-500,195,-520,0,0,0),
 "cruzados":(75,-470,-75,-445,0,0,0),"sorpresa":(-105,-640,105,-640,-.05,-.03,-8),"llorar":(-42,-690,42,-690,.05,.16,14),
 "senalar":(-128,-296,300,-590,.05,.03,0),"telefono":(-60,-470,75,-520,.04,.14,0),"llamada":(-128,-296,112,-700,0,.05,0),
 "enojo":(-135,-420,135,-420,.07,.05,0),"encoger":(-225,-520,225,-520,0,.1,6),"celebrar":(-200,-880,200,-880,0,-.05,-14),
 "dar":(130,-455,215,-470,.04,.03,0),"pensar":(60,-450,42,-630,0,.08,0),"cabeza":(-100,-800,100,-800,.02,.08,8),
 "cadera":(-100,-360,100,-360,0,0,0),"tocar":(-128,-296,235,-640,.05,0,0),"teclear":(60,-430,170,-430,.06,.06,0),"triste":(-105,-335,105,-335,.05,.2,16),
 "saludar":(-128,-296,195,-800,0,-.04,0),"reir":(-70,-430,75,-420,-.07,-.12,4),"corazon":(20,-500,-10,-520,.03,.1,0)}
# ceja interior, ceja exterior, apertura de ojo, curva de boca
EMO={"neutral":(0,0,1,.15),"feliz":(-6,-4,.95,1),"enojo":(16,-10,.8,-.7),"triste":(-16,8,.75,-.8),"sorpresa":(-20,-18,1.25,-.1),
 "miedo":(-20,2,1.2,-.6),"duda":(8,-16,.85,-.15),"risa":(-10,-6,.12,1.3),"culpa":(-14,6,.6,-.45),"presumido":(4,-14,.55,.8),"cansado":(-4,6,.45,-.25),"llanto":(-20,10,.1,-1.2)}
KEYS=("lx","ly","rx","ry","lean","head","dy","bi","bo","ojo","curva")
def objetivo(st): return dict(zip(KEYS,POSES[st["pose"]]+EMO[st["emo"]]))

def path(c,pts,cl=True):
    c.new_path();c.move_to(*pts[0])
    for p in pts[1:]:
        c.curve_to(*p) if len(p)==6 else c.line_to(*p)
    if cl:c.close_path()
def fillo(c,col,w=9,sh=None):
    """relleno + contorno de tinta; sh=(dx,dy) pinta sombra plana dentro de la figura"""
    p=c.copy_path();c.set_source_rgb(*col);c.fill()
    if sh:
        c.save();c.append_path(p);c.clip();c.translate(*sh);c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
        c.rectangle(-3000,-3000,6000,6000);c.append_path(p);c.set_source_rgba(*hx("2a1050"),.24);c.fill();c.restore();c.set_fill_rule(C.FILL_RULE_WINDING)
    c.append_path(p)
    if w:c.set_source_rgb(*INK);c.set_line_width(w);c.set_line_join(1);c.stroke()
    else:c.new_path()
def oval(c,x,y,a,b):
    c.new_path();c.save();c.translate(x,y);c.scale(a,b);c.arc(0,0,1,0,2*PI);c.restore()
def tubo(c,pts,col,w,o=9):
    c.set_line_cap(1);c.set_line_join(1)
    for ww,cc in ((w+2*o,INK),(w,col)):
        c.new_path();c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.set_line_width(ww);c.set_source_rgb(*cc);c.stroke()
def linea(c,pts,w=8,col=INK):
    c.new_path();c.move_to(*pts[0])
    for p in pts[1:]:c.curve_to(*p) if len(p)==6 else c.line_to(*p)
    c.set_line_cap(1);c.set_line_width(w);c.set_source_rgb(*col);c.stroke()
def curvo(c,s,e,h,col,w,o=8):
    k=.72;p=[s,(s[0]+(e[0]-s[0])*k,s[1]+(e[1]-s[1])*k,h[0]+(e[0]-h[0])*k,h[1]+(e[1]-h[1])*k,h[0],h[1])]
    for ww,cc in ((w+2*o,INK),(w,col)):linea(c,p,ww,cc)
def codo(s,h,sg,a=140,b=135):
    dx,dy=h[0]-s[0],h[1]-s[1];d=max(1,math.hypot(dx,dy))
    if d>a+b-2:k=(a+b-2)/d;dx*=k;dy*=k;d=a+b-2
    h=(s[0]+dx,s[1]+dy);A=math.acos(max(-1,min(1,(a*a+d*d-b*b)/(2*a*d))));t=math.atan2(dy,dx)
    e1,e2=[(s[0]+a*math.cos(t+q*A),s[1]+a*math.sin(t+q*A)) for q in(1,-1)]
    # el codo va hacia afuera y abajo
    return (max((e1,e2),key=lambda e:e[0]*sg+e[1]*.35),h)

def pelo_atras(c,p):
    st,col=p.get("pelo","corto"),p["cpelo"]
    if st=="largo":
        path(c,[(-104,-720),(-120,-830,-60,-850,0,-850),(60,-850,120,-830,108,-720),(118,-640,128,-600,112,-545),(60,-520,-60,-520,-112,-545),(-128,-600,-114,-650,-104,-720)]);fillo(c,osc(col,.15),9)
    elif st=="chongo":oval(c,0,-858,52,46);fillo(c,col,9,(-10,-10))
    elif st=="rizado":
        for i in range(9):
            a=PI*(.93+1.14*i/8);oval(c,math.cos(a)*92,-735+math.sin(a)*88,46,46);fillo(c,osc(col,.1),9)
    elif st=="cola":path(c,[(60,-800),(170,-830,190,-700,150,-610),(130,-650,110,-700,70,-740)]);fillo(c,col,9,(-10,-6))
def pelo_frente(c,p,f):
    st,col=p.get("pelo","corto"),p["cpelo"];s=(-14,-10)
    if st=="calvo":
        for q in(-1,1):path(c,[(q*98,-760),(q*122,-740,q*118,-690,q*96,-690),(q*88,-720)]);fillo(c,col,8)
        return
    if st=="gorra":
        path(c,[(-104,-752),(-104,-850,-50,-862,0,-862),(60,-862,106,-845,104,-752)]);fillo(c,p.get("cgorra",hx("C8402F")),9,s)
        path(c,[(20*f-10,-762),(80*f,-790,170*f,-770,176*f,-745),(120*f,-738,60*f,-742,20*f-10,-745)]);fillo(c,osc(p.get("cgorra",hx("C8402F"))),9);return
    if st in("corto","rizado"):
        path(c,[(-102,-712),(-118,-790,-90,-858,-10,-858),(20,-882,60,-866,56,-850),(110,-836,116,-770,102,-712),(94,-740,88,-760,80,-776),(50,-762,10,-770,-10,-790),(-30,-766,-70,-764,-84,-770),(-90,-750,-96,-730,-102,-712)]);fillo(c,col,9,s)
    else:
        path(c,[(-101,-705),(-122,-800,-80,-856,0,-856),(84,-856,120,-800,101,-705),(98,-750,70,-790,30*f,-806),(-20,-770,-88,-770,-101,-705)]);fillo(c,col,9,s)

def cara(c,p,e,t,boca,mira,f,lagr):
    piel=p["piel"];ex=12*f
    # ojos
    b=t+p.get("fase",0);ab=e["ojo"]*(.08 if (b%3.4)<.11 else 1)
    for q in(-1,1):
        x,y=q*37+ex,-722
        if ab<.2:linea(c,[(x-19,y+3),(x-10,y-9,x+10,y-9,x+19,y+3)],8)
        else:
            oval(c,x,y,20,25*min(1.15,ab));fillo(c,(1,1,1),6)
            c.save();oval(c,x,y,19,24*min(1.15,ab));c.clip();oval(c,x+8*mira[0],y+9*mira[1],11,13);c.set_source_rgb(*INK);c.fill();oval(c,x+8*mira[0]+4,y+9*mira[1]-5,4,4);c.set_source_rgb(1,1,1);c.fill();c.restore()
        if p.get("pestanas"):linea(c,[(x+q*17,y-12),(x+q*29,y-21)],6)
        if p.get("lentes"):oval(c,x,y,33,33);c.set_source_rgba(1,1,1,.12);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
    if p.get("lentes"):linea(c,[(ex-5,-724),(ex+5,-724)],7)
    if p.get("arrugas"):
        for q in(-1,1):linea(c,[(q*64+ex,-694),(q*56+ex,-684,q*50+ex,-682,q*44+ex,-684)],4,osc(piel,.35))
    linea(c,[(ex*1.7,-705),(ex*1.7+16*f,-688,ex*1.7+8*f,-680,ex*1.7-4*f,-682)],7,osc(piel,.55))
    for q in(-1,1):oval(c,q*60+ex*.7,-676,17,11);c.set_source_rgba(*hx("F0523C"),.24);c.fill()
    # boca
    mx,my,cu=ex*1.2,-650,e["curva"]
    if p.get("bigote"):my+=6
    if boca>.12 or cu>1.1 or cu<-1.1:
        o=max(boca,.55 if abs(cu)>1.1 else 0);w=25+6*abs(cu);hh=8+27*o
        path(c,[(mx-w,my-4*cu),(mx-w*.5,my-10+4*cu,mx+w*.5,my-10+4*cu,mx+w,my-4*cu),(mx+w*.8,my+hh*1.15,mx-w*.8,my+hh*1.15,mx-w,my-4*cu)])
        q=c.copy_path();c.set_source_rgb(*hx("5A1426"));c.fill();c.save();c.append_path(q);c.clip()
        c.rectangle(mx-40,my-22,80,18+4*o);c.set_source_rgb(1,1,1);c.fill();oval(c,mx,my+hh*.95,19,12);c.set_source_rgb(*hx("E8697A"));c.fill();c.restore()
        c.append_path(q);c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
    else:linea(c,[(mx-25,my-7*cu),(mx-12,my+9*cu,mx+12,my+9*cu,mx+25,my-7*cu)],8)
    if p.get("bigote"):
        path(c,[(mx-42,my-6),(mx-30,my-34,mx-8,my-32,mx,my-24),(mx+8,my-32,mx+30,my-34,mx+42,my-6),(mx+20,my-14,mx+8,my-14,mx,my-12),(mx-8,my-14,mx-20,my-14,mx-42,my-6)]);fillo(c,p["cpelo"],6)
    if lagr:
        for q in(-1,1):
            u=(t*1.2+(q>0)*.5)%1;oval(c,q*46+ex,-694+u*70,8,12);c.set_source_rgba(*hx("6FC8F0"),1-u*.7);c.fill()

def cejas(c,p,e,f):
    ex,ab=12*f,e['ojo']
    for q in(-1,1):
        x=q*37+ex
        cy=-766-max(0,ab-1)*18;linea(c,[(x-q*19,cy+e["bi"]),(x+q*21,cy+e["bo"])],p.get("ceja",11),osc(p["cpelo"],.35) if p.get("pelo")!="gorra" else INK)

def objeto(c,k,x,y,t):
    c.save();c.translate(x,y)
    if k=="celular":c.rotate(-.15);path(c,[(-24,-44),(24,-44),(24,44),(-24,44)]);fillo(c,INK,8);c.rectangle(-18,-36,36,72);c.set_source_rgb(*hx("9FE3F2"));c.fill()
    elif k=="regalo":
        path(c,[(-75,-70),(75,-70),(75,60),(-75,60)]);fillo(c,hx("2F8F5B"),9,(-14,-10));c.rectangle(-13,-66,26,122);c.set_source_rgb(*hx("F6BE3B"));c.fill()
        for q in(-1,1):path(c,[(0,-72),(q*30,-120,q*80,-110,0,-72)]);fillo(c,hx("F6BE3B"),7)
    elif k=="taza":path(c,[(-28,-32),(28,-32),(22,34),(-22,34)]);fillo(c,hx("F4EBDD"),8,(-8,0))
    elif k=="sobre":path(c,[(-62,-40),(62,-40),(62,40),(-62,40)]);fillo(c,hx("F8EBCB"),8);linea(c,[(-58,-36),(0,10),(58,-36)],6)
    elif k=="plato":oval(c,0,0,78,20);fillo(c,(1,1,1),8);oval(c,0,-14,50,26);fillo(c,hx("D9853B"),7)
    elif k=="tablet":path(c,[(-95,-66),(95,-66),(95,66),(-95,66)]);fillo(c,INK,8);c.rectangle(-84,-55,168,110);c.set_source_rgb(*hx("9FE3F2"));c.fill()
    elif k=="telefono":c.rotate(-1.35);path(c,[(-62,-26),(-62,-52,-22,-52,-20,-24),(-8,-14,8,-14,20,-24),(22,-52,62,-52,62,-26),(56,22,-56,22,-62,-26)]);fillo(c,hx("C8402F"),8,(-8,-5))
    elif k=="vaso":path(c,[(-26,-38),(26,-38),(19,38),(-19,38)]);fillo(c,hx("BFE8F5"),7,(-7,0))
    elif k=="libreta":path(c,[(-48,-62),(48,-62),(48,62),(-48,62)]);fillo(c,hx("7A4B2E"),8,(-10,-6));path(c,[(-26,-36),(28,-36),(28,-8),(-26,-8)]);fillo(c,hx("FFF6DC"),5)
    elif k=="papel":path(c,[(-52,-68),(52,-68),(52,68),(-52,68)]);fillo(c,hx("FFFDF7"),7);[linea(c,[(-34,-44+i*22),(34-(i%3)*12,-44+i*22)],5,hx("8A8397")) for i in range(5)]
    elif k=="llaves":oval(c,0,0,18,18);c.set_source_rgb(*hx("F6BE3B"));c.set_line_width(8);c.stroke();linea(c,[(8,16),(22,52)],9,hx("F6BE3B"))
    elif k=="dinero":
        for i in range(3):path(c,[(-60+i*8,-28-i*9),(60+i*8,-28-i*9),(60+i*8,28-i*9),(-60+i*8,28-i*9)]);fillo(c,hx("7DBE7A"),6)
        oval(c,16,-18,16,16);c.set_source_rgb(*hx("3F8450"));c.fill()
    c.restore()

def dibuja(c,p,e,t,boca=0,f=1,camina=0,mira=(.4,0),obj=None,sentado=False,lagr=False):
    """p: ficha del personaje; e: valores ya interpolados; f: 1 mira a la derecha, -1 izquierda. Origen en los pies."""
    k=p.get("alto",1);an=p.get("ancho",1);c.save();c.scale(k,k)
    ph=p.get("fase",0);res=math.sin(t*2.3+ph)*4;piel=p["piel"];rop=p["ropa"]
    if not sentado:
        oval(c,0,4,150*an,22);c.set_source_rgba(0,0,0,.28);c.fill()
    dy=e["dy"]+(abs(math.sin(t*9))*-12 if camina else 0)
    if sentado:
        c.translate(0,125)
        for q in(-1,1):tubo(c,[(q*48*an,-330),(q*66*an,-262),(q*64*an,-150)],p["pant"],56);path(c,[(q*64*an-34,-152),(q*64*an-34,-176,q*64*an+34,-176,q*64*an+34,-152),(q*64*an+38,-122),(q*64*an-38,-122)]);fillo(c,p.get("zap",hx("3A2C3E")),8)
    if not sentado:
        for q in(-1,1):
            s=math.sin(t*9+(0 if q>0 else PI)) if camina else 0
            fx,fy=q*46*an+s*62*f,-14-max(0,math.cos(t*9+(0 if q>0 else PI)))*26*bool(camina)
            if p.get("falda") :tubo(c,[(q*34,-250),(fx,fy-26)],piel,34)
            else:tubo(c,[(q*42*an,-330+dy),(q*46*an+s*34*f,-170+dy*.5),(fx,fy-28)],p["pant"],54)
            c.save();c.translate(fx,fy);c.scale(f,1);fx=fy=0;path(c,[(fx-30,fy-16),(fx-28,fy-34,fx+28,fy-34,fx+38,fy-6),(fx+48,fy+18),(fx-32,fy+18)]);fillo(c,p.get("zap",hx("3A2C3E")),8);c.restore()
    c.translate(0,-330+dy);c.rotate(e["lean"]*f);c.translate(0,330)
    pelo=lambda fn:(c.save(),c.translate(0,-630+res*.6),c.rotate(e["head"]*f),c.translate(0,630),fn(),c.restore())
    if p.get("pelo") in("largo","cola"):pelo(lambda:pelo_atras(c,p))
    # torso
    if p.get("falda"):path(c,[(-72*an,-400),(72*an,-400),(122*an,-190),(-122*an,-190)]);fillo(c,p["pant"],9,(-24,0))
    w=an;path(c,[(-44,-612+res),(-92*w,-606+res,-112*w,-585,-112*w,-545),(-104*w,-460,-92*w,-400,-88*w,-318),(-40,-302,40,-302,88*w,-318),(92*w,-400,104*w,-460,112*w,-545),(112*w,-585,92*w,-606+res,44,-612+res)])
    fillo(c,rop,9,(-26*f,-6))
    d=p.get("detalle")
    if d=="mandil":path(c,[(-52,-540),(52,-540),(74*w,-312),(-74*w,-312)]);fillo(c,hx("F7F0E2"),7);linea(c,[(-30,-420),(-30,-385,30,-385,30,-420)],6)
    elif d=="corbata":path(c,[(-26,-612),(0,-575),(26,-612)]);fillo(c,(1,1,1),6);path(c,[(-11,-582),(11,-582),(19,-440),(0,-415),(-19,-440)]);fillo(c,hx("B93A32"),6)
    elif d=="rayas":
        c.save();path(c,[(-104*w,-580),(104*w,-580),(88*w,-318),(-88*w,-318)]);c.clip()
        for y in range(-540,-320,52):c.rectangle(-130,y,260,20);c.set_source_rgba(1,1,1,.55);c.fill()
        c.restore()
    elif d=="sudadera":linea(c,[(-18,-600),(-20,-530)],6,(1,1,1));linea(c,[(18,-600),(20,-530)],6,(1,1,1));linea(c,[(-55,-345),(-38,-420),(38,-420),(55,-345)],7,osc(rop,.4))
    elif d=="botones":
        linea(c,[(0,-600),(0,-318)],5,osc(rop,.4))
        for y in(-560,-500,-440,-380):oval(c,10,y,6,6);c.set_source_rgb(1,1,1);c.fill()
    # cabeza
    def cab():
        if p.get("pelo") not in("largo","cola"):pelo_atras(c,p)
        for q in(-1,1):oval(c,q*98-6*f,-712,20,26);fillo(c,piel,8)
        path(c,[(-96,-735),(-98,-830,-50,-842,0,-842),(50,-842,98,-830,96,-735),(98,-660,58,-612,0,-612),(-58,-612,-98,-660,-96,-735)]);fillo(c,piel,9,(-20*f,-8))
        if p.get("barba"):path(c,[(-94,-700),(-92,-640,-50,-606,0,-606),(50,-606,92,-640,94,-700),(70,-672,50,-684,12*f+34,-676),(12*f,-668,12*f,-668,12*f-34,-676),(-50,-684,-70,-672,-94,-700)]);fillo(c,p["cpelo"],8)
        cara(c,p,e,t,boca,(mira[0]*f,mira[1]),f,lagr);pelo_frente(c,p,f);cejas(c,p,e,f)
        if p.get("aretes"):
            for q in(-1,1):oval(c,q*102-6*f,-680,8,8);fillo(c,hx("F6BE3B"),4)
    c.save();path(c,[(-30,-640),(30,-640),(34,-590),(-34,-590)]);fillo(c,osc(piel,.12),8);c.restore();pelo(cab)
    # brazos
    j=math.sin(t*3+ph)*7
    M=((-1,(e["lx"],e["ly"])),(1,(e["rx"],e["ry"]))) if f>0 else ((1,(-e["lx"],e["ly"])),(-1,(-e["rx"],e["ry"])))
    for q,(hx_,hy) in M:
        if camina:hx_+=math.sin(t*9+(PI if q>0 else 0))*55
        s=(q*92*w,-560+res);ee,h=codo(s,(hx_,hy+j*(1 if abs(hy)<600 else .4)),q)
        curvo(c,s,ee,h,rop,46)
        if p.get("manga")=="corta":curvo(c,s,ee,h,piel,36);m=(s[0]+(ee[0]-s[0])*.6,s[1]+(ee[1]-s[1])*.6);tubo(c,[s,m],rop,50,8)
        if obj and q==f:objeto(c,obj,h[0]+(0 if obj in("celular","taza","llaves") else 14*f if obj=="telefono" else -40*f),h[1]-(38 if obj=="celular" else 30),t)
        oval(c,h[0],h[1],28,27);fillo(c,piel,8);linea(c,[(h[0]-q*8,h[1]-14),(h[0]+q*2,h[1]-4)],5,osc(piel,.5))
    c.restore()
