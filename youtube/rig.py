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
 "saludar":(-128,-296,195,-800,0,-.04,0),"reir":(-70,-430,75,-420,-.07,-.12,4),"corazon":(20,-500,-10,-520,.03,.1,0),"cargar":(10,-425,172,-425,.03,.06,0)}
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

def velo(c):path(c,[(-70,-850),(-170,-760,-190,-480,-215,-250),(-120,-215,120,-215,215,-250),(190,-480,170,-760,70,-850)]);fillo(c,hx("EFEAF6"),8,(-20,0))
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
        c.translate(0,-24)
        path(c,[(-104,-752),(-104,-850,-50,-862,0,-862),(60,-862,106,-845,104,-752)]);fillo(c,p.get("cgorra",hx("C8402F")),9,s)
        path(c,[(20*f-10,-762),(80*f,-790,170*f,-770,176*f,-745),(120*f,-738,60*f,-742,20*f-10,-745)]);fillo(c,osc(p.get("cgorra",hx("C8402F"))),9);c.translate(0,24);return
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
    elif k=="foto":
        path(c,[(-62,-70),(62,-70),(62,74),(-62,74)]);fillo(c,hx("FFFDF7"),5);c.rectangle(-52,-60,104,100);c.set_source_rgb(*hx("8FC1B5"));c.fill()
        c.translate(-8,36);c.scale(.23,.23);perro(c,dict(piel=hx("D08A4A"),cpelo=hx("8A4F2A")),dict(objetivo(dict(pose="idle",emo="feliz"))),0,sent=True)
    elif k=="cartel":
        path(c,[(-62,-84),(62,-84),(62,84),(-62,84)]);fillo(c,hx("FFFDF7"),5);c.rectangle(-59,-81,118,38);c.set_source_rgb(*hx("E2502C"));c.fill()
        c.select_font_face("Archivo Black")
        for s_,z_,y_,cc in(("SE BUSCA",21,-55,(1,1,1)),("CANELO",22,74,INK)):c.set_font_size(z_);c.new_path();c.move_to(-c.text_extents(s_)[4]/2,y_);c.set_source_rgb(*cc);c.show_text(s_)
        c.translate(-8,48);c.scale(.2,.2);perro(c,dict(piel=hx("D08A4A"),cpelo=hx("8A4F2A")),dict(objetivo(dict(pose="idle",emo="feliz"))),0,sent=True)
    elif k=="caja":  # caja de pasteleria con liston
        path(c,[(-92,-66),(92,-66),(92,48),(-92,48)]);fillo(c,hx("F7B6C2"),9,(-14,-10));path(c,[(-100,-92),(100,-92),(100,-58),(-100,-58)]);fillo(c,hx("F9CDD5"),8);c.rectangle(-12,-88,24,132);c.set_source_rgb(1,1,1);c.fill()
        for q in(-1,1):path(c,[(0,-92),(q*24,-134,q*66,-126,0,-92)]);fillo(c,(1,1,1),7)
    elif k=="pastel":  # pastelito de aniversario; el nombre es parte de la historia de ep05
        path(c,[(-112,42),(112,42),(100,62),(-100,62)]);fillo(c,hx("F6BE3B"),7);path(c,[(-92,-46),(92,-46),(92,44),(-92,44)]);fillo(c,hx("FFF3E2"),8,(-12,-4))
        oval(c,0,-46,92,20);fillo(c,hx("E8697A"),7);path(c,[(-92,-46),(-92,-14,-62,-14,-60,-34),(-50,-6,-24,-6,-20,-28),(-8,-12,14,-12,20,-28),(26,0,52,-4,58,-34),(64,-14,92,-14,92,-46),(70,-28,-70,-28,-92,-46)]);fillo(c,hx("E8697A"),5)
        c.select_font_face("Archivo Black")
        for s_,z_,y_ in(("FELIZ ANIVERSARIO",15,10),("LAURA",30,37)):c.set_font_size(z_);c.new_path();c.move_to(-c.text_extents(s_)[4]/2,y_);c.set_source_rgb(*INK);c.show_text(s_)
        for q in(-30,0,30):linea(c,[(q,-52),(q,-84)],13);linea(c,[(q,-52),(q,-84)],6,hx("8FC1B5"));oval(c,q,-98,6,11);c.set_source_rgb(*hx("FFB02E"));c.fill()
    elif k=="papelito":  # papel doblado de la rifa; el nombre es parte de la historia de ep06
        path(c,[(-66,-34),(-4,-40),(66,-32),(62,36),(2,30),(-62,38)]);fillo(c,hx("FFFDF7"),6);linea(c,[(-2,-36),(0,28)],3,hx("B7B3B8"));c.select_font_face("Archivo Black");c.set_font_size(38);c.new_path();c.move_to(-c.text_extents("PATY")[4]/2,14);c.set_source_rgb(*hx("2B3A67"));c.show_text("PATY")
    elif k in("sobre_tanda","sobre_periodico"):  # sobre de la tanda; el nombre es parte de la historia de ep07
        if k=="sobre_periodico":
            for i in range(3):
                c.save();c.translate(-6+i*7,-30-i*8);c.rotate(-.05+i*.05);path(c,[(-58,-42),(58,-42),(58,30),(-58,30)]);fillo(c,hx("D9D5CC"),6);c.rectangle(-50,-34,42,24);c.set_source_rgb(*hx("8A8397"));c.fill();[linea(c,[(2,-32+q*9),(50,-32+q*9)],3,hx("6B6578")) for q in range(3)];c.restore()
        path(c,[(-78,-38),(78,-38),(78,52),(-78,52)]);fillo(c,hx("E3B878"),7,(-8,-6))
        if k=="sobre_tanda":linea(c,[(-74,-34),(0,2),(74,-34)],5)
        c.select_font_face("Archivo Black");c.set_font_size(34);c.new_path();c.move_to(-c.text_extents("LUPE")[4]/2,38);c.set_source_rgb(*hx("2B3A67"));c.show_text("LUPE")
    elif k=="boleta":  # boleta de empeno de ep07
        path(c,[(-60,-74),(60,-74),(60,66)]+[(60-20*i,66+(10 if i%2 else 0)) for i in range(1,6)]+[(-60,66)]);fillo(c,hx("FBE3EA"),6);c.select_font_face("Archivo Black")
        for s_,z_,y_,cc in(("BOLETA",22,-46,"1B1622"),("1 MÁQUINA",15,-20,"5A5468"),("DE COSER",15,-3,"5A5468"),("VENCE HOY",16,26,"C8402F"),("6 PM",24,51,"C8402F")):c.set_font_size(z_);c.new_path();c.move_to(-c.text_extents(s_)[4]/2,y_);c.set_source_rgb(*hx(cc));c.show_text(s_)
    elif k=="tijeras":
        for q in(-1,1):linea(c,[(0,0),(q*20,-66)],17);linea(c,[(0,0),(q*20,-66)],8,hx("DDE6EA"));oval(c,-q*18,30,15,20);c.set_source_rgb(*INK);c.set_line_width(17);c.stroke_preserve();c.set_source_rgb(*hx("E2502C"));c.set_line_width(8);c.stroke()
    elif k=="mochila":  # mochila escolar
        c.scale(1.2,1.35)
        c.new_path();c.arc(0,-34,24,PI,2*PI);c.set_source_rgb(*INK);c.set_line_width(20);c.stroke_preserve();c.set_source_rgb(*hx("2E4A7A"));c.set_line_width(8);c.stroke()
        path(c,[(-66,84),(-72,-10),(-70,-48,70,-48,72,-10),(66,84)]);fillo(c,hx("3E6FB0"),9,(-14,-8));path(c,[(-46,76),(-46,24),(46,24),(46,76)]);fillo(c,hx("2E4A7A"),7);linea(c,[(-44,-4),(44,-4)],7);oval(c,30,2,8,8);fillo(c,hx("F6BE3B"),4)
    elif k=="acordeon":  # papel doblado que parece acordeon de examen
        path(c,[(-44,-26),(-14,-34),(14,-24),(44,-32),(44,26),(14,34),(-14,24),(-44,32)]);fillo(c,hx("FFF6DC"),6);[linea(c,[(q,-30),(q,28)],3,hx("B9A888")) for q in(-14,14)]
    elif k in("papel_carmen1","papel_carmen"):  # el papel abierto; el texto es parte de la historia de ep08
        path(c,[(-98,-84),(98,-88),(96,86),(-96,90)]);fillo(c,hx("FFF6DC"),4);[linea(c,[(q,-84),(q,86)],1.5,hx("D9CBA8")) for q in(-32,32)];c.select_font_face("Archivo Black")
        for i,(s_,cc) in enumerate((("ME LLAMO CARMEN","2B3A67"),("VIVO EN NOGAL 18","2B3A67"),("VOY EN EL SALÓN 4","2B3A67"),("EL MAESTRO ES","C8402F"),("MI HIJO TOÑO","C8402F"))[:5 if k=="papel_carmen" else 3]):c.set_font_size(15.5 if i<3 else 19);c.new_path();c.move_to(-86,-54+i*30+(4 if i>2 else 0));c.set_source_rgb(*hx(cc));c.show_text(s_)
    elif k in("examen","examen9"):
        path(c,[(-58,-76),(58,-76),(58,76),(-58,76)]);fillo(c,hx("FFFDF7"),6);c.select_font_face("Archivo Black");c.set_font_size(19);c.new_path();c.move_to(-c.text_extents("EXAMEN")[4]/2,-50);c.set_source_rgb(*INK);c.show_text("EXAMEN")
        for i in range(5):linea(c,[(-32,-30+i*21),(40-(i%3)*14,-30+i*21)],4,hx("8A8397"));oval(c,-44,-30+i*21,4,4);c.set_source_rgb(*hx("2E8C86"));c.fill()
        if k=="examen9":oval(c,22,34,30,30);c.set_source_rgb(*hx("FFFDF7"));c.fill_preserve();c.set_source_rgb(*hx("C8402F"));c.set_line_width(5);c.stroke();c.set_font_size(46);c.new_path();c.move_to(22-c.text_extents("9")[4]/2,51);c.show_text("9")
    elif k=="bolsa":c.new_path();c.arc(0,-6,34,PI,2*PI);c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();path(c,[(-52,-6),(52,-6),(66,82),(-66,82)]);fillo(c,hx("F6BE3B"),8,(-12,-6));oval(c,0,22,11,11);fillo(c,(1,1,1),5)
    elif k=="maleta":  # cuelga de la mano (origen un poco arriba del asa)
        path(c,[(-34,62),(-34,24),(34,24),(34,62)]);c.set_source_rgb(*INK);c.set_line_width(24);c.stroke_preserve();c.set_source_rgb(*hx("7A4B2E"));c.set_line_width(9);c.stroke()
        path(c,[(-108,82),(-108,58,-88,58,-80,58),(80,58),(108,58,108,72,108,82),(108,262),(108,284,92,284,84,284),(-84,284),(-108,284,-108,270,-108,262)]);fillo(c,hx("2E8C86"),9,(-16,-10))
        for q in(-62,62):c.rectangle(q-11,63,22,216);c.set_source_rgb(*hx("7A4B2E"));c.fill();oval(c,q,120,9,9);fillo(c,hx("F6BE3B"),4)
        oval(c,4,190,30,30);fillo(c,hx("F6BE3B"),6);path(c,[(-12,194),(20,176),(10,206)]);fillo(c,hx("E2502C"),3)
        for q in(-78,78):oval(c,q,292,13,13);fillo(c,hx("3A2C3E"),5)
    elif k=="boleto":  # boleto de camion de ep09
        path(c,[(-96,-52),(96,-52),(96,-14),(84,0),(96,14),(96,52),(-96,52),(-96,14),(-84,0),(-96,-14)]);fillo(c,hx("FFF6DC"),6);c.rectangle(-92,-48,184,25);c.set_source_rgb(*hx("E2502C"));c.fill();c.select_font_face("Archivo Black")
        for s_,z_,y_,cc in(("BOLETO SENCILLO",15,-30,"FFFFFF"),("VERACRUZ",26,5,"1B1622"),("1 ENE  1:30 AM",17,26,"2E4A7A"),("1 PASAJERO",15,43,"C8402F")):c.set_font_size(z_);c.new_path();c.move_to(-c.text_extents(s_)[4]/2,y_);c.set_source_rgb(*hx(cc));c.show_text(s_)
    elif k=="ultrasonido":
        path(c,[(-82,-74),(82,-74),(82,78),(-82,78)]);fillo(c,hx("FFFDF7"),6);c.rectangle(-72,-64,144,108);c.set_source_rgb(*hx("17141C"));c.fill()
        path(c,[(-18,-60),(18,-60),(66,22),(40,46,-40,46,-66,22)]);c.set_source_rgb(*hx("5C5966"));c.fill();oval(c,2,-2,40,27);c.set_source_rgb(*hx("1F1B26"));c.fill()
        for a,b,w_,h_ in((-17,-8,13,12),(7,4,20,11)):oval(c,a,b,w_,h_);c.set_source_rgb(*hx("E9E6EE"));c.fill()
        linea(c,[(20,8),(30,2),(32,-6)],6,hx("E9E6EE"));linea(c,[(0,-2),(-4,-12)],5,hx("E9E6EE"));c.select_font_face("Archivo Black");c.set_font_size(20);c.new_path();c.move_to(-c.text_extents("12 SEMANAS")[4]/2,68);c.set_source_rgb(*hx("2B3A67"));c.show_text("12 SEMANAS")
    elif k=="uvas":  # copa con las doce uvas
        linea(c,[(0,20),(0,62)],14);linea(c,[(0,20),(0,60)],6,hx("DDF0F5"));oval(c,0,66,28,8);fillo(c,hx("DDF0F5"),6)
        for i in range(8):oval(c,(-26,0,26,-15,14,-28,2,28)[i],(0,2,0,-16,-17,-24,-32,-25)[i],14,14);fillo(c,hx("8CBF4A"),4)
        path(c,[(-46,-34),(-44,20,-20,28,0,28),(20,28,44,20,46,-34)]);c.set_source_rgba(.85,.95,1,.35);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    elif k=="cuentota":  # cuenta larguisima de ep10; se desenrolla entre los segundos 1.2 y 2.6 de la escena
        u=max(0,min(1,(t-1.2)/1.4));u=1-(1-u)**3;L=90+430*u;q=math.sin(t*2.2)*10;path(c,[(-72,-46),(72,-46),(72,L*.35,72+q,L*.7,72+q*1.5,L),(-72+q*1.5,L),(-72+q,L*.7,-72,L*.35,-72,-46)]);fillo(c,hx("FFFDF7"),7)
        c.select_font_face("Archivo Black");c.set_font_size(20);c.new_path();c.move_to(-c.text_extents("LA CUENTA")[4]/2,-14);c.set_source_rgb(*hx("C8402F"));c.show_text("LA CUENTA");c.set_font_size(17)
        for i in range(int((L-30)/29)):
            y=18+i*29;c.new_path();c.move_to(-60+q*y/L,y);c.set_source_rgb(*INK);c.show_text("TACOS");c.new_path();c.move_to(22+q*y/L,y);c.set_source_rgb(*hx("C8402F"));c.show_text("$70")
        oval(c,q*1.5,L+4,76,17);fillo(c,hx("E9E2D2"),7);oval(c,q*1.5+6,L+4,40,7);c.set_source_rgb(*hx("B9B0A0"));c.fill()
    elif k=="dinero":
        for i in range(3):path(c,[(-60+i*8,-28-i*9),(60+i*8,-28-i*9),(60+i*8,28-i*9),(-60+i*8,28-i*9)]);fillo(c,hx("7DBE7A"),6)
        oval(c,16,-18,16,16);c.set_source_rgb(*hx("3F8450"));c.fill()
    c.restore()

def perro(c,p,e,t,f=1,camina=0,mira=(.4,0),sent=False,lagr=False):
    """ficha con perro=1; usa emo, sentado, lagrimas y pose dar (da la pata). flaco, mecate y collar opcionales. Origen en las patas"""
    a,b=p["piel"],p["cpelo"];cla=mez(a,(1,1,1),.55);fl=p.get("flaco");ph=p.get("fase",0);ale=e["curva"]>.5;res=math.sin(t*(7 if ale else 2.6)+ph)*3
    c.save();c.scale(f,1);oval(c,-10,4,130,16);c.set_source_rgba(0,0,0,.28);c.fill();g=9
    if camina:c.translate(0,-abs(math.sin(t*g))*16)
    w=math.sin(t*(17 if ale else 3))*(34 if ale else 8);caida=0 if e["curva"]>-.3 else 95
    ax,ay=(-95,-55) if sent else (-122,-215)
    linea(c,[(ax,ay),(ax-50,ay-10+caida*.3,ax-62+w*.4,ay-60+caida,ax-52+w,ay-105+caida*1.5)],38);linea(c,[(ax,ay),(ax-50,ay-10+caida*.3,ax-62+w*.4,ay-60+caida,ax-52+w,ay-105+caida*1.5)],22,b)
    pata=lambda x,y,s,col,lz=0:(tubo(c,[(x,y),(x+s*.5,y*.5),(x+s,-20)],col,30,8),oval(c,x+s+8,-14,25,16),fillo(c,cla,8))
    u=lambda k:math.sin(t*g*1.5+k)*46 if camina else 0
    alza=max(0,min(1,(-296-e["ry"])/174))
    if sent:
        pata(62,-120,0,osc(a,.15))
        path(c,[(-40,-6),(-118,-10,-112,-120,-60,-180),(-20,-235,20,-265,60,-262),(100,-250,96,-150,80,-110),(70,-60,40,-6,-40,-6)]);fillo(c,a,9,(-16,-8))
        path(c,[(92,-215),(98,-150,80,-110,66,-100),(50,-130,60,-190,92,-215)]);c.set_source_rgb(*cla);c.fill()
        oval(c,-52,-62,50,56);fillo(c,a,8,(-10,-6));oval(c,-24,-14,38,16);fillo(c,cla,8)
        if alza>.1:tubo(c,[(56,-130),(100,-118-20*alza),(128,-90-85*alza)],a,30,8);oval(c,132,-92-88*alza,21,18);fillo(c,cla,8)
        else:pata(38,-130,0,a)
        hx_,hy=70,-318
    else:
        pata(-80,-150,u(PI),osc(a,.18));pata(82,-150,u(0),osc(a,.18));k=22 if fl else 0
        path(c,[(-128,-190),(-130,-250,-80,-258,-30,-250),(20,-244,60,-262,100,-256),(130,-240,126,-150,90,-126),(40,-112-k*1.6,-50,-116-k*1.8,-92,-128),(-124,-140,-128,-160,-128,-190)]);fillo(c,a,9,(-8,-14))
        path(c,[(-90,-254),(-70,-262,-20,-256,0,-248),(-6,-200,-70,-196,-90,-254)]);c.set_source_rgb(*b);c.fill()
        if fl:[linea(c,[(q,-222),(q+12,-196,q+10,-176,q-2,-164)],6,osc(a,.4)) for q in(-12,16,44)]
        pata(-104,-150,u(1.2),a);pata(58,-150,u(PI+1.2),a);hx_,hy=122,-322
    # cuello, collar y cabeza
    tubo(c,[(hx_-22,hy+92),(hx_-6,hy+40)],a,64,8);cc=p.get("collar")
    if cc or p.get("mecate"):
        linea(c,[(hx_-56,hy+66),(hx_-30,hy+88,hx_+4,hy+92,hx_+30,hy+78)],26);linea(c,[(hx_-56,hy+66),(hx_-30,hy+88,hx_+4,hy+92,hx_+30,hy+78)],13,cc or hx("D9B97A"))
        if cc:oval(c,hx_-2,hy+104,12,12);fillo(c,hx("F6BE3B"),5)
        else:linea(c,[(hx_-20,hy+88),(hx_-30,hy+130,hx_-4,hy+150,hx_-18,hy+196)],20);linea(c,[(hx_-20,hy+88),(hx_-30,hy+130,hx_-4,hy+150,hx_-18,hy+196)],9,hx("D9B97A"))
    c.translate(hx_,hy+res);c.rotate(e["head"]*.9+(-.1 if ale else .05))
    oval(c,0,0,82,74);fillo(c,a,9,(-14,-8));path(c,[(6,-68),(44,-66,72,-34,70,-6),(40,10,8,-10,6,-68)]);c.set_source_rgb(*mez(a,b,.55));c.fill()
    path(c,[(28,2),(60,-10,112,-4,114,22),(114,52,70,62,34,54),(14,46,10,16,28,2)]);fillo(c,cla,8);oval(c,106,6,18,14);fillo(c,INK,2)
    if ale:path(c,[(66,48),(64,92,98,92,94,44)]);fillo(c,hx("E8697A"),7);linea(c,[(44,44),(62,60,90,56,106,38)],8)
    else:linea(c,[(52,46),(68,34 if e["curva"]<-.3 else 48,86,36,100,42)],8)
    ab=e["ojo"]*(.08 if ((t+ph)%3.1)<.11 else 1)
    for x in(4,54):
        if ab<.2:linea(c,[(x-14,-18),(x-8,-28,x+8,-28,x+14,-18)],7)
        else:oval(c,x,-20,15,18*min(1.15,ab));fillo(c,INK,3);oval(c,x+4+5*mira[0],-26+5*mira[1],5.5,5.5);c.set_source_rgb(1,1,1);c.fill()
        linea(c,[(x-13,-50+e["bo"]*.7),(x+13,-50+e["bi"]*.7)] if x<30 else [(x-13,-50+e["bi"]*.7),(x+13,-50+e["bo"]*.7)],7,osc(b,.4))
        if lagr:q=(t*1.1+x)%1;oval(c,x,4+q*50,7,10);c.set_source_rgba(*hx("6FC8F0"),1-q*.7);c.fill()
    o=res*2+(math.sin(t*g*1.5)*14 if camina else 0)
    path(c,[(-34,-62),(-84,-78,-112,-20-o,-98,40-o),(-88,66-o,-58,50-o,-52,20),(-46,-10,-30,-30,-34,-62)]);fillo(c,b,9,(-10,-6));c.restore()

def dibuja(c,p,e,t,boca=0,f=1,camina=0,mira=(.4,0),obj=None,sentado=False,lagr=False,obj2=None):
    """p: ficha del personaje; e: valores ya interpolados; f: 1 mira a la derecha, -1 izquierda. Origen en los pies."""
    if p.get("perro"):
        k=p.get("alto",1);c.save();c.scale(k,k);perro(c,p,e,t,f,camina,mira,sentado,lagr);c.restore();return
    k=p.get("alto",1);an=p.get("ancho",1);c.save();c.scale(k,k)
    ph=p.get("fase",0);res=math.sin(t*2.3+ph)*4;piel=p["piel"];rop=p["ropa"]
    if not sentado:
        oval(c,0,4,150*an,22);c.set_source_rgba(0,0,0,.28);c.fill()
    dy=e["dy"]+(abs(math.sin(t*9))*-12 if camina else 0)
    if sentado:
        c.translate(0,125)
        for q in(-1,1):tubo(c,[(q*48*an,-330),(q*66*an,-262),(q*64*an,-150)],p["pant"],56);path(c,[(q*64*an-34,-152),(q*64*an-34,-176,q*64*an+34,-176,q*64*an+34,-152),(q*64*an+38,-122),(q*64*an-38,-122)]);fillo(c,p.get("zap",hx("3A2C3E")),8)
    if not sentado:
        for q in(() if p.get("vestido") else (-1,1)):
            s=math.sin(t*9+(0 if q>0 else PI)) if camina else 0
            fx,fy=q*46*an+s*62*f,-14-max(0,math.cos(t*9+(0 if q>0 else PI)))*26*bool(camina)
            if p.get("falda") :tubo(c,[(q*34,-250),(fx,fy-26)],piel,34)
            else:tubo(c,[(q*42*an,-330+dy),(q*46*an+s*34*f,-170+dy*.5),(fx,fy-28)],p["pant"],54)
            c.save();c.translate(fx,fy);c.scale(f,1);fx=fy=0;path(c,[(fx-30,fy-16),(fx-28,fy-34,fx+28,fy-34,fx+38,fy-6),(fx+48,fy+18),(fx-32,fy+18)]);fillo(c,p.get("zap",hx("3A2C3E")),8);c.restore()
    c.translate(0,-330+dy);c.rotate(e["lean"]*f);c.translate(0,330)
    pelo=lambda fn:(c.save(),c.translate(0,-630+res*.6),c.rotate(e["head"]*f),c.translate(0,630),fn(),c.restore())
    if p.get("velo"):pelo(lambda:velo(c))
    if p.get("pelo") in("largo","cola"):pelo(lambda:pelo_atras(c,p))
    # torso
    if p.get("falda"):path(c,[(-72*an,-400),(72*an,-400),(122*an,-190),(-122*an,-190)]);fillo(c,p["pant"],9,(-24,0))
    if p.get("vestido"):  # vestido largo hasta el piso
        v=math.sin(t*(9 if camina else 1.6)+ph)*(16 if camina else 5)
        path(c,[(-80*an,-400),(80*an,-400),(120*an,-250,170*an+v,-110,205*an+v,-6),(120*an,14,-120*an,14,-205*an+v,-6),(-170*an+v,-110,-120*an,-250,-80*an,-400)]);fillo(c,p["pant"],9,(-26,0))
        for q in(-.55,0,.55):linea(c,[(q*90*an,-290),(q*150*an,-170,q*190*an+v,-90,q*230*an+v,-24)],5,osc(p["pant"],.22))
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
    elif d=="overol":  # peto del color del pantalon
        for q in(-1,1):linea(c,[(q*50*w,-608),(q*46*w,-500)],32);linea(c,[(q*50*w,-606),(q*46*w,-500)],19,p["pant"])
        path(c,[(-60*w,-510),(60*w,-510),(68*w,-420),(90*w,-400),(87*w,-320),(-87*w,-320),(-90*w,-400),(-68*w,-420)]);fillo(c,p["pant"],7,(-14,0));path(c,[(-30,-470),(30,-470),(30,-412),(-30,-412)]);fillo(c,osc(p["pant"],.15),5)
        linea(c,[(14,-468),(24,-500)],9,hx("F6BE3B"))
        for q in(-1,1):oval(c,q*46*w,-494,8,8);fillo(c,hx("F6BE3B"),4)
    elif d=="navidad":  # sueter de posada
        c.save();path(c,[(-104*w,-580),(104*w,-580),(88*w,-318),(-88*w,-318)]);c.clip()
        for y,cc in((-545,"FFFDF7"),(-365,"FFFDF7"),(-455,"F6BE3B")):linea(c,[(-120,y)]+[(-120+20*i,y+(16 if i%2 else -12)) for i in range(1,13)],9,hx(cc))
        for y in(-500,-408):
            for i in range(-3,4):oval(c,i*34,y,6,6);c.set_source_rgb(1,1,1);c.fill()
        c.restore()
    elif d=="traje":  # camisa, solapas, mono y flor
        path(c,[(-34,-610),(34,-610),(0,-420)]);fillo(c,(1,1,1),6)
        for q in(-1,1):path(c,[(q*36,-612),(q*66,-560),(q*48,-535),(q*4,-410)]);fillo(c,osc(rop,.3),6);path(c,[(0,-578),(q*34,-598),(q*34,-556)]);fillo(c,hx("B93A32"),5)
        oval(c,62,-505,13,13);fillo(c,hx("F8EBCB"),5)
    # cabeza
    def cab():
        if p.get("pelo") not in("largo","cola"):pelo_atras(c,p)
        for q in(-1,1):oval(c,q*98-6*f,-712,20,26);fillo(c,piel,8)
        path(c,[(-96,-735),(-98,-830,-50,-842,0,-842),(50,-842,98,-830,96,-735),(98,-660,58,-612,0,-612),(-58,-612,-98,-660,-96,-735)]);fillo(c,piel,9,(-20*f,-8))
        if p.get("barba"):path(c,[(-94,-700),(-92,-640,-50,-606,0,-606),(50,-606,92,-640,94,-700),(70,-672,50,-684,12*f+34,-676),(12*f,-668,12*f,-668,12*f-34,-676),(-50,-684,-70,-672,-94,-700)]);fillo(c,p["cpelo"],8)
        cara(c,p,e,t,boca,(mira[0]*f,mira[1]),f,lagr);pelo_frente(c,p,f);cejas(c,p,e,f)
        if p.get("velo"):
            for i in range(7):a=PI*(1.14+.72*i/6);oval(c,math.cos(a)*92,-762+math.sin(a)*92,19,19);fillo(c,hx(("FFFDF7","E8697A","F6BE3B")[i%3]),5)
        if p.get("gorrito"):  # gorro de fiesta
            path(c,[(-52,-838),(8,-985),(58,-842),(30,-822,-24,-822,-52,-838)]);fillo(c,p["gorrito"],8,(-10,0));linea(c,[(-30,-884),(46,-872)],9,hx("FFFDF7"));linea(c,[(-12,-928),(28,-922)],9,hx("FFFDF7"));oval(c,8,-990,20,20);fillo(c,hx("F6BE3B"),6)
        if p.get("aretes"):
            for q in(-1,1):oval(c,q*102-6*f,-680,8,8);fillo(c,hx("F6BE3B"),4)
    c.save();path(c,[(-30,-640),(30,-640),(34,-590),(-34,-590)]);fillo(c,osc(piel,.12),8);c.restore();pelo(cab)
    if p.get("mojado"):  # escurre agua
        for i in range(9):u=(t*.9+i*.37)%1;oval(c,-104+i*26,-640+(i*53)%150+u*230,6,12);c.set_source_rgba(*hx("8FD8F5"),1-u*.8);c.fill()
    # brazos
    j=math.sin(t*3+ph)*7
    M=((-1,(e["lx"],e["ly"])),(1,(e["rx"],e["ry"]))) if f>0 else ((1,(-e["lx"],e["ly"])),(-1,(-e["rx"],e["ry"])))
    for q,(hx_,hy) in M:
        if camina:hx_+=math.sin(t*9+(PI if q>0 else 0))*55
        s=(q*92*w,-560+res);ee,h=codo(s,(hx_,hy+j*(1 if abs(hy)<600 else .4)),q)
        curvo(c,s,ee,h,rop,46)
        if p.get("manga")=="corta":curvo(c,s,ee,h,piel,36);m=(s[0]+(ee[0]-s[0])*.6,s[1]+(ee[1]-s[1])*.6);tubo(c,[s,m],rop,50,8)
        if obj and q==f:objeto(c,obj,h[0]+(0 if obj in("celular","taza","llaves","maleta","uvas") else 14*f if obj=="telefono" else -40*f),h[1]-(38 if obj=="celular" else 58 if obj in("pastel","caja") else 30),t)
        if obj2 and q==-f:objeto(c,obj2,h[0],h[1]-30,t)  # segunda mano
        oval(c,h[0],h[1],28,27);fillo(c,piel,8);linea(c,[(h[0]-q*8,h[1]-14),(h[0]+q*2,h[1]-4)],5,osc(piel,.5))
    c.restore()
