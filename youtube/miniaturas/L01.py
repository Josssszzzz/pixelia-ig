import sys,json;sys.path.insert(0,"/home/claude/pixelia-ig/youtube")
import motor as m,runpy
from sets import *
EP=runpy.run_path("/home/claude/pixelia-ig/youtube/largos/L01.py")["EP"];m.formato(EP)
S=C.ImageSurface(C.FORMAT_RGB24,1920,1080);c=C.Context(S)
c.save();c.scale(1.25,1.25);c.translate(310,-330);c.translate(0,0);SETS["rayos"](c,1);c.restore()
P=EP["personajes"]
def per(i,x,y,k,pose,emo,f=1,obj=None,lag=False,boca=0):
    c.save();c.translate(x,y);c.scale(k,k);dibuja(c,P[i],objetivo(dict(pose=pose,emo=emo)),1.0,boca,f,0,(.5*1,.1),obj,False,lag);c.restore()
per("norma",330,1840,1.85,"senalar","enojo",1,None,False,.9)
per("yo",1590,1890,1.85,"cabeza","miedo",-1)
c.save();c.translate(960,560);c.scale(.62,.62);c.translate(-540,-820)
c.restore()
import random
for k in range(38):
    r=random.Random(k);a=r.uniform(0,6.28);d=r.uniform(150,420);oval(c,1500+math.cos(a)*d,470+math.sin(a)*d*.7,r.uniform(8,24),r.uniform(12,34));c.set_source_rgb(*hx("8FD8F5"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
m.texto(c,960,190,"ME DEJÓ SU CASA",150,(1,1,1),borde=44);c.save();c.translate(960,930);c.rotate(-.03);R(c,-690,-125,1380,215,"FFD23F",12,24);m.texto(c,0,38,"¿SE LA ROBÉ?",168,INK);c.restore()
S.write_to_png("/tmp/L01/m.png")
from PIL import Image;Image.open("/tmp/L01/m.png").convert("RGB").resize((1280,720),Image.LANCZOS).save("/tmp/L01/L01-miniatura.jpg",quality=92)
