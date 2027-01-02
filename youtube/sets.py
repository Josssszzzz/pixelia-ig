"""Escenarios. Cada uno pinta en un lienzo de 1700x2300 (x -310..1390, y -190..2110); piso en y=1330.
Devuelve capas: fondo (se mueve menos) y principal. Agregar aqui escenarios nuevos."""
import math,random,cairocffi as C
from rig import *
def R(c,x,y,w,h,col,o=8,r=0):
    c.new_path()
    if r:
        for cx,cy,k in((x+w-r,y+r,-1),(x+w-r,y+h-r,0),(x+r,y+h-r,1),(x+r,y+r,2)):c.arc(cx,cy,r,k*PI/2,(k+1)*PI/2)
        c.close_path()
    else:c.rectangle(x,y,w,h)
    fillo(c,hx(col) if isinstance(col,str) else col,o)
def grad(c,x,y,w,h,a,b):
    g=C.LinearGradient(0,y,0,y+h);g.add_color_stop_rgb(0,*hx(a));g.add_color_stop_rgb(1,*hx(b));c.rectangle(x,y,w,h);c.set_source(g);c.fill()
def T(c,x,y,s,z,col,al=.5):
    c.select_font_face("Archivo Black");c.set_font_size(z);c.new_path();c.move_to(x-al*c.text_extents(s)[4],y);c.set_source_rgb(*hx(col));c.show_text(s)
def cuarto(c,pared,pared2,piso,zoc="F1E6D2",tablas=True):
    grad(c,-310,-190,1700,1420,pared,pared2);grad(c,-310,1200,1700,920,piso,"3a2430" if tablas else piso)
    c.set_line_width(5)
    if tablas:
        for i in range(-12,24):
            x=540+(i*150-540);c.move_to(540+(x-540)*.62,1200);c.line_to(540+(x-540)*1.7,2110);c.set_source_rgba(0,0,0,.16);c.stroke()
    R(c,-330,1165,1740,42,zoc,7)
def mesa_notario(c):
    R(c,180,1040,720,46,"8A5232",9,10);R(c,210,1084,660,290,"6B3E26",9);R(c,490,1018,130,24,"FFFDF7",5)
def ventana(c,x,y,w,h,noche=True):
    R(c,x-18,y-18,w+36,h+36,"F1E6D2",8);grad(c,x,y,w,h,"16224A" if noche else "7FCBEA","3E4C86" if noche else "D8F1F5")
    if noche:
        oval(c,x+w*.72,y+h*.25,28,28);c.set_source_rgb(*hx("FFF1C4"));c.fill()
        rr=random.Random(3)
        for i in range(14):oval(c,x+rr.random()*w,y+rr.random()*h*.7,3,3);c.set_source_rgba(1,1,1,.8);c.fill()
        for i in range(5):
            b=60+rr.random()*110;c.rectangle(x+i*w/5,y+h-b,w/5-4,b);c.set_source_rgb(*hx("10183A"));c.fill()
            for k in range(3):c.rectangle(x+i*w/5+10,y+h-b+14+k*28,12,14);c.set_source_rgba(*hx("FFD36B"),rr.choice([0,.9]));c.fill()
    else:
        for i in range(3):oval(c,x+w*(.2+.3*i),y+h*(.3+.08*(i%2)),46,18);c.set_source_rgba(1,1,1,.9);c.fill()
    linea(c,[(x+w/2,y),(x+w/2,y+h)],10,hx("F1E6D2"));linea(c,[(x,y+h/2),(x+w,y+h/2)],10,hx("F1E6D2"));c.rectangle(x,y,w,h);c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
def cuadro(c,x,y,w,h,col):
    R(c,x,y,w,h,"7A4B2E");R(c,x+16,y+16,w-32,h-32,col,5);path(c,[(x+20,y+h-20),(x+w*.35,y+h*.45),(x+w*.55,y+h*.7),(x+w*.7,y+h*.5),(x+w-20,y+h-20)]);c.set_source_rgba(0,0,0,.25);c.fill()
def planta(c,x,y,k=1):
    c.save();c.translate(x,y);c.scale(k,k)
    for a in(-1.1,-.7,-.3,.1,.5,.9,1.25):
        ex,ey=math.sin(a)*170,-130-math.cos(a)*180;path(c,[(0,-90),(ex*.2-20,ey*.6,ex*.7-30,ey,ex,ey),(ex*.8+30,ey+60,ex*.4+26,ey*.4,0,-90)]);fillo(c,hx("3E8E5A") if int(a*10)%2 else hx("2F7349"),7)
    path(c,[(-62,-100),(62,-100),(46,0),(-46,0)]);fillo(c,hx("C8643C"),8,(-14,0));c.restore()
def lampara(c,x,y):
    linea(c,[(x,y),(x,y-560)],14);R(c,x-60,y-14,120,18,"3A2C3E",7,8);path(c,[(x-60,y-700),(x+60,y-700),(x+100,y-540),(x-100,y-540)]);fillo(c,hx("FFD98A"),8)
def sofa(c,x,y,w,col):
    R(c,x,y-330,w,230,col,9,50);R(c,x-40,y-230,110,200,osc(hx(col),.1),9,45);R(c,x+w-70,y-230,110,200,osc(hx(col),.1),9,45);R(c,x+50,y-170,w-100,110,col,9,30);linea(c,[(x+w/2,y-165),(x+w/2,y-65)],7)
    for q in(x,x+w-30):R(c,q,y-40,30,40,"5B3A28",7)
def sala(c,f):
    if not f:return
    cuarto(c,"C9705A","E0977A","8A5A3E");ventana(c,60,300,330,430);cuadro(c,620,340,250,190,"8FC1B5");cuadro(c,900,430,170,220,"F2C46D");sofa(c,250,1300,620,"3E7F86");lampara(c,1010,1300);planta(c,40,1300,1.1)
def sala_tele(c,f):
    if not f:return
    cuarto(c,"C9705A","E0977A","8A5A3E");R(c,150,330,780,460,"1B1622",9,18);grad(c,172,352,736,416,"5B2A6E","E8697A")
    for x,k in((400,"2B1D24"),(660,"6B3A24")):oval(c,x,560,62,72);c.set_source_rgb(*hx(k));c.fill();R(c,x-95,625,190,150,k,0)
    c.rectangle(172,352,736,416);c.set_source_rgba(0,0,0,.3);c.fill()
    for q in(-1,1):R(c,540+q*34-16,500,32,120,"FFFFFF",0,8)
    R(c,120,1010,840,180,"7A4B2E",9,12);[R(c,150+i*270,1035,240,130,"5E3622",6) for i in range(3)];planta(c,40,1300,1.1);planta(c,1090,1300,1)
def comedor(c,f):
    if f:
        cuarto(c,"3F6E63","6FA08B","7A4A34");ventana(c,120,260,300,380);cuadro(c,560,330,200,240,"E8B45A");R(c,820,560,360,640,"7A4B2E",9);[R(c,840,590+i*150,320,130,"5E3622",6) for i in range(4)]
        for i in range(9):R(c,855+(i%3)*105,640+(i//3)*150,60,70,("F4EBDD","C8402F","8FC1B5")[i%3],6,10)
        linea(c,[(540,-190),(540,150)],10);path(c,[(470,150),(610,150),(670,260),(410,260)]);fillo(c,hx("F6BE3B"),9)
def mesa(c):
    path(c,[(20,1090),(1060,1090),(1130,1210),(-50,1210)]);fillo(c,hx("F4EBDD"),9);R(c,-50,1206,1180,190,"D9C7A8",9)
    for i in range(12):path(c,[(-50+i*98.3,1396),(-50+(i+1)*98.3,1396),(-50+(i+.5)*98.3,1430)]);fillo(c,hx("D9C7A8"),7)
    for x in(200,540,880):oval(c,x,1150,88,24);fillo(c,(1,1,1),7);oval(c,x,1143,54,16);fillo(c,hx("D9853B"),6)
def recamara_dia(c,f):recamara(c,f,False)
def recamara(c,f,noche=True):
    if not f:return
    cuarto(c,*(("34406E","56689C","5A4058") if noche else ("7F93C4","B4C2DE","7A5A58")));ventana(c,90,250,340,420,noche);cuadro(c,560,300,170,230,"E86F5A");cuadro(c,770,360,220,160,"8FC1B5");R(c,560,620,420,26,"7A4B2E")
    for i,(w,h,k) in enumerate(((34,110,"C8402F"),(26,90,"F6BE3B"),(40,120,"3E8E5A"),(30,100,"F4EBDD"),(36,84,"8FC1B5"))):R(c,590+i*46,620-h,w,h,k,6)
    planta(c,910,620,.55);lampara(c,-60,1300)
def escritorio(c):
    R(c,430,1010,640,36,"A8683E",9,10);R(c,470,1046,40,290,"8A5232");R(c,990,1046,40,290,"8A5232");R(c,640,790,300,200,"231C2B",9,14);c.rectangle(658,808,264,164);c.set_source_rgb(*hx("8FE3F2"));c.fill();R(c,765,985,50,28,"3A2C3E",7)
def pasillo(c,f):
    if not f:return
    cuarto(c,"B9A27A","D9C49A","6E6470",tablas=False)
    for i in range(-3,12):
        for j in range(5):
            if (i+j)%2:path(c,[(i*170-60*j,1210+j*170),(i*170+170-60*j,1210+j*170),(i*170+110-60*j,1380+j*170),(i*170-60-60*j,1380+j*170)]);c.set_source_rgba(0,0,0,.14);c.fill()
    for x,n,k in((-190,"1","7F3B2E"),(620,"2","2F6E63")):
        R(c,x-24,470,408,720,"F1E6D2",8);R(c,x,494,360,694,k,9);[R(c,x+45,540+j*310,270,250,osc(hx(k),.14),6) for j in range(2)];oval(c,x+322,860,16,16);fillo(c,hx("F6BE3B"),6);oval(c,x+180,520,34,30);fillo(c,hx("F4EBDD"),6);T(c,x+180,534,n,40,"1B1622")
    R(c,300,520,190,260,"8A8F9C",8,10);T(c,395,570,"AVISOS",32,"1B1622");R(c,325,595,65,80,"F4EBDD",5);R(c,405,610,60,95,"F6BE3B",5)
    linea(c,[(395,-190),(395,120)],8);oval(c,395,150,40,40);fillo(c,hx("FFE9A8"),8);planta(c,1130,1290,1)
def edificio(c,f):
    if f:
        grad(c,-310,-190,1700,1700,"141B3F","5A4A86");rr=random.Random(5)
        for i in range(60):oval(c,-310+rr.random()*1700,-190+rr.random()*900,3,3);c.set_source_rgba(1,1,1,.7);c.fill()
        oval(c,940,80,75,75);c.set_source_rgb(*hx("FFF1C4"));c.fill()
        for i in range(11):
            h=300+rr.random()*380;c.rectangle(-310+i*160,1300-h,150,h);c.set_source_rgb(*hx("232B58"));c.fill()
    else:
        R(c,120,140,840,1180,"C9705A",10);R(c,90,90,900,70,"F1E6D2",9)
        for j in range(4):
            for i in range(3):
                x,y=190+i*255,230+j*235
                if j==3 and i==1:R(c,x-5,y+20,190,365,"2F6E63",9);oval(c,x+155,y+220,11,11);fillo(c,hx("F6BE3B"),5);continue
                R(c,x-12,y-12,204,164,"F1E6D2",7);lit=(i*2+j*3)%4!=1;grad(c,x,y,180,140,"FFD98A" if lit else "2B3566","F6A94B" if lit else "1E2650");linea(c,[(x+90,y),(x+90,y+140)],7);c.rectangle(x,y,180,140);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
        grad(c,-310,1318,1700,800,"4A4560","2A2740");R(c,-330,1312,1740,30,"8A8F9C",7)
        for i in range(6):c.rectangle(-260+i*300,1640,170,22);c.set_source_rgba(1,1,1,.55);c.fill()
def salon(c,f):
    if not f:return
    cuarto(c,"5B7FA6","8FB0C9","84705E");R(c,250,300,580,360,"2F5A45",12,8);T(c,540,420,"JUNTA DE",66,"F4EBDD");T(c,540,510,"VECINOS",66,"F6BE3B");linea(c,[(330,570),(750,570)],5,hx("F4EBDD"));planta(c,-20,1290,1.1);planta(c,1090,1290,1.1)
    for x in(-180,900):ventana(c,x,310,230,330,False)
def oficina(c,f):
    if not f:return
    cuarto(c,"8FA7B5","C3D2D8","5E6B7A",tablas=False);ventana(c,40,260,420,430,False);cuadro(c,600,330,180,230,"C8402F");R(c,830,520,250,680,"6B7686",9);[R(c,850,545+i*160,210,140,"8A95A4",6) for i in range(4)];planta(c,740,1290,.9)
def playa(c,f):
    if f:grad(c,-310,-190,1700,1100,"5FC3E8","D8F1F5");oval(c,860,150,95,95);c.set_source_rgb(*hx("FFE08A"));c.fill()
    else:
        grad(c,-310,820,1700,320,"1F8FB0","5CCBD0");grad(c,-310,1110,1700,1000,"F3D9A4","D9AE6E")
        for j in range(4):linea(c,[(-310,870+j*62)]+[(-310+i*140+45,850+j*62,-310+i*140+95,890+j*62,-310+(i+1)*140,870+j*62) for i in range(13)],6,(1,1,1))
        linea(c,[(110,1330),(140,1000,200,800,250,600)],66);linea(c,[(110,1325),(140,1000,200,800,250,600)],48,hx("A8683E"))
        for a in(-2.9,-2.4,-1.9,-1.1,-.6,-.1,.4,2.9):path(c,[(250,600),(250+math.cos(a)*120,520+math.sin(a)*90,250+math.cos(a)*240,560+math.sin(a)*130,250+math.cos(a)*310,640+math.sin(a)*150),(250+math.cos(a)*200,610+math.sin(a)*110,250+math.cos(a)*110,600+math.sin(a)*60,250,600)]);fillo(c,hx("2F8F5B"),7)
def cafe(c,f):
    if not f:return
    cuarto(c,"6B4A3A","A0705A","4A3230");ventana(c,60,300,400,440,False);R(c,560,300,440,300,"231C2B",12,8);T(c,780,380,"MENÚ",60,"F6BE3B");[linea(c,[(610,430+i*48),(950,430+i*48)],5,hx("F4EBDD")) for i in range(3)]
    for x in(180,540,900):linea(c,[(x,-190),(x,60)],8);path(c,[(x-20,60),(x+20,60),(x+66,140),(x-66,140)]);fillo(c,hx("2F6E63"),8)
def foco(c,f):
    if f:
        grad(c,-310,-190,1700,2300,"1A1230","0D0918");g=C.RadialGradient(540,1000,60,540,1000,760);g.add_color_stop_rgba(0,*hx("6A4BA0"),.95);g.add_color_stop_rgba(1,*hx("1A1230"),0);c.set_source(g);c.paint();oval(c,540,1340,430,70);c.set_source_rgba(*hx("B79BE8"),.35);c.fill()
def notaria(c,f):
    if not f:return
    cuarto(c,"4E3B34","7A5C49","4A3230")
    for x in(-290,760):
        R(c,x,360,600,840,"5E3622",9)
        for j in range(5):
            R(c,x+24,390+j*160,552,140,"3A2119",6);rr=random.Random(j*7+x);xx=x+36
            while xx<x+530:w=rr.randint(22,42);h=rr.randint(80,120);R(c,xx,530-h+j*160,w,h,rr.choice(["C8402F","2F6E63","2E4A7A","B98A3A","7F3B2E"]),5);xx+=w+3
    R(c,370,330,330,250,"B98A3A",9);R(c,392,352,286,206,"F4EBDD",5);T(c,535,440,"NOTARÍA",50,"1B1622");T(c,535,505,"PÚBLICA",50,"1B1622")
def consultorio(c,f):
    if not f:return
    cuarto(c,"A9D6D3","DDF0EC","8FA7A8",tablas=False);ventana(c,-180,300,330,400,False);R(c,300,380,300,360,"FFFFFF",9,10)
    for y,z,s in((470,84,"E"),(560,62,"F P"),(635,46,"T O Z"),(695,32,"L P E D")):T(c,450,y,s,z,"1B1622")
    R(c,760,520,330,680,"FFFFFF",9);linea(c,[(925,520),(925,1200)],7);R(c,860,600,130,40,"E2502C",0);R(c,905,555,40,130,"E2502C",0);planta(c,1220,1290,1)
def cuarto_abuelo(c,f):
    if not f:return
    cuarto(c,"8A6B4A","C49A66","6E4630");ventana(c,-200,280,360,430,False);cuadro(c,260,340,170,210,"8FC1B5");cuadro(c,460,300,150,190,"E8B45A");R(c,740,830,420,370,"7A4B2E",9);[R(c,765,860+i*110,370,92,"5E3622",6) for i in range(3)]
    R(c,810,690,240,140,"A8683E",9,20);oval(c,880,760,42,42);fillo(c,hx("3A2C3E"),6);R(c,950,725,75,30,"FFD98A",5);oval(c,985,795,13,13);fillo(c,hx("F4EBDD"),5);cuadro(c,770,360,260,190,"F2C46D");lampara(c,1240,1300)
def casa(c,f):
    if f:
        grad(c,-310,-190,1700,1700,"F2A65A","FBE3B5");oval(c,1050,330,90,90);c.set_source_rgb(*hx("FFF1C4"));c.fill()
        for i in range(6):oval(c,-200+i*330,1130,260,120);c.set_source_rgb(*hx("7FA36B"));c.fill()
    else:
        path(c,[(60,640),(540,330),(1020,640)]);fillo(c,hx("A8432F"),11);R(c,120,636,840,664,"F0D9A8",10);R(c,450,850,190,450,"2F6E63",9);oval(c,608,1080,13,13);fillo(c,hx("F6BE3B"),5);oval(c,540,530,52,52);fillo(c,hx("FFE9A8"),8)
        for x in(185,715):grad(c,x,800,190,190,"FFE9A8","F6A94B");c.rectangle(x,800,190,190);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();linea(c,[(x+95,800),(x+95,990)],8);linea(c,[(x,895),(x+190,895)],8)
        grad(c,-310,1290,1700,830,"8FAE6A","4E6B45");path(c,[(440,1300),(650,1300),(900,2110),(200,2110)]);c.set_source_rgb(*hx("D9C7A8"));c.fill();planta(c,60,1330,1.2);planta(c,1040,1330,1.2)
def velorio(c,f):
    if not f:return
    cuarto(c,"3B2C44","5E4660","3A2A34");R(c,360,400,360,440,"B98A3A",11);R(c,392,432,296,376,"C49A66",6);path(c,[(440,806),(450,742,630,742,640,806)]);fillo(c,hx("7A4B2E"),7);oval(c,540,640,82,96);fillo(c,hx("C98A63"),8);path(c,[(462,610),(470,530,610,530,618,610),(590,575,490,575,462,610)]);fillo(c,hx("D8D4DA"),7)
    for x in(512,568):oval(c,x,640,8,8);c.set_source_rgb(*INK);c.fill()
    linea(c,[(512,682),(525,702,555,702,568,682)],7);R(c,240,1000,600,200,"F4EBDD",9)
    for i in range(6):x=275+i*105;R(c,x,900,36,100,"FFF6DC",6);oval(c,x+18,876,11,21);c.set_source_rgb(*hx("FFC36B"));c.fill()
    for q in(60,1010):
        R(c,q-44,1060,88,170,"7A4B2E",8)
        for i in range(9):a=i*.7;oval(c,q+math.cos(a)*62,1000+math.sin(a)*70,38,38);fillo(c,hx(("F4EBDD","E8697A","F6BE3B")[i%3]),6)
def rayos(c,f):
    if f:
        grad(c,-310,-190,1700,2300,"E2502C","8E2F1B")
        for i in range(14):a=i*PI/7;path(c,[(540,950),(540+math.cos(a)*2200,950+math.sin(a)*2200),(540+math.cos(a+.22)*2200,950+math.sin(a+.22)*2200)]);c.set_source_rgba(1,.75,.3,.22);c.fill()
def arbol(c,x,y,k=1,col="3E8E5A"):
    c.save();c.translate(x,y);c.scale(k,k);path(c,[(-34,0),(-22,-200,-26,-300,-20,-420),(20,-420),(26,-300,22,-200,34,0)]);fillo(c,hx("7A4B2E"),9,(-12,0))
    for a,b,r in((-130,-440,120),(130,-450,125),(0,-580,160),(-90,-560,110),(95,-575,115),(0,-430,130)):oval(c,a,b,r,r*.88);c.set_source_rgb(*INK);c.set_line_width(20);c.stroke()
    for a,b,r in((-130,-440,120),(130,-450,125),(0,-580,160),(-90,-560,110),(95,-575,115),(0,-430,130)):oval(c,a,b,r,r*.88);c.set_source_rgb(*hx(col));c.fill()
    for a,b in((-60,-640),(70,-600),(-140,-470),(120,-480),(0,-500)):linea(c,[(a-34,b),(a-16,b-26,a+16,b-26,a+34,b)],8,osc(hx(col),.3))
    c.restore()
def parque(c,f):
    if f:
        grad(c,-310,-190,1700,1500,"7FCBEA","E9F5E4");oval(c,820,60,80,80);c.set_source_rgb(*hx("FFF1C4"));c.fill()
        for x,y in((-60,120),(420,230),(1150,170)):
            for q,r in((-70,44),(0,64),(74,48)):oval(c,x+q,y,r*1.3,r*.7);c.set_source_rgba(1,1,1,.92);c.fill()
        for i in range(9):h=170+(i*73)%190;c.rectangle(-300+i*195,900-h,150,h+200);c.set_source_rgb(*hx("A9C6CF"));c.fill()
        for i in range(12):oval(c,-280+i*150,1010,130,110);c.set_source_rgb(*hx("7DB77A"));c.fill()
    else:
        grad(c,-310,1060,1700,1100,"8CC46A","4F8A4C");path(c,[(-310,1250),(300,1190,800,1190,1390,1250),(1390,1480),(800,1400,300,1400,-310,1480)]);c.set_source_rgb(*hx("E6D2A4"));c.fill()
        arbol(c,20,1170,1.05);arbol(c,1080,1160,1.15,"2F8F5B");arbol(c,-250,1200,1.2,"5FA04E")
        linea(c,[(850,1175),(850,640)],22);linea(c,[(850,1175),(850,640)],10,hx("3A2C3E"));oval(c,850,610,40,46);fillo(c,hx("FFE9A8"),8);R(c,815,650,70,16,"3A2C3E",6)
        for i in range(22):
            x,y=-280+(i*211)%1650,1500+(i*97)%560;linea(c,[(x-14,y-24),(x,y),(x+14,y-26)],7,hx("3F7A42"))
def calle(c,f):
    if not f:return
    grad(c,-310,-190,1700,1420,"C98A5A","E0AE78");R(c,-330,1040,1740,170,"8E4A3A",7)
    for i in range(16):
        x,y=-280+(i*317)%1640,-120+(i*151)%1000;R(c,x,y,84,34,"B87848",0,5);R(c,x+30,y+42,84,34,"D49A66",0,5)
    R(c,-240,330,470,870,"F1E6D2",9);R(c,-215,430,420,770,"8A95A4",7);[linea(c,[(-210,470+i*46),(200,470+i*46)],5,hx("6B7686")) for i in range(16)];R(c,-250,300,490,110,"2F6E63",9,12);T(c,-5,378,"TLAPALERÍA",56,"F4EBDD")
    R(c,1000,560,320,640,"2E4A7A",9);R(c,1030,600,260,250,osc(hx("2E4A7A"),.2),6);oval(c,1035,920,14,14);fillo(c,hx("F6BE3B"),5)
    linea(c,[(300,1210),(300,-190)],44);linea(c,[(300,1210),(300,-190)],28,hx("8A8F9C"));[linea(c,[(-310,-60+i*60),(200,40+i*60,700,40+i*60,1390,-90+i*60)],6) for i in range(3)]
    linea(c,[(300,130),(470,100)],16);path(c,[(440,90),(560,90),(590,130),(420,130)]);fillo(c,hx("FFE9A8"),8)
    R(c,-330,1200,1740,170,"B7B3B8",7);[linea(c,[(-250+i*260,1204),(-290+i*280,1366)],4,hx("8A8397")) for i in range(7)];R(c,-330,1366,1740,40,"F6BE3B",7);grad(c,-330,1404,1740,720,"4A4560","2A2740")
def veterinaria(c,f):
    if not f:return
    cuarto(c,"F2C9A0","FBE6CC","8FB0A8",tablas=False);R(c,60,280,420,330,"2F6E63",10,16);T(c,270,370,"VETERINARIA",46,"F6BE3B")
    oval(c,270,505,44,36);c.set_source_rgb(*hx("F4EBDD"));c.fill()
    for a,b in((-52,-34),(-19,-62),(19,-62),(52,-34)):oval(c,270+a,500+b,17,22);c.set_source_rgb(*hx("F4EBDD"));c.fill()
    for j in range(3):
        R(c,640,440+j*190,560,24,"7A4B2E",7)
        for i in range(6):h=80+(i*37+j*23)%60;R(c,660+i*88,440+j*190-h,66,h,("E2502C","3E7F86","F6BE3B","8FC1B5","B8507E")[(i+j)%5],6,10);R(c,668+i*88,440+j*190-h*.6,50,26,"FFFDF7",0)
    planta(c,-120,1290,1.2)
def pasteleria(c,f):
    if not f:return
    cuarto(c,"F4B9B0","FBE0D2","B98A7A",tablas=False)
    for i in range(-3,12):
        for j in range(6):
            if (i+j)%2:R(c,i*150-10,1212+j*150,150,150,"E9CFC2",0)
    R(c,-240,270,430,640,"FBF1E4",9);grad(c,-215,295,380,590,"9AD6E6","E9F5E4");linea(c,[(-25,295),(-25,885)],10,hx("FBF1E4"))
    for i in range(9):path(c,[(-300+i*62,240),(-238+i*62,240),(-238+i*62,350),(-250+i*62,384,-288+i*62,384,-300+i*62,350)]);fillo(c,hx("E2502C" if i%2 else "FFFDF7"),6)
    R(c,330,250,420,190,"7A3B4A",10,30);T(c,540,335,"PASTELES",58,"FFFDF7");T(c,540,400,"RAMÍREZ",48,"F6BE3B")
    for j in range(2):
        R(c,820,470+j*230,500,24,"7A4B2E",7)
        for i in range(3):
            x,y=900+i*150,470+j*230;R(c,x-50,y-14,100,14,"FFFFFF",5);R(c,x-42,y-74,84,60,("FFF3E2","7A4B2E","F7B6C2")[(i+j)%3],7,8);R(c,x-42,y-84,84,24,("E8697A","F4EBDD","B8507E")[(i+j)%3],6,10);oval(c,x,y-94,12,12);fillo(c,hx("C8402F"),5)
def mostrador(c):
    R(c,560,1020,860,40,"FFFDF7",9,10);R(c,590,1058,830,330,"E8697A",9);R(c,625,1090,760,170,"FBF1E4",8)
    for i in range(6):x=690+i*125;R(c,x-40,1176,80,60,("7A4B2E","FFF3E2","F7B6C2")[i%3],6,10);R(c,x-40,1164,80,22,("F4EBDD","E8697A","B8507E")[i%3],5,8);oval(c,x,1156,10,10);fillo(c,hx("C8402F"),4)
def jardin_boda(c,f):
    if f:
        grad(c,-310,-190,1700,1500,"F7A072","FCE3C0");oval(c,860,300,90,90);c.set_source_rgb(*hx("FFF1C4"));c.fill()
        for i in range(12):oval(c,-280+i*150,1010,150,150);c.set_source_rgb(*hx("5F9A62" if i%2 else "6FAA6A"));c.fill()
        return
    grad(c,-310,1060,1700,1100,"8CC46A","4F8A4C");path(c,[(400,1130),(680,1130),(1000,2110),(80,2110)]);c.set_source_rgb(*hx("F4EBDD"));c.fill()
    for x in(-190,1270):linea(c,[(x,1180),(x,60)],34);linea(c,[(x,1180),(x,60)],20,hx("7A4B2E"))
    for y,d in((90,230),(210,200)):  # guirnaldas de focos
        linea(c,[(-190,y),(200,y+d,880,y+d,1270,y)],7)
        for i in range(1,14):u=i/14;x=(1-u)**3*-190+3*(1-u)**2*u*200+3*(1-u)*u*u*880+u**3*1270;yy=y+3*u*(1-u)*d;oval(c,x,yy+20,24,24);c.set_source_rgba(*hx("FFE9A8"),.35);c.fill();oval(c,x,yy+20,12,15);fillo(c,hx("FFE9A8"),5)
    rr=random.Random(8)  # invitados al fondo
    for i in range(14):
        x=-250+i*122
        if 330<x<750:continue
        y=1010+(i%2)*34;k=rr.choice(["C98A63","E3B08C","8A5A3E","B97A52"]);R(c,x-52,y+44,104,170,rr.choice(["3E7F86","B8507E","2E4A7A","E8A33A","7F3B2E"]),8,34);oval(c,x,y,42,46);fillo(c,hx(k),8);path(c,[(x-43,y-4),(x-46,y-62,x+46,y-62,x+43,y-4),(x+20,y-28,x-20,y-28,x-43,y-4)]);fillo(c,hx(rr.choice(["1F1A22","3A2230","E4E0E6"])),6)
        for q in(-15,15):oval(c,x+q,y+2,5,6);c.set_source_rgb(*INK);c.fill()
    linea(c,[(290,1190),(270,300,810,300,790,1190)],50);linea(c,[(290,1190),(270,300,810,300,790,1190)],34,hx("FFFDF7"))
    for i in range(27):u=i/26;x=(1-u)**3*290+3*(1-u)**2*u*270+3*(1-u)*u*u*810+u**3*790;y=(1-u)**3*1190+3*(1-u)**2*u*300+3*(1-u)*u*u*300+u**3*1190;rd=30+(i*7)%16;oval(c,x+(-14 if i%2 else 14),y,rd,rd);fillo(c,hx(("E8697A","FFFDF7","3E8E5A","F6BE3B","3E8E5A")[i%5]),7)
def panteon(c,f):
    if f:
        grad(c,-310,-190,1700,1500,"8E7CB8","F6C9A8")
        for i in range(9):oval(c,-280+i*210,1060,190,130);c.set_source_rgb(*hx("7C8FA0"));c.fill()
        return
    grad(c,-310,1060,1700,1100,"8FAE7A","4E6B55");arbol(c,-60,1170,1.35,"9A7AC8");arbol(c,1230,1160,1.1,"8468B4")
    for x,y,k in((180,1150,.5),(430,1130,.45),(950,1140,.5)):
        c.save();c.translate(x,y);c.scale(k,k);path(c,[(-90,0),(-90,-210),(-90,-300,90,-300,90,-210),(90,0)]);fillo(c,hx("A9A6B8"),12,(-16,-8));c.restore()
    for i in range(40):x,y=-290+(i*233)%1660,1240+(i*131)%800;oval(c,x,y,11,7);c.set_source_rgb(*hx("B79BE8"));c.fill()
def m_lapida(c):
    R(c,-190,-46,380,46,"8A8798",9,8);path(c,[(-150,-46),(-150,-330),(-150,-470,150,-470,150,-330),(150,-46)]);fillo(c,hx("C9C6D4"),10,(-22,-10));T(c,0,-270,"LAURA",66,"3A3448");linea(c,[(-80,-236),(80,-236)],5,hx("8A8798"));T(c,0,-186,"SIEMPRE",30,"5A5468")
    for x,k in((-200,"F6BE3B"),(200,"E8697A")):
        for i in range(5):a=-.9+i*.45;ex,ey=x+math.sin(a)*62,-70-math.cos(a)*78;linea(c,[(x,-30),(ex,ey)],6,hx("3E8E5A"));oval(c,ex,ey,21,21);fillo(c,hx(k),6);oval(c,ex,ey,7,7);c.set_source_rgb(*hx("7A4B2E"));c.fill()
        path(c,[(x-34,-56),(x+34,-56),(x+24,0),(x-24,0)]);fillo(c,hx("C8643C"),7)
def m_pastel(c):objeto(c,"pastel",0,-62,0)
def m_mesa_boda(c):  # mesa con el pastel de tres pisos
    path(c,[(-190,-300),(190,-300),(215,0),(-215,0)]);fillo(c,hx("FFFDF7"),9,(-20,0));[linea(c,[(q,-280),(q*1.12,-14)],5,hx("D9CFE0")) for q in(-120,-40,40,120)];oval(c,0,-300,192,26);fillo(c,hx("F4EBDD"),8)
    for y,w,h in((-310,130,105),(-415,95,95),(-510,60,85)):
        R(c,-w,y-h,2*w,h,"FFF3E2",8,10);path(c,[(-w,y-h),(w,y-h),(w,y-h+22)]+[(w-(i+.25)*2*w/6,y-h+48,w-(i+.75)*2*w/6,y-h+48,w-(i+1)*2*w/6,y-h+22) for i in range(6)]);fillo(c,hx("F7B6C2"),5)
        for q in(-.75,.1,.8):oval(c,q*w,y-12,15,15);fillo(c,hx("E8697A"),5)
    oval(c,0,-616,24,22);fillo(c,hx("C8402F"),6)
def m_banca(c):
    for y in(-430,-350):R(c,-330,y,660,56,"A8683E",9,12)
    R(c,-350,-232,700,50,"8A5232",9,12)
    for q in(-290,250):R(c,q,-184,40,184,"3A2C3E",8);R(c,q,-440,40,210,"3A2C3E",8)
def m_mesa_vet(c):
    R(c,-250,-262,500,42,"DDE6EA",9,12);R(c,-46,-222,92,190,"8A95A4",8);R(c,-130,-34,260,34,"6B7686",8,10)
def m_cartel(c):c.scale(1.35,1.35);objeto(c,"cartel",0,0,0)
def m_sillon(c):  # muebles: origen en el piso, al centro
    R(c,-190,-560,380,440,"8E3F36",9,70);R(c,-215,-330,90,280,"7A332C",9,36);R(c,125,-330,90,280,"7A332C",9,36);R(c,-140,-230,280,120,"A34B40",9,26)
    for q in(-170,140):R(c,q,-50,30,50,"5B3A28",7)
def bodega(c,f,fiesta=False):
    if not f:return
    cuarto(c,"6F8796","A9BCC4","7C7A80",zoc="F6BE3B",tablas=False);[linea(c,[(-310+i*62,-190),(-310+i*62,1165)],3,hx("647A88")) for i in range(28)]
    R(c,300,420,480,760,"C9CDD3",10);[linea(c,[(306,470+i*54),(774,470+i*54)],5,hx("8A8F9C")) for i in range(13)];R(c,450,1090,180,26,"3A2C3E",6)
    for x in(-290,850):
        for j in range(4):
            y=520+j*215;R(c,x,y,500,26,"E2502C",7);rr=random.Random(j*5+x);xx=x+22
            while xx<x+410:w=rr.randint(80,130);h=rr.randint(80,150);R(c,xx,y-h,w,h,rr.choice(["C49A66","B98350","D9B27C"]),7);R(c,xx+w/2-9,y-h,18,h,"E9D3A8",0);xx+=w+8
        for q in(x,x+478):R(c,q,350,24,850,"2E4A7A",7)
    for i in range(6):c.rectangle(-250+i*290,1250,170,16);c.set_source_rgba(*hx("F6BE3B"),.8);c.fill()
    if not fiesta:
        for x in(180,900):linea(c,[(x,-190),(x,120)],8);path(c,[(x-30,120),(x+30,120),(x+90,190),(x-90,190)]);fillo(c,hx("3A2C3E"),8)
        return
    for y,d in((40,60),(330,46)):  # papel picado
        linea(c,[(-310,y),(200,y+d,880,y+d,1390,y)],6)
        for i in range(12):
            u=(i+.5)/12;x=-310+1700*u;yy=y+3*u*(1-u)*d;c.save();c.translate(x,yy);path(c,[(-60,0),(60,0),(60,84)]+[(60-20*k,84+(20 if k%2 else 0)) for k in range(1,6)]+[(-60,84)]);fillo(c,hx(("E8509A","F6BE3B","2E8C86","E2502C","8468B4")[i%5]),5)
            for a,b in((-28,30),(28,30),(0,54),(-28,74),(28,74)):oval(c,a,b,9,9);c.set_source_rgba(1,1,1,.75);c.fill()
            c.restore()
    linea(c,[(1000,-190),(1000,250)],6);c.save();c.translate(1000,560)  # pinata de siete picos
    for i in range(7):
        a=i*2*PI/7-PI/2;path(c,[(math.cos(a-.33)*92,math.sin(a-.33)*92),(math.cos(a)*200,math.sin(a)*200),(math.cos(a+.33)*92,math.sin(a+.33)*92)]);fillo(c,hx(("E8509A","F6BE3B","2E8C86")[i%3]),7);[linea(c,[(math.cos(a)*196,math.sin(a)*196),(math.cos(a)*196+q,math.sin(a)*196+46)],5,hx("FFFDF7")) for q in(-14,0,14)]
    for r,k in((100,"8468B4"),(72,"F6BE3B"),(42,"E8509A")):oval(c,0,0,r,r);fillo(c,hx(k),7)
    c.restore()
def bodega_posada(c,f):bodega(c,f,True)
def estacionamiento(c,f):
    if f:
        grad(c,-310,-190,1700,1500,"2B3566","F0A98C");rr=random.Random(9)
        for i in range(30):oval(c,-310+rr.random()*1700,-190+rr.random()*500,3,3);c.set_source_rgba(1,1,1,.7);c.fill()
        for i in range(11):h=200+rr.random()*260;c.rectangle(-310+i*160,1100-h,150,h);c.set_source_rgb(*hx("5A5480"));c.fill()
        return
    R(c,-330,430,900,800,"8FA7B5",10);[linea(c,[(-310+i*64,500),(-310+i*64,1225)],4,hx("748C9A")) for i in range(14)];R(c,-350,400,940,60,"2E4A7A",9);R(c,-230,560,330,110,"F6BE3B",9,12);T(c,-65,638,"BODEGA 4",56,"1B1622")
    R(c,150,720,330,510,"C9CDD3",9);[linea(c,[(155,770+i*50),(475,770+i*50)],5,hx("8A8F9C")) for i in range(9)]
    for i in range(14):x=590+i*62;linea(c,[(x,1230),(x,800)],7,hx("3A2C3E"))
    for y in(850,1150):linea(c,[(580,y),(1400,y)],10,hx("3A2C3E"))
    R(c,900,760,330,470,"F4EBDD",9);R(c,870,730,390,44,"C8402F",9);grad(c,935,820,260,180,"FFE9A8","F6A94B");c.rectangle(935,820,260,180);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();T(c,1065,1090,"VIGILANCIA",36,"1B1622")
    linea(c,[(700,1230),(700,360)],30);linea(c,[(700,1230),(700,360)],16,hx("8A8F9C"));linea(c,[(700,366),(590,350)],16);path(c,[(560,336),(640,336),(660,372),(540,372)]);fillo(c,hx("FFE9A8"),8)
    grad(c,-310,1225,1700,900,"5E5A70","2F2C44");linea(c,[(-330,1228),(1400,1228)],9)
    for i in range(6):path(c,[(-240+i*330,1262),(-222+i*330,1262),(-400+(i*430),2110),(-440+(i*430),2110)]);c.set_source_rgba(1,1,1,.5);c.fill()
_CAB=[(-250,-262),(-215,-400,-160,-470,-70,-474),(120,-480),(200,-470,250,-390,300,-262)]
def m_coche_int(c):path(c,_CAB);fillo(c,hx("3B3350"),9);path(c,[(-190,-250),(-190,-400,-90,-410,-80,-250)]);fillo(c,hx("6B5A78"),7)
def _coche(c,alfa):  # de lado, origen en el piso al centro; ventanas empanadas
    oval(c,0,2,450,24);c.set_source_rgba(0,0,0,.3);c.fill();rj=hx("B8507E")
    path(c,_CAB);c.set_source_rgba(*hx("E6F0F6"),alfa);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(34);c.stroke();path(c,_CAB);c.set_source_rgb(*rj);c.set_line_width(18);c.stroke()
    linea(c,[(40,-474),(48,-262)],32);linea(c,[(40,-474),(48,-262)],17,rj)
    for a,b in((-150,-330),(-60,-420),(110,-400),(190,-320)):linea(c,[(a,b),(a+26,b-34)],7,(1,1,1))
    path(c,[(-420,-90),(-436,-190,-420,-256,-330,-264),(300,-268),(390,-256,440,-230,440,-150),(442,-80),(-420,-70)]);fillo(c,rj,10,(-10,-26))
    linea(c,[(48,-258),(44,-86)],6,osc(rj,.35));linea(c,[(-250,-258),(-238,-140)],6,osc(rj,.35));linea(c,[(-20,-216),(22,-216)],11);linea(c,[(200,-216),(242,-216)],11)
    R(c,392,-222,44,46,"FFE9A8",7,12);R(c,-430,-226,30,52,"E2502C",7,8);R(c,-440,-96,890,30,"8A8F9C",8,12)
    for x in(-255,265):oval(c,x,-62,76,76);fillo(c,hx("2A2430"),9);oval(c,x,-62,40,40);fillo(c,hx("C9CDD3"),7);[linea(c,[(x,-62),(x+math.cos(a)*30,-62+math.sin(a)*30)],6,hx("8A8F9C")) for a in(0,2.1,4.2)]
def m_coche(c):m_coche_int(c);_coche(c,.72)
def coche(c):c.save();c.translate(560,1395);c.scale(1.3,1.3);_coche(c,.2);c.restore()
def m_interior(c):c.scale(1.3,1.3);m_coche_int(c)
def m_moto(c,mono=True):  # moto de la rifa, de lado
    oval(c,0,2,250,18);c.set_source_rgba(0,0,0,.3);c.fill();rj=hx("E2502C")
    for x in(-165,175):oval(c,x,-82,82,82);fillo(c,hx("2A2430"),9);oval(c,x,-82,52,52);fillo(c,hx("C9CDD3"),7);[linea(c,[(x,-82),(x+math.cos(a)*48,-82+math.sin(a)*48)],5,hx("6B7686")) for a in(0,1.05,2.1,3.14,4.2,5.25)];oval(c,x,-82,14,14);fillo(c,hx("3A2C3E"),5)
    tubo(c,[(-165,-82),(-20,-110)],hx("8A8F9C"),20,7);tubo(c,[(175,-82),(118,-300)],hx("C9CDD3"),20,7);R(c,-70,-170,130,100,"8A8F9C",8,20);[linea(c,[(-54,-150+i*20),(44,-150+i*20)],5) for i in range(4)];tubo(c,[(-30,-66),(-150,-44),(-250,-60)],hx("C9CDD3"),20,7)
    path(c,[(-250,-196),(-200,-250,-120,-240,-60,-190),(60,-180),(80,-230),(-30,-216),(-120,-216,-190,-200,-250,-196)]);fillo(c,rj,8)
    path(c,[(-60,-186),(-50,-270,20,-300,110,-280),(116,-220,80,-180,30,-170)]);fillo(c,rj,9,(-10,-12));path(c,[(-230,-226),(-210,-262,-80,-262,-40,-240),(-50,-206),(-200,-206)]);fillo(c,hx("3A2C3E"),8)
    path(c,[(100,-176),(130,-210,230,-200,258,-120),(220,-160,150,-170,100,-176)]);fillo(c,rj,8);tubo(c,[(118,-300),(78,-352),(40,-346)],hx("3A2C3E"),16,6);oval(c,140,-290,34,34);fillo(c,hx("FFE9A8"),8)
    if mono:
        for q in(-1,1):path(c,[(20,-290),(20+q*34,-352,20+q*96,-336,20,-290)]);fillo(c,hx("F6BE3B"),8);linea(c,[(20,-290),(20+q*34,-226)],20);linea(c,[(20,-290),(20+q*34,-226)],9,hx("F6BE3B"))
        oval(c,20,-292,18,18);fillo(c,hx("F6BE3B"),7)
def m_urna(c):R(c,-90,-250,180,250,"7A4B2E",9,8);R(c,-80,-400,160,150,"BFE8F5",9,10);[(c.save(),c.translate(-50+(i*37)%104,-285-(i*23)%60),c.rotate(i),R(c,-20,-12,40,24,"FFFDF7",4),c.restore()) for i in range(9)];R(c,-34,-412,68,14,"1B1622",0)
def abarrotes(c,f):
    if not f:return
    cuarto(c,"E9B872","F6DDA6","A9685A",zoc="2F6E63",tablas=False)
    for i in range(-3,12):
        for j in range(6):
            if (i+j)%2:R(c,i*150-10,1212+j*150,150,150,"C98A72",0)
    R(c,-60,235,760,130,"C8402F",10,18);T(c,320,328,"ABARROTES",92,"FFF3D6")
    rr=random.Random(21)
    for j in range(4):  # repisas con latas, frascos y cajas
        y=590+j*190;x=-280
        while x<690:
            w=rr.randint(48,74);h=rr.randint(74,122);k=rr.choice(["E2502C","2E8C86","F6BE3B","B8507E","3E8E5A","2E4A7A","FFFDF7"]);R(c,x,y-h,w,h,k,6,rr.choice([0,8,18]));R(c,x+6,y-h*.66,w-12,h*.34,"FFF6DC" if k!="FFFDF7" else "E2502C",0);x+=w+9
        R(c,-300,y,1010,24,"7A4B2E",7)
    R(c,800,430,330,760,"2E4A7A",10,16);grad(c,828,520,274,600,"BFE8F5","7FB8CE");c.rectangle(828,520,274,600);c.set_source_rgb(*INK);c.set_line_width(7);c.stroke();T(c,965,496,"BIEN FRÍO",42,"FFFDF7")
    for j in range(4):
        for i in range(5):x,y=855+i*55,655+j*145;R(c,x-17,y-70,34,70,("E2502C","3E8E5A","F6BE3B")[(i+j)%3],5,8);R(c,x-8,y-98,16,30,("E2502C","3E8E5A","F6BE3B")[(i+j)%3],5)
        linea(c,[(832,660+j*145),(1098,660+j*145)],7,hx("F4EBDD"))
    linea(c,[(-310,60),(1390,60)],7)  # tira de botanas colgadas
    for i in range(12):
        x=-250+i*142;linea(c,[(x,60),(x,84)],5);path(c,[(x-46,84),(x+46,84),(x+38,130,x+38,160,x+48,204),(x-48,204),(x-38,160,x-38,130,x-46,84)]);fillo(c,hx(("F6BE3B","E8509A","3E8E5A","E2502C")[i%4]),6,(-10,-4));oval(c,x,146,22,22);fillo(c,(1,1,1),0)
def barra(c):  # mostrador de la tienda, a la derecha
    R(c,560,1030,860,42,"F4EBDD",9,10);R(c,590,1070,830,320,"2F6E63",9);[R(c,620+i*190,1104,164,240,"3E8E7E",7,8) for i in range(4)]
    for x,k in((640,"E8509A"),(1000,"F6BE3B")):
        R(c,x-44,926,88,104,"DDF0F5",7,16);[(oval(c,x-24+(i%3)*24,1010-(i//3)*24,11,11),fillo(c,hx(k if i%2 else "E2502C"),3)) for i in range(9)];R(c,x-48,908,96,26,"C8402F",7,8)
def empeno(c,f):
    if not f:return
    cuarto(c,"5F5A86","8E84AE","5A4A58",tablas=False);R(c,-90,240,680,150,"F6BE3B",10,14);T(c,250,344,"EMPEÑOS",104,"1B1622")
    for j in range(3):R(c,-300,680+j*240,850,26,"3A2C3E",7)
    # guitarra, tele, reloj, trompeta de cajas y otros recuerdos ajenos
    c.save();c.translate(20,600);c.rotate(.08);R(c,-11,-170,22,130,"5E3622",6);oval(c,0,-20,46,44);fillo(c,hx("C8743C"),8);oval(c,0,32,62,48);fillo(c,hx("C8743C"),8);oval(c,0,-2,17,17);fillo(c,INK,0);c.restore()
    R(c,130,540,200,136,"231C2B",8,10);R(c,148,556,140,104,"8FC1B5",5,10);oval(c,309,580,9,9);fillo(c,hx("F6BE3B"),4)
    oval(c,440,600,66,66);fillo(c,hx("F4EBDD"),10);linea(c,[(440,600),(440,556)],8);linea(c,[(440,600),(470,616)],8)
    for x,w,h,k in((-280,120,110,"E2502C"),(-130,150,80,"8A95A4"),(50,90,130,"2E8C86"),(170,170,96,"7A4B2E"),(370,130,120,"B8507E")):R(c,x,918-h,w,h,k,8,14);R(c,x+w-52,918-h+12,44,30,"FFFDF7",4)
    for x in(-250,-100,60,220,380):oval(c,x,1120,34,40);fillo(c,hx("F6BE3B"),7);oval(c,x,1120,17,22);fillo(c,hx("5F5A86"),5)
    linea(c,[(540,-190),(540,70)],8);path(c,[(470,70),(610,70),(660,150),(420,150)]);fillo(c,hx("2E8C86"),9)
def ventanilla(c):  # caja de la casa de empeno, a la derecha
    R(c,560,1030,860,42,"B98A3A",9,8);R(c,590,1070,830,320,"3A2F58",9);[R(c,625+i*200,1106,170,230,"4E4275",7) for i in range(4)]
    R(c,566,300,30,734,"B98A3A",8);R(c,566,290,860,70,"B98A3A",9);T(c,830,342,"CAJA",48,"1B1622");[linea(c,[(650+i*70,362),(650+i*70,440)],15) for i in range(11)];[linea(c,[(650+i*70,362),(650+i*70,436)],7,hx("F6BE3B")) for i in range(11)]
def empeno_calle(c,f):
    if not f:return
    grad(c,-310,-190,1700,1420,"4E6E8E","86A3B5")
    for i in range(18):x,y=-290+(i*293)%1640,-150+(i*173)%420;R(c,x,y,88,34,"7391A6",0,5)
    R(c,-330,1050,1740,170,"2E3A5E",7);R(c,60,250,1010,150,"F6BE3B",10,14);T(c,565,360,"CASA DE EMPEÑO",98,"1B1622")
    for i in range(17):path(c,[(60+i*59.4,400),(60+(i+1)*59.4,400),(60+(i+1)*59.4,462),(60+(i+.8)*59.4,486,60+(i+.2)*59.4,486,60+i*59.4,462)]);fillo(c,hx("E2502C" if i%2 else "FFFDF7"),6)
    R(c,440,540,620,560,"F1E6D2",10);grad(c,466,566,568,508,"FFE9A8","E9A85A");R(c,466,1040,568,34,"7A4B2E",7);c.rectangle(466,566,568,508);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
    R(c,90,540,290,670,"5E3622",10);R(c,122,574,226,300,"FFE09A",7);linea(c,[(235,574),(235,874)],7);oval(c,346,930,14,14);fillo(c,hx("F6BE3B"),5);R(c,152,640,166,70,"C8402F",7,8);T(c,235,690,"6 PM",46,"FFFDF7")
    R(c,-330,1200,1740,170,"B7B3B8",7);[linea(c,[(-250+i*260,1204),(-290+i*280,1366)],4,hx("8A8397")) for i in range(7)];R(c,-330,1366,1740,40,"F6BE3B",7);grad(c,-330,1404,1740,720,"4A4560","2A2740")
def costura(c,f):  # cuarto de costura de la comadre
    if not f:return
    cuarto(c,"D98BA0","F0B9BE","8A5A4E");ventana(c,-150,300,330,400,False)
    R(c,300,330,420,250,"F4EBDD",9,8)
    for i in range(18):x,y=350+(i%6)*64,390+(i//6)*70;R(c,x-20,y-20,40,40,("E2502C","F6BE3B","2E8C86","8468B4","3E8E5A","2E4A7A")[(i*5+i//6)%6],5,6);[linea(c,[(x-20,y+q),(x+20,y+q)],2) for q in(-8,2,12)]
    linea(c,[(820,420),(1330,420)],14);linea(c,[(820,420),(1330,420)],6,hx("8A8F9C"))
    for x,k in((900,"2E8C86"),(1070,"F6BE3B"),(1240,"8468B4")):linea(c,[(x,420),(x,450)],6);path(c,[(x-34,456),(x+34,456),(x+26,560),(x+74,800),(x-74,800),(x-26,560)]);fillo(c,hx(k),8,(-14,0))
def _maq(c):  # cabeza de maquina de coser antigua; origen al centro de su base
    ng=hx("2A2430");oro=hx("F6BE3B");R(c,-165,-34,330,34,"3A2C3E",8,8)
    path(c,[(60,-34),(66,-110,60,-130,40,-140),(-60,-146),(-84,-144,-84,-120,-84,-88),(-128,-88),(-130,-190,-120,-214,-70,-216),(70,-216),(130,-214,136,-150,132,-34)]);fillo(c,ng,9,(-10,-8));linea(c,[(-104,-88),(-104,-40)],12);linea(c,[(-104,-88),(-104,-42)],5,hx("DDE6EA"))
    linea(c,[(-96,-182),(-40,-200,20,-164,90,-186)],6,oro);oval(c,98,-120,16,28);c.set_source_rgb(*oro);c.set_line_width(5);c.stroke()
    oval(c,156,-150,20,58);fillo(c,hx("C9CDD3"),8);R(c,-16,-262,32,44,"E8509A",6,5);linea(c,[(0,-240),(-60,-250,-100,-230,-104,-90)],3,hx("E8509A"))
def m_maquina(c):
    R(c,-240,-420,480,38,"8A5232",9,8);R(c,-226,-382,120,70,"6B3E26",7);oval(c,-166,-347,9,9);fillo(c,hx("F6BE3B"),4)
    for q in(-1,1):linea(c,[(q*200,-380),(q*120,-240,q*230,-140,q*190,-6)],26);linea(c,[(q*200,-380),(q*120,-240,q*230,-140,q*190,-6)],12,hx("5A5468"))
    oval(c,60,-190,96,96);c.set_source_rgb(*INK);c.set_line_width(24);c.stroke_preserve();c.set_source_rgb(*hx("5A5468"));c.set_line_width(10);c.stroke();R(c,-130,-54,240,24,"5A5468",7,6);c.translate(0,-420);_maq(c)
def m_mesa_costura(c):
    R(c,-240,-420,480,38,"8A5232",9,8);R(c,-226,-382,120,70,"6B3E26",7)
    for q in(-200,200):linea(c,[(q,-380),(q,-6)],26);linea(c,[(q,-380),(q,-6)],12,hx("5A5468"))
    path(c,[(-160,-424),(-130,-450,120,-450,170,-424)]);c.set_source_rgba(1,1,1,.55);c.fill()
def m_maq_vitrina(c):c.scale(1.25,1.25);_maq(c)
def m_maq_regalo(c):  # maquina nueva con mono
    R(c,-190,-190,380,190,"C49A66",9);[R(c,q,-190,30,190,"E9D3A8",0) for q in(-15,)];T(c,-100,-80,"FRÁGIL",30,"C8402F");c.translate(0,-190);c.scale(.95,.95);_maq(c)
    for q in(-1,1):path(c,[(20,-216),(20+q*34,-278,20+q*96,-262,20,-216)]);fillo(c,hx("E2502C"),8)
def m_catre(c):  # cama de enfermo, de lado
    R(c,-330,-470,40,470,"7A4B2E",9,10);R(c,290,-330,40,330,"7A4B2E",9,10);R(c,-300,-190,600,90,"8A5232",9);R(c,-296,-270,590,90,"FFFDF7",9,26);R(c,-290,-350,170,90,"F4EBDD",8,34)
def cobija(c):  # va al frente: tapa las piernas del enfermo
    path(c,[(300,1050),(420,1010,640,1040,760,1050),(790,1100,790,1180,770,1250),(290,1250)]);fillo(c,hx("3E7F86"),9,(-14,-10));[linea(c,[(330+i*110,1046),(320+i*116,1240)],9,hx("F6BE3B")) for i in range(5)]
def _alumno(c,x,y,i):  # companero sentado al fondo
    k=("C98A63","E3B08C","8A5A3E","B97A52","D79C70")[i%5];R(c,x-56,y+46,112,150,("3E7F86","E8A33A","7F3B2E","6A4BA0","5F9A62")[i%5],8,36);oval(c,x,y,46,50);fillo(c,hx(k),8,(-10,-4))
    path(c,[(x-47,y-2),(x-52,y-66,x+52,y-66,x+47,y-2),(x+22,y-30,x-22,y-30,x-47,y-2)]);fillo(c,hx(("1F1A22","8A8397","3A2230","5A3A28","D8D4DA")[i%5]),7)
    for q in(-16,16):oval(c,x+q,y+4,5,7);c.set_source_rgb(*INK);c.fill()
    linea(c,[(x-9,y+27),(x+9,y+27)],5);R(c,x-92,y+136,184,24,"C98F4E",7,6);path(c,[(x-34,y+136),(x-22,y+122),(x+34,y+122),(x+26,y+136)]);fillo(c,hx("FFFDF7"),4);linea(c,[(x-76,y+160),(x-76,y+290)],9);linea(c,[(x+76,y+160),(x+76,y+290)],9)
def aula(c,f,examen=False):
    if not f:return
    cuarto(c,"5E8F86","A9C9B4","7A5A48",zoc="2F5A55");R(c,90,280,900,430,"8A5232",10,10);R(c,116,306,848,378,"234A3E",7)
    if examen:T(c,540,420,"EXAMEN FINAL",92,"F4EBDD");T(c,540,520,"7:00 A 9:00 PM",62,"F6BE3B")
    else:T(c,540,410,"PREPA NOCTURNA",74,"F4EBDD");T(c,540,500,"SALÓN 4",70,"F6BE3B");linea(c,[(300,560),(780,560)],5,hx("F4EBDD"));T(c,540,625,"a² + b² = c²",46,"F4EBDD")
    R(c,300,706,480,20,"8A5232",6);[R(c,350+i*70,694,44,13,k,4,4) for i,k in enumerate(("FFFDF7","F6BE3B","E8697A"))]
    ventana(c,-250,300,260,400);R(c,1070,320,250,190,"F2C46D",9);[R(c,1090+i*74,345,60,64,k,4) for i,k in enumerate(("FFFDF7","8FC1B5","E8697A"))];R(c,1090,425,206,64,"FFFDF7",4)
    for x in(200,880):linea(c,[(x-60,-190),(x-60,70)],6);linea(c,[(x+60,-190),(x+60,70)],6);R(c,x-150,70,300,34,"FFFBE6",8,10)
    if examen:[_alumno(c,-200+i*185,940+(i%2)*26,i) for i in range(8)]
def aula_examen(c,f):aula(c,f,True)
def pasillo_escuela(c,f):
    if not f:return
    cuarto(c,"D9C9A0","EFE3C2","8A7F8C",zoc="3E6FB0",tablas=False);grad(c,-310,820,1700,346,"4F83B8","3E6FB0");linea(c,[(-310,820),(1390,820)],9)
    for i in range(-3,12):
        for j in range(6):
            if (i+j)%2:R(c,i*150-10,1212+j*150,150,150,"776C7C",0)
    for x,n in((-230,"3"),(620,"4")):
        R(c,x-22,500,374,696,"F1E6D2",8);R(c,x,522,330,674,"A8502F",9);grad(c,x+70,580,190,230,"FFE9A8","F6C46B");c.rectangle(x+70,580,190,230);c.set_source_rgb(*INK);c.set_line_width(7);c.stroke();oval(c,x+290,890,15,15);fillo(c,hx("F6BE3B"),5);R(c,x-10,370,350,96,"2F5A45",8,12);T(c,x+165,440,"SALÓN "+n,64,"FFFDF7")
    for i in range(3):R(c,185+i*128,600,120,590,("E2A33A","D9622B","E2A33A")[i],8);[linea(c,[(215+i*128,650+q*18),(275+i*128,650+q*18)],5) for q in range(4)];oval(c,285+i*128,900,9,9);fillo(c,hx("3A2C3E"),3)
    R(c,1030,560,300,230,"B98350",9);[R(c,1050+(i%3)*90,580+(i//3)*100,72,82,("FFFDF7","F6BE3B","8FC1B5","E8697A")[i%4],4) for i in range(6)]
    for x in(180,900):linea(c,[(x,-190),(x,70)],8);R(c,x-130,70,260,34,"FFFBE6",8,10)
def m_silla(c):  # silla escolar
    R(c,-92,-520,184,150,"E2A33A",9,24)
    for q in(-1,1):linea(c,[(q*80,-400),(q*88,-6)],24);linea(c,[(q*80,-400),(q*88,-6)],11,hx("8A8F9C"))
    R(c,-104,-226,208,36,"E2A33A",8,12)
def _pupitre(c,x):
    for q in(-1,1):linea(c,[(x+q*150,1070),(x+q*160,1345)],26);linea(c,[(x+q*150,1070),(x+q*160,1345)],12,hx("8A8F9C"))
    R(c,x-150,1072,300,56,"A8743E",8);R(c,x-185,1040,370,36,"D9A05C",9,10);path(c,[(x-62,1042),(x-40,1018),(x+66,1018),(x+54,1042)]);fillo(c,hx("FFFDF7"),6);linea(c,[(x+92,1032),(x+138,1024)],13);linea(c,[(x+92,1032),(x+134,1025)],6,hx("F6BE3B"))
def pupitre(c):_pupitre(c,300)
def pupitres(c):_pupitre(c,290);_pupitre(c,790)
def mesa_libros(c):  # mesa de la casa con libros y lampara, para estudiar
    path(c,[(40,1080),(1040,1080),(1100,1170),(-20,1170)]);fillo(c,hx("B9783F"),9);R(c,-20,1166,1120,56,"8A5232",9);[R(c,x,1220,46,190,"6B3E26",8) for x in(20,1014)]
    for i,(w,k) in enumerate(((210,"C8402F"),(180,"2E8C86"),(196,"F6BE3B"))):R(c,850-w/2+(i%2)*12,1086-i*36,w,36,k,7,5);R(c,850-w/2+18+(i%2)*12,1094-i*36,12,20,"FFFDF7",0)
    path(c,[(330,1126),(370,1096),(480,1104),(590,1096),(630,1126),(480,1136)]);fillo(c,hx("FFFDF7"),7);linea(c,[(480,1104),(480,1136)],5)
    R(c,690,1050,54,62,"E8697A",7,8)
def _luces(c,x0,x1,y,d,n):  # serie de foquitos
    linea(c,[(x0,y),(x0+(x1-x0)*.3,y+d,x0+(x1-x0)*.7,y+d,x1,y)],6)
    for i in range(1,n):u=i/n;x=(1-u)**3*x0+3*(1-u)**2*u*(x0+(x1-x0)*.3)+3*(1-u)*u*u*(x0+(x1-x0)*.7)+u**3*x1;yy=y+3*u*(1-u)*d;k=("E2502C","F6BE3B","3E8E5A","6FC8F0")[i%4];oval(c,x,yy+16,24,24);c.set_source_rgba(*hx(k),.3);c.fill();oval(c,x,yy+16,10,14);fillo(c,hx(k),4)
def _cielo_noche(c,x,w):
    grad(c,x,-190,w,1500,"0F1538","5A3F7E");rr=random.Random(12)
    for i in range(40):oval(c,x+rr.random()*w,-190+rr.random()*900,3,3);c.set_source_rgba(1,1,1,.75);c.fill()
def puerta_corte(c,f):  # la casa partida: ella adentro (x<515), el afuera (x>585)
    if not f:return
    c.save();c.rectangle(-310,-190,850,2300);c.clip();cuarto(c,"C9705A","E9A27E","8A5A3E");ventana(c,-250,330,240,340);cuadro(c,60,400,190,230,"F2C46D");_luces(c,-310,520,190,90,11);R(c,320,520,140,18,"7A4B2E",6);[(linea(c,[(345+i*44,538),(345+i*44,566)],7),) for i in range(3)];path(c,[(320,566),(372,566),(392,800),(300,800)]);fillo(c,hx("3E6FB0"),8,(-10,0));c.restore()
    c.save();c.rectangle(560,-190,830,2300);c.clip();_cielo_noche(c,560,830);rr=random.Random(4)
    for i in range(6):
        h=330+rr.random()*230;x=600+i*140;c.rectangle(x,1200-h,132,h);c.set_source_rgb(*hx("2A2B5C"));c.fill()
        for k in range(8):c.rectangle(x+18+(k%2)*56,1225-h+(k//2)*70,34,38);c.set_source_rgba(*hx("FFD36B"),rr.choice([.15,.85]));c.fill()
    linea(c,[(1150,1220),(1150,560)],28);linea(c,[(1150,1220),(1150,560)],14,hx("8A8F9C"));oval(c,1150,530,46,46);fillo(c,hx("FFE9A8"),8)
    R(c,540,1200,900,172,"9C97A8",7);[linea(c,[(690+i*230,1204),(660+i*240,1366)],4,hx("77718A")) for i in range(4)];R(c,540,1370,900,40,"F6BE3B",7);grad(c,540,1408,900,720,"4A4560","2A2740");c.restore()
    R(c,506,-200,88,560,"A8553F",9);[linea(c,[(512,-160+i*62),(588,-160+i*62)],5,hx("7F3B2E")) for i in range(8)]  # muro cortado
    R(c,496,352,108,34,"F1E6D2",8);R(c,524,388,52,900,"2F6E63",9);[linea(c,[(524,600+i*250),(576,600+i*250)],5,hx("1F4C45")) for i in range(3)]
    R(c,498,868,30,64,"F6BE3B",6,6);R(c,572,868,30,64,"F6BE3B",6,6);oval(c,494,956,15,15);fillo(c,hx("F6BE3B"),6);oval(c,606,956,15,15);fillo(c,hx("F6BE3B"),6)
    path(c,[(500,1322),(600,1322),(640,2110),(460,2110)]);fillo(c,hx("6E4A3A"),7);R(c,486,1316,128,26,"F1E6D2",7)
def _corona(c,x,y):
    for i in range(12):a=i*PI/6;oval(c,x+math.cos(a)*62,y+math.sin(a)*62,26,26);fillo(c,hx("3E8E5A" if i%2 else "2F7349"),6)
    for a in(.4,1.9,3.3,4.6):oval(c,x+math.cos(a)*62,y+math.sin(a)*62,10,10);fillo(c,hx("E2502C"),4)
    for q in(-1,1):path(c,[(x,y+66),(x+q*22,y+34,x+q*60,y+44,x,y+66)]);fillo(c,hx("E2502C"),6)
def recibidor(c,f):  # la puerta de la calle vista desde adentro
    if not f:return
    cuarto(c,"4F7F8C","8FB9BC","8A5A3E");R(c,350,330,420,880,"F1E6D2",9);R(c,382,362,356,846,"2F6E63",9);[R(c,420,400+j*420,280,340,"285D54",7) for j in range(2)];_corona(c,560,560)
    R(c,660,850,70,110,"F6BE3B",7,10);R(c,640,884,110,24,"DDE6EA",6,8);oval(c,695,1000,20,20);fillo(c,hx("F6BE3B"),6)
    R(c,-120,520,360,24,"7A4B2E",7)
    for x,k in((-60,"C8402F"),(60,"F6BE3B"),(180,"3E6FB0")):linea(c,[(x,544),(x,580)],7);path(c,[(x-34,580),(x+34,580),(x+56,840),(x-56,840)]);fillo(c,hx(k),8,(-12,0))
    cuadro(c,870,420,190,240,"F2C46D");planta(c,1010,1300,1);_luces(c,-310,1390,150,110,20);R(c,330,1230,460,60,"B8507E",8,14)
def fachada(c,f,abierta=False):  # la misma puerta desde la banqueta, de noche
    if f:_cielo_noche(c,-310,1700);return
    R(c,-330,330,1740,900,"C9705A",9);R(c,-350,290,1780,60,"F1E6D2",9);R(c,-330,1060,1740,160,"8E4A3A",7);_luces(c,-310,560,370,80,12);_luces(c,560,1390,370,80,12)
    for i in range(9):x,y=-280+(i*317)%1640,520+(i*151)%480;R(c,x,y,84,30,"B8614C",0,5)
    R(c,40,600,340,300,"F1E6D2",9);grad(c,62,622,296,256,"FFE9A8","F6A94B");path(c,[(62,622),(150,622),(130,740,90,800,62,840)]);fillo(c,hx("E8697A"),6);path(c,[(358,622),(270,622),(290,740,330,800,358,840)]);fillo(c,hx("E8697A"),6);linea(c,[(210,622),(210,878)],8);c.rectangle(62,622,296,256);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
    R(c,618,420,424,800,"F1E6D2",9)
    if abierta:
        grad(c,650,452,360,770,"FFE9A8","F0B070");c.rectangle(650,452,360,770);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();cuadro(c,690,560,110,140,"8FC1B5");path(c,[(1010,452),(1120,490),(1120,1262),(1010,1222)]);fillo(c,hx("2F6E63"),9);oval(c,1096,880,12,14);fillo(c,hx("F6BE3B"),5)
    else:
        R(c,650,452,360,770,"2F6E63",9);[R(c,688,490+j*380,284,310,"285D54",7) for j in range(2)];_corona(c,830,620);oval(c,972,880,16,16);fillo(c,hx("F6BE3B"),6)
    R(c,560,570,46,60,"FFFDF7",6,6);T(c,583,614,"9",36,"1B1622")
    R(c,-330,1218,1740,170,"9C97A8",7);[linea(c,[(-250+i*260,1222),(-290+i*280,1384)],4,hx("77718A")) for i in range(7)];R(c,-330,1384,1740,40,"F6BE3B",7);grad(c,-330,1422,1740,720,"4A4560","2A2740")
    if abierta:path(c,[(650,1222),(1010,1222),(1090,1384),(520,1384)]);c.set_source_rgba(*hx("FFE09A"),.5);c.fill()
def fachada_abierta(c,f):fachada(c,f,True)
def fonda(c,f):  # cocina de fonda
    if not f:return
    cuarto(c,"F0A24A","F8CE86","9A6A5A",zoc="2E8C86",tablas=False)
    for i in range(24):
        for j in range(5):R(c,-310+i*72,810+j*72,72,72,"FFFDF7" if (i+j)%2 else "5FA8B8",3)
    R(c,90,250,560,230,"234A3E",10,10);T(c,370,325,"COMIDA CORRIDA",54,"F6BE3B")
    for i,s_ in enumerate(("SOPA DE FIDEO","MOLE CON ARROZ","AGUA DE JAMAICA")):T(c,370,372+i*42,s_,32,"F4EBDD")
    linea(c,[(-310,560),(1390,560)],16);linea(c,[(-310,560),(1390,560)],7,hx("8A8F9C"))
    for i,x in enumerate((-230,-90,50,190,760,900,1040,1180)):
        linea(c,[(x,560),(x,600)],7)
        if i%2:oval(c,x,664,54,54);fillo(c,hx("3A3448"),8,(-10,-8));linea(c,[(x,606),(x,560)],12)
        else:R(c,x-46,606,92,96,"C8743C",8,18);R(c,x-54,598,108,18,"A8572C",6,6)
    R(c,740,180,480,34,"7A4B2E",7)
    for i in range(6):R(c,765+i*76,110,56,70,("C8402F","F6BE3B","3E8E5A")[i%3],6,10);R(c,770+i*76,96,46,18,"FFFDF7",5)
    linea(c,[(-310,40),(300,80,800,80,1390,40)],6)
    for i in range(12):x=-250+i*142;path(c,[(x-54,58),(x+54,58),(x+54,130)]+[(x+54-18*k,130+(16 if k%2 else 0)) for k in range(1,6)]+[(x-54,130)]);fillo(c,hx(("E8509A","F6BE3B","2E8C86","E2502C")[i%4]),5);oval(c,x,96,14,14);c.set_source_rgba(1,1,1,.8);c.fill()
def estufa(c):  # va al frente: la estufa con ollas
    R(c,-80,1080,1240,44,"C9CDD3",9,8);R(c,-60,1122,1200,300,"8A95A4",9);[(R(c,-20+i*300,1180,240,170,"5A6474",7,10),oval(c,100+i*300,1150,13,13),fillo(c,hx("E2502C"),4)) for i in range(4)]
    for x,w,h,k in((170,250,130,"C8402F"),(860,220,170,"3E6FB0")):
        for a,b,r in((-50,-40,30),(10,-80,38),(50,-30,26),(-20,-130,24)):oval(c,x+a,1070-h+b,r*1.3,r);c.set_source_rgba(1,1,1,.4);c.fill()
        R(c,x-w/2,1078-h,w,h,k,9,22);R(c,x-w/2-12,1066-h,w+24,26,"F4EBDD",7,10)
        for q in(-1,1):oval(c,x+q*(w/2+14),1078-h*.6,20,14);c.set_source_rgb(*INK);c.set_line_width(12);c.stroke()
def muelle(c,f):  # el puerto con el crucero
    if f:
        grad(c,-310,-190,1700,1400,"F08A6A","FCE0B0");oval(c,230,420,95,95);c.set_source_rgb(*hx("FFF1C4"));c.fill()
        for x,y in((-120,180),(520,60)):
            for q,r in((-70,40),(0,58),(74,44)):oval(c,x+q,y,r*1.4,r*.6);c.set_source_rgba(1,1,1,.7);c.fill()
        return
    grad(c,-310,960,1700,300,"2A7FA6","5CB6CB")
    path(c,[(250,760),(1420,760),(1420,1100),(420,1100),(330,1040,280,900,250,760)]);fillo(c,hx("FFFDF7"),11,(-14,-26));path(c,[(352,1010),(1420,1010),(1420,1104),(420,1104),(390,1080,366,1044,352,1010)]);fillo(c,hx("2E4A7A"),8)
    for j,(x,w) in enumerate(((430,1000),(500,930),(590,840))):
        R(c,x,650-j*110,w,112,"F4F1EA",9,14)
        for i in range(8):R(c,x+34+i*110,682-j*110,70,50,"FFE09A" if (i+j)%3 else "7FB8CE",6,8)
    for x in(780,1010):path(c,[(x,428),(x+20,250),(x+130,250),(x+130,428)]);fillo(c,hx("E2502C"),9,(-12,0));R(c,x+12,290,118,30,"FFFDF7",6)
    for i in range(9):oval(c,420+i*110,860,30,30);fillo(c,hx("7FB8CE"),8)
    for j in range(3):linea(c,[(-310,1020+j*60)]+[(-310+i*140+45,1000+j*60,-310+i*140+95,1040+j*60,-310+(i+1)*140,1020+j*60) for i in range(5)],6,(1,1,1))
    R(c,-330,1200,1740,36,"B98350",8);grad(c,-330,1236,1740,900,"A8743E","5E3A28");[linea(c,[(-330,1330+i*110),(1410,1330+i*110)],6,hx("5E3622")) for i in range(8)]
    for x in(-120,1180):R(c,x-40,1120,80,130,"3A2C3E",8,14);R(c,x-56,1106,112,34,"5A5468",8,14)
def mesa_uvas(c):  # cena de Ano Nuevo
    path(c,[(20,1090),(1060,1090),(1130,1210),(-50,1210)]);fillo(c,hx("FFFDF7"),9);R(c,-50,1206,1180,190,"C8402F",9)
    for i in range(12):path(c,[(-50+i*98.3,1396),(-50+(i+1)*98.3,1396),(-50+(i+.5)*98.3,1430)]);fillo(c,hx("F6BE3B"),7)
    oval(c,540,1158,130,34);fillo(c,hx("3E6FB0"),8)
    for i in range(16):oval(c,440+(i%6)*40+(i//6)*20,1140-(i//6)*30,24,24);fillo(c,hx("8CBF4A" if i%3 else "6FA53A"),6,(-6,-5))
    for x in(170,910):oval(c,x,1160,88,24);fillo(c,(1,1,1),7);oval(c,x,1148,56,22);fillo(c,hx("A8572C"),6)
    for x in(330,750):R(c,x-14,1050,28,100,"F6BE3B",7);oval(c,x,1024,10,20);c.set_source_rgb(*hx("FFB02E"));c.fill()
def m_maleta(c):c.translate(0,-300);objeto(c,"maleta",0,0,0)
def m_cama_maleta(c):  # cama de lado con la maleta abierta encima
    R(c,300,-520,46,520,"7A4B2E",9,10);R(c,-350,-300,40,300,"7A4B2E",9,10);R(c,-320,-170,630,90,"8A5232",9);R(c,-316,-260,620,100,"F6BE3B",9,24)
    path(c,[(-190,-330),(-210,-560),(150,-560),(170,-330)]);fillo(c,hx("2E8C86"),10,(-14,-10));path(c,[(-160,-350),(-176,-530),(120,-530),(138,-350)]);fillo(c,hx("F1D9B0"),6)
    for x,y,w,k in((-170,-384,150,"3E6FB0"),(-20,-378,160,"FFFDF7"),(-150,-420,130,"E2502C"),(0,-412,130,"8468B4")):R(c,x,y,w,50,k,7,16)
    R(c,-200,-345,380,95,"2E8C86",10,12)
    for q in(-120,100):R(c,q-13,-345,26,95,"7A4B2E",6)
def m_silla_sol(c,k="C98238"):  # silla de madera con un sol calado: la marca del carpintero de ep10
    for q in(-1,1):linea(c,[(q*84,-540),(q*92,-6)],32);linea(c,[(q*84,-540),(q*92,-8)],17,osc(hx(k),.12))
    R(c,-100,-566,200,186,k,8,26);oval(c,0,-474,40,40);fillo(c,hx("5E3622"),6)
    for i in range(8):a=i*PI/4;linea(c,[(math.cos(a)*52,-474+math.sin(a)*52),(math.cos(a)*70,-474+math.sin(a)*70)],9,hx("5E3622"))
    linea(c,[(-88,-110),(88,-110)],24);linea(c,[(-88,-110),(88,-110)],11,osc(hx(k),.2));R(c,-116,-234,232,40,k,8,12)
def _foquitos(c):_luces(c,-310,540,120,90,11);_luces(c,540,1390,120,90,11)
def taqueria(c,f,fiesta=False):  # puesto de tacos en la banqueta
    if f:
        grad(c,-310,-190,1700,1500,"1E2A5A","B8507E");rr=random.Random(9)
        for i in range(34):oval(c,-310+rr.random()*1700,-190+rr.random()*480,3,3);c.set_source_rgba(1,1,1,.8);c.fill()
        for i in range(9):
            h=420+rr.random()*420;x=-310+i*195;c.rectangle(x,1230-h,182,h);c.set_source_rgb(*hx("2C2452" if i%2 else "3A2B62"));c.fill()
            for k in range(12):c.rectangle(x+24+(k%3)*50,1262-h+(k//3)*84,30,42);c.set_source_rgba(*hx("FFD36B"),rr.choice([.1,.1,.8]));c.fill()
        return
    for x in(70,1010):linea(c,[(x,1200),(x,330)],30);linea(c,[(x,1200),(x,330)],15,hx("DDE6EA"))
    R(c,84,560,912,450,"2E8C86",9);R(c,300,600,470,250,"1B3E3B",9,10);T(c,535,664,"TACOS LETY",62,"F6BE3B")
    for i,s_ in enumerate(("PASTOR  $14","SUADERO  $14","AGUA  $20")):T(c,535,716+i*46,s_,36,"F4EBDD")
    linea(c,[(185,560),(185,970)],20);linea(c,[(185,560),(185,970)],9,hx("DDE6EA"));path(c,[(118,640),(252,640),(238,760,214,860,206,930),(164,930),(156,860,132,760,118,640)]);fillo(c,hx("C8502F"),9,(-20,0));[linea(c,[(126+i*5,676+i*46),(160,690+i*46,210,690+i*46,244-i*5,672+i*46)],6,hx("8E2F1B")) for i in range(5)];oval(c,185,618,42,28);fillo(c,hx("F6BE3B"),8);[linea(c,[(185,596),(185+q*18,562)],9,hx("3E8E5A")) for q in(-1,0,1)]
    for i in range(3):R(c,820,640+i*104,140,18,"7A4B2E",5);[R(c,830+j*44,592+i*104,34,48,("E2502C","F6BE3B","3E8E5A")[(i+j)%3],5,7) for j in range(3)]
    R(c,50,980,980,50,"DDE6EA",9,8);R(c,70,1030,940,210,"E2502C",9)
    for i in range(7):R(c,92+i*130,1050,66,170,"C8402F",0,8)
    for i in range(10):path(c,[(20+i*104,330),(124+i*104,330),(124+i*104,440),(108+i*104,490,36+i*104,490,20+i*104,440)]);fillo(c,hx("E2502C" if i%2 else "FFFDF7"),8)
    path(c,[(70,240),(1010,240),(1062,336),(18,336)]);fillo(c,hx("F6BE3B"),9)
    _foquitos(c)
    R(c,-330,1214,1740,170,"8F7F9E",7);[linea(c,[(-250+i*260,1218),(-290+i*280,1380)],4,hx("6B5A7E")) for i in range(7)];R(c,-330,1380,1740,40,"F6BE3B",7);grad(c,-330,1418,1740,720,"3D3560","211C38")
    if fiesta:
        for i,l in enumerate("FELIZ CUMPLE"):
            if l!=" ":x=150+i*71;y=505+(1-((i-5.5)/5.5)**2)*36;path(c,[(x-33,y-42),(x+33,y-42),(x+33,y+36),(x,y+58),(x-33,y+36)]);fillo(c,hx(("E8509A","3E6FB0","3E8E5A","8468B4")[i%4]),6);T(c,x,y+20,l,52,"FFFDF7")
        for x,y,k in((-30,560,"E8509A"),(-120,690,"F6BE3B"),(30,720,"6FC8F0"),(1100,560,"3E8E5A"),(1190,700,"E2502C"),(1060,730,"F6BE3B")):linea(c,[(x,y+70),(x+10,y+200,x-14,y+300,(20 if x<300 else 1060),1180)],4);oval(c,x,y,58,70);fillo(c,hx(k),8,(-12,-10));oval(c,x-20,y-28,10,15);c.set_source_rgba(1,1,1,.7);c.fill()
def taqueria_fiesta(c,f):taqueria(c,f,True)
def barra_tacos(c):  # va al frente: barra con platos y salsas
    R(c,-90,1096,1260,54,"DDE6EA",9,8);R(c,-70,1150,1220,300,"E2502C",9);[R(c,-40+i*150,1176,76,250,"C8402F",0,8) for i in range(8)]
    for x in(290,790):
        oval(c,x,1094,112,26);fillo(c,hx("F6BE3B"),7)
        for q in(-50,0,50):path(c,[(x+q-44,1088),(x+q-40,1040,x+q+40,1040,x+q+44,1088)]);fillo(c,hx("F2D9A0"),6);[(oval(c,x+q-20+j*20,1054-(j%2)*6,11,9),fillo(c,hx(("C8502F","3E8E5A","FFFDF7")[j]),3)) for j in range(3)]
    for x,k in((500,"E2502C"),(580,"3E8E5A")):path(c,[(x-34,1052),(x+34,1052),(x+24,1100),(x-24,1100)]);fillo(c,hx("3A3448"),7);oval(c,x,1052,34,11);fillo(c,hx(k),6)
def taller(c,f):  # taller de carpinteria
    if not f:return
    cuarto(c,"5F8A6B","A9C49A","B98A58");R(c,-270,300,470,420,"D9B47A",9,8);[(oval(c,-240+i*46,330+j*52,4,4),c.set_source_rgb(*hx("A8743E")),c.fill()) for i in range(10) for j in range(8)]
    path(c,[(-230,400),(20,372),(24,420),(-230,470)]);fillo(c,hx("DDE6EA"),7);path(c,[(12,350),(100,356),(96,440),(16,434)]);fillo(c,hx("E2502C"),7)
    linea(c,[(-170,690),(-170,540)],24);linea(c,[(-170,690),(-170,540)],11,hx("C98238"));R(c,-216,510,92,42,"8A8F9C",7,6)
    linea(c,[(-40,540),(-40,690)],26);linea(c,[(-40,540),(-40,610)],13,hx("F6BE3B"));linea(c,[(-40,610),(-40,690)],11,hx("DDE6EA"))
    path(c,[(50,520),(150,520),(150,560),(90,560),(90,690),(50,690)]);fillo(c,hx("3E6FB0"),7)
    ventana(c,280,300,320,360,False);R(c,690,290,400,150,"7A4B2E",9,12);T(c,890,352,"SILLAS",54,"F6BE3B");T(c,890,412,"BETO",54,"FFFDF7")
    for i,(x,h,k) in enumerate(((1130,760,"C98238"),(1180,840,"A8743E"),(1236,700,"E0A860"),(1290,800,"B98350"))):path(c,[(x,1200-h),(x+44,1200-h),(x+74,1250),(x+26,1250)]);fillo(c,hx(k),8,(-8,0))
    R(c,-290,900,520,44,"C98238",9,6);R(c,-262,944,40,300,"A8743E",8);R(c,160,944,40,300,"A8743E",8);R(c,-222,1090,382,30,"A8743E",7);R(c,-130,848,110,52,"E2A33A",8,8);R(c,20,870,170,30,"E0A860",7)
    for i in range(26):x,y=-280+(i*233)%1640,1400+(i*71)%300;c.new_path();c.arc(x,y,13,i,i+4.4);c.set_source_rgb(*hx("F2D9A0"));c.set_line_width(7);c.stroke()
def depto(c,f):  # departamento casi vacio con la puerta del cuarto cerrada
    if not f:return
    cuarto(c,"8C96B8","C6CBDD","7A6A78");linea(c,[(330,-190),(330,150)],7);R(c,312,140,36,40,"3A2C3E",5);oval(c,330,204,32,36);fillo(c,hx("FFE9A8"),7)
    ventana(c,-190,330,290,380,False);path(c,[(200,420),(218,470),(196,520),(222,590)]);c.set_source_rgba(.1,.1,.2,.35);c.set_line_width(6);c.stroke()
    R(c,700,410,420,790,"F1E6D2",9);R(c,732,442,356,758,"A8502F",9);[R(c,770,486+j*370,280,310,"8E4026",7) for j in range(2)];oval(c,766,850,17,17);fillo(c,hx("F6BE3B"),6)
    R(c,-230,1080,190,150,"C98238",8);[linea(c,[(-226,1118+i*38),(-44,1118+i*38)],5) for i in range(3)];R(c,-190,1020,70,60,"F4EBDD",7,8);R(c,-110,1050,46,30,"E2502C",6,6)
def cuarto_sillas(c,f):  # el cuarto lleno de sillas hasta el techo
    if not f:return
    cuarto(c,"4A3F78","8A6FA0","6A4A5A");rr=random.Random(6)
    for j,(y,k,n) in enumerate(((300,.62,10),(590,.66,9),(890,.72,9),(1215,.8,8))):
        for i in range(n):
            x=-270+i*(1620/(n-1))+(j%2)*40;c.save();c.translate(x,y+60);c.rotate(rr.uniform(-.09,.09));c.scale(k*(-1 if i%2 else 1),k);m_silla_sol(c,("A8682C","B97636","98602C")[(i+j)%3]);c.restore()
    g=C.LinearGradient(0,-190,0,1250);g.add_color_stop_rgba(0,.12,.06,.28,.72);g.add_color_stop_rgba(1,.12,.06,.28,.3);c.rectangle(-310,-190,1700,1480);c.set_source(g);c.fill()
def _sillon(c,col,viejo=False,rx=False):  # sillon individual de ep11, de frente; origen en el piso al centro
    k=hx(col)
    for q in(-1,1):R(c,q*150-18,-46,36,46,"4A2C1E",8)
    espalda=[(-165,-120),(-186,-420),(-190,-610,-110,-640,0,-640),(110,-640,190,-610,186,-420),(165,-120)]
    path(c,espalda);fillo(c,k,10,(-20,-10))
    if not rx:
        c.save();path(c,espalda);c.clip()
        if viejo:
            for i in range(-4,5):c.rectangle(i*48-8,-660,16,560);c.set_source_rgba(*hx("7A3B1E"),.5);c.fill()
            for j in range(9):c.rectangle(-200,-640+j*62,400,7);c.set_source_rgba(*hx("FFF1C4"),.5);c.fill()
        else:
            for i in range(4):
                for j in range(3):oval(c,-108+i*72,-560+j*80,9,9);c.set_source_rgba(0,0,0,.35);c.fill()
        c.restore()
        R(c,-140,-262,280,84,osc(k,.06),9,26);R(c,-196,-182,392,142,osc(k,.14),9,18)
        for q in(-1,1):R(c,q*188-46,-356,92,312,k,9,40);oval(c,q*188,-312,26,26);fillo(c,osc(k,.25),6)
        if viejo:
            for x,y,w,h,cc,g in((-98,-570,86,70,"3E6FB0",-.12),(44,-470,76,80,"C8402F",.1),(28,-250,80,58,"3E8E5A",-.05),(-226,-240,62,70,"E8697A",.08),(-120,-142,90,66,"F4EBDD",.06)):
                c.save();c.translate(x+w/2,y+h/2);c.rotate(g);R(c,-w/2,-h/2,w,h,cc,5,6);c.set_dash([9,7]);c.rectangle(-w/2+8,-h/2+8,w-16,h-16);c.set_source_rgb(1,1,1);c.set_line_width(4);c.stroke();c.set_dash([]);c.restore()
            linea(c,[(112,-262),(120,-300),(98,-312),(126,-330),(104,-346),(124,-362)],11);linea(c,[(112,-262),(120,-300),(98,-312),(126,-330),(104,-346),(124,-362)],5,hx("DDE6EA"))
    else:  # radiografia: los billetes escondidos
        for q in(-1,1):R(c,q*188-46,-356,92,312,k,9,40)
        R(c,-196,-182,392,142,k,9,18)
        for j in range(6):
            for i in range(3):
                x,y=-138+i*94+(j%2)*10,-580+j*80;R(c,x,y,84,54,"7DDB8A",6,6);R(c,x+32,y,20,54,"FFF6DC",3);oval(c,x+16,y+27,8,10);c.set_source_rgb(*hx("2F7349"));c.fill();oval(c,x+68,y+27,8,10);c.set_source_rgb(*hx("2F7349"));c.fill()
def m_sillon_papa(c):_sillon(c,"D9932F",True)
def m_sillon_rx(c):_sillon(c,"22305E",rx=True)
def m_sillon_tapizado(c):
    _sillon(c,"D8307A");c.save();c.translate(0,-690);c.rotate(-.06);R(c,-120,-50,240,92,"F6BE3B",8,10);T(c,0,16,"$2,500",58,"1B1622");c.restore()
def m_cubeta(c):  # cubeta volteada que sirve de asiento
    c.scale(1.55,1)
    path(c,[(-78,-218),(78,-218),(104,0),(-104,0)]);fillo(c,hx("3E8FC4"),9,(-18,0));oval(c,0,-218,78,17);fillo(c,hx("6DB6DE"),8);R(c,-108,-22,216,24,"2F6F9C",7,8)
def sala_papa(c,f,vacia=False):  # la sala del papa de ep11: tele vieja, calendario y el lugar del sillon (x=740)
    if not f:return
    cuarto(c,"7FA58C","B9CFAE","9A6244",zoc="6B3E26")
    for i in range(-5,24):c.rectangle(-310+i*84,-190,34,1355);c.set_source_rgba(1,1,1,.11);c.fill()
    if vacia:
        R(c,560,560,360,605,"DCE8CF",0,40)
        path(c,[(545,1290),(935,1290),(975,1372),(505,1372)]);c.set_source_rgba(1,.9,.7,.3);c.fill()
        for x,y in((560,1296),(915,1296),(530,1360),(950,1360)):oval(c,x,y,17,8);c.set_source_rgba(0,0,0,.45);c.fill()
    R(c,-240,880,420,300,"7A4B2E",9,8);[R(c,-216+i*200,960,172,190,"5E3622",6,6) for i in range(2)]
    R(c,-210,590,360,290,"5E3622",10,24);R(c,-184,616,240,220,"1B1622",7,30);grad(c,-166,632,204,188,"8FE3F2","3E6FB0");path(c,[(-166,820),(-110,740),(-60,790),(0,720),(38,820)]);c.set_source_rgb(*hx("3E8E5A"));c.fill()
    for j in range(2):oval(c,102,660+j*70,20,20);fillo(c,hx("F6BE3B"),6)
    linea(c,[(-30,590),(-110,450)],7);linea(c,[(-30,590),(50,440)],7)
    R(c,250,380,250,320,"FFFDF7",8,6);R(c,250,380,250,72,"C8402F",8,6);T(c,375,434,"DÍA 1",50,"FFFDF7")
    for i in range(20):
        x,y=282+(i%5)*46,492+(i//5)*52;R(c,x-15,y-15,30,30,"E5DCC8",0,4)
    oval(c,282,492,27,25);c.set_source_rgb(*hx("E2502C"));c.set_line_width(8);c.stroke();T(c,375,682,"RENTA",34,"C8402F")
    cuadro(c,620,300,230,170,"F2C46D");ventana(c,1010,330,260,360,False);planta(c,1120,1300,1)
    for q in(-1,1):path(c,[(1140+q*160,300),(1140,300),(1140+q*8,520,1140+q*14,640,1140+q*10,780),(1140+q*160,780)]);fillo(c,hx("D9622B"),8)
def sala_papa_vacia(c,f):sala_papa(c,f,True)
def tianguis(c,f):  # puesto de muebles usados en la calle
    if f:
        grad(c,-310,-190,1700,1400,"5FBFE8","FCEBC8")
        for x,y in((-60,60),(900,-20)):
            for q,r in((-70,40),(0,58),(74,44)):oval(c,x+q,y,r*1.4,r*.6);c.set_source_rgba(1,1,1,.9);c.fill()
        for i,(h,k) in enumerate(((620,"E8A27A"),(760,"8FC1B5"),(560,"F2C46D"),(700,"C98AA8"),(640,"9FB4DE"),(780,"E8A27A"))):
            x=-310+i*290;R(c,x,1230-h,280,h,k,7);[R(c,x+40+(j%2)*120,1280-h+(j//2)*120,70,76,"5A6F94",5) for j in range(4)]
        return
    grad(c,-330,1214,1740,920,"8A8397","4A4458");R(c,-330,1206,1740,20,"6B6578",6)
    for i in range(22):x,y=-280+(i*233)%1640,1400+(i*71)%320;oval(c,x,y,12,5);c.set_source_rgba(0,0,0,.2);c.fill()
    # fondo del puesto: ropero, espejo, lampara, sillas apiladas
    R(c,-180,620,320,590,"8A5232",9,10);[R(c,-156+i*142,650,130,520,"A8683E",7,6) for i in range(2)];[oval(c,-40+i*36,920,9,9) or fillo(c,hx("F6BE3B"),4) for i in range(2)]
    R(c,-150,540,120,80,"C98238",7,6);R(c,0,500,110,120,"E8697A",7,12)
    oval(c,300,760,110,170);fillo(c,hx("F6BE3B"),9);oval(c,300,760,84,142);fillo(c,hx("CFEAF2"),7);linea(c,[(262,700),(322,640)],12,(1,1,1));linea(c,[(264,780),(348,690)],10,(1,1,1));R(c,210,930,180,280,"7A4B2E",9,8);[R(c,230,960+i*80,140,60,"5E3622",6,6) for i in range(3)]
    lampara(c,1000,1215)
    for j in range(3):c.save();c.translate(1190,1215-j*150);c.scale(.8,.8);m_silla(c);c.restore()
    R(c,460,500,420,210,"FFF1C4",9,8);T(c,670,576,"MUEBLES",66,"C8402F");T(c,670,636,"USADOS",52,"1B1622");T(c,670,684,"COMPRO Y VENDO",32,"2E4A7A")
    for x in(-250,1330,430):linea(c,[(x,1215),(x,300)],26);linea(c,[(x,1215),(x,300)],12,hx("DDE6EA"))
    for x0,x1,k in((-340,430,"E8308A"),(430,1400,"3E8FD0")):  # lonas
        path(c,[(x0,250),(x0+(x1-x0)*.5,330,x0+(x1-x0)*.5,330,x1,250),(x1+10,430),(x0+(x1-x0)*.5,500,x0+(x1-x0)*.5,500,x0-10,430)]);fillo(c,hx(k),10,(0,-34))
        for q in(.25,.5,.75):linea(c,[(x0+(x1-x0)*q,300),(x0+(x1-x0)*q,470)],5,osc(hx(k),.25))
def azotea(c,f):  # azotea con tinaco y tendedero al atardecer
    if f:
        grad(c,-310,-190,1700,1400,"5B3A7E","FF9E6A");oval(c,760,760,120,120);c.set_source_rgb(*hx("FFE3A0"));c.fill();rr=random.Random(21)
        for i in range(13):
            h=220+rr.random()*330;x=-310+i*132;c.rectangle(x,1130-h,124,h);c.set_source_rgb(*hx("4A3168" if i%2 else "5E3A74"));c.fill()
            for k in range(8):c.rectangle(x+20+(k%2)*48,1160-h+(k//2)*62,28,34);c.set_source_rgba(*hx("FFD36B"),rr.choice([.1,.8]));c.fill()
        return
    R(c,-330,1010,1740,210,"C9705A",9);R(c,-340,980,1760,44,"F1E6D2",8);[linea(c,[(-250+i*170,1030),(-250+i*170,1212)],4,hx("A8553F")) for i in range(10)]
    grad(c,-330,1214,1740,920,"B5543C","6E2F2E");[linea(c,[(-330,1330+i*130),(1410,1330+i*130)],5,hx("8E3F32")) for i in range(6)]
    R(c,-250,960,330,250,"9C97A8",9);path(c,[(-225,960),(-235,640),(-210,590,-160,575,-85,575),(-10,575,40,590,65,640),(55,960)]);fillo(c,hx("2C2A36"),10,(-24,0));R(c,-130,540,90,40,"2C2A36",8,8);[linea(c,[(-228,690+i*80),(58,690+i*80)],6,hx("4A4758")) for i in range(3)];T(c,-85,800,"AGUA",52,"8FD8F5")
    for x in(210,1230):linea(c,[(x,1215),(x,470)],26);linea(c,[(x,1215),(x,470)],12,hx("8A8F9C"));linea(c,[(x-50,490),(x+50,490)],12)
    linea(c,[(210,490),(500,560,940,560,1230,490)],6)
    for x,w,h,k in((300,120,190,"F4EBDD"),(800,150,210,"3E8FC4"),(980,110,170,"F6BE3B"),(1110,90,150,"E8697A")):
        y=520 if x<400 or x>1050 else 536;path(c,[(x,y),(x+w,y),(x+w+8,y+h),(x+w*.5,y+h-16,x+w*.4,y+h+16,x-6,y+h)]);fillo(c,hx(k),8,(-14,0));[linea(c,[(x+q,y-12),(x+q,y+14)],9,hx("C98238")) for q in(14,w-14)]
MUEBLES=dict(sillon_papa=m_sillon_papa,sillon_rx=m_sillon_rx,sillon_tapizado=m_sillon_tapizado,cubeta=m_cubeta,silla_sol=m_silla_sol,maleta=m_maleta,cama_maleta=m_cama_maleta,silla=m_silla,maquina=m_maquina,mesa_costura=m_mesa_costura,maq_vitrina=m_maq_vitrina,maq_regalo=m_maq_regalo,catre=m_catre,moto=m_moto,coche=m_coche,interior=m_interior,urna=m_urna,lapida=m_lapida,pastel=m_pastel,mesa_boda=m_mesa_boda,sillon=m_sillon,banca=m_banca,mesa_vet=m_mesa_vet,cartel=m_cartel)
SETS=dict(sala_papa=sala_papa,sala_papa_vacia=sala_papa_vacia,tianguis=tianguis,azotea=azotea,taqueria=taqueria,taqueria_fiesta=taqueria_fiesta,taller=taller,depto=depto,cuarto_sillas=cuarto_sillas,recamara_dia=recamara_dia,puerta_corte=puerta_corte,recibidor=recibidor,fachada=fachada,fachada_abierta=fachada_abierta,fonda=fonda,muelle=muelle,aula=aula,aula_examen=aula_examen,pasillo_escuela=pasillo_escuela,abarrotes=abarrotes,empeno=empeno,empeno_calle=empeno_calle,costura=costura,bodega=bodega,bodega_posada=bodega_posada,estacionamiento=estacionamiento,pasteleria=pasteleria,jardin_boda=jardin_boda,panteon=panteon,parque=parque,calle=calle,veterinaria=veterinaria,notaria=notaria,consultorio=consultorio,cuarto_abuelo=cuarto_abuelo,casa=casa,velorio=velorio,rayos=rayos,sala=sala,sala_tele=sala_tele,comedor=comedor,recamara=recamara,pasillo=pasillo,edificio=edificio,salon=salon,oficina=oficina,playa=playa,cafe=cafe,foco=foco)
FRENTE=dict(barra_tacos=barra_tacos,estufa=estufa,mesa_uvas=mesa_uvas,pupitre=pupitre,pupitres=pupitres,mesa_libros=mesa_libros,barra=barra,ventanilla=ventanilla,cobija=cobija,coche=coche,mostrador=mostrador,mesa_notario=mesa_notario,mesa=mesa,escritorio=escritorio)
# luz: color que multiplica, focos de luz (x,y,radio,color,fuerza)
LUZ=dict(dia=("FFF6E4",[]),tarde=("FFD2A6",[(1000,200,900,"FFB05A",.2)]),noche=("CDC9EA",[(1010,640,560,"FFC36B",.26)]),frio=("AFC0E2",[]),drama=("DFB4BC",[(540,700,620,"FFD9A0",.14)]),pantalla=("98A2DC",[(790,890,460,"8FE3F2",.34)]),neutra=("FFFFFF",[]))
