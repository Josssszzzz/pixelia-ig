"""Motor de Shorts de "¿Quién tuvo la culpa?".  Uso: python3 motor.py episodios/epNN.py [hoja|audio|todo]
El episodio define EP (ver GUIA.md)."""
import sys,os,re,json,math,wave,subprocess,runpy,urllib.request
import numpy as np
from multiprocessing import Pool
from sets import *
W,H,FPS,SR=1080,1920,30,24000;HZ=False
def formato(EP):
    """EP["formato"]="largo" -> 1920x1080; si no, vertical"""
    global W,H,HZ;HZ=EP.get("formato")=="largo";W,H=(1920,1080) if HZ else (1080,1920)
AQ=os.path.dirname(os.path.abspath(__file__));MOD=os.environ.get("MODELOS",os.path.expanduser("~/modelos_voz"))
AM,CR=hx("FFD23F"),(1,1,1)
VOCES=dict(narrador=("em_alex",.95,1.1),hombre=("em_santa",1.0,1.08),grave=("em_santa",.88,1.05),joven=("em_alex",1.1,1.1),mujer=("ef_dora",1.0,1.08),anciano=("em_santa",.83,.93),tia=("ef_dora",.95,1.12),senora=("ef_dora",.9,1.0),chica=("ef_dora",1.09,1.12))
def modelos():
    os.makedirs(MOD,exist_ok=True)
    for f in("kokoro-v1.0.onnx","voices-v1.0.bin"):
        p=f"{MOD}/{f}"
        if not os.path.exists(p):
            urllib.request.urlretrieve(f"https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{f}",p+".tmp");os.rename(p+".tmp",p)
    d=os.path.expanduser("~/.fonts");os.makedirs(d,exist_ok=True)
    if not os.path.exists(d+"/ArchivoBlack.ttf"):subprocess.run(["cp",AQ+"/ArchivoBlack.ttf",d]);subprocess.run(["fc-cache","-f"])
def valida(EP):
    """revisa el guion antes de gastar tiempo en voz o render"""
    mal=[];P=EP["personajes"]
    for i,E in enumerate(EP["escenas"]):
        n=len(E["lineas"]);ids=[a["id"] for a in E.get("actores",[])]
        def m(x,d):
            if isinstance(x,tuple) and not(len(x)==2 and 0<=x[0]<n):mal.append(f"escena {i}: marca {x} no existe en {d} ({n} lineas)")
        for q in E.get("planos",[]):m(q[0],"planos")
        for q in E.get("camara",[]):m(q[0],"camara")
        for q in E.get("acciones",[]):
            m(q[0],"acciones")
            if q[1] not in ids:mal.append(f"escena {i}: accion de {q[1]}, que no esta en actores")
        for q in E.get("insertos",[]):m(q["de"],q["tipo"]);m(q.get("a","fin"),q["tipo"])
        for q in E.get("sonidos",[]):m(q[1],"sonidos")
        for q in E.get("sacudir",[])+E.get("lineas_fx",[])+([E["agua"][0]] if E.get("agua") else []):m(q,"efecto")
        for a in E.get("actores",[]):
            if a.get("ficha",a["id"]) not in P:mal.append(f"escena {i}: falta la ficha de {a['id']}")
        for d in E.get("actores",[])+[q[2] for q in E.get("acciones",[])]:
            if d.get("pose","idle") not in POSES or d.get("emo","neutral") not in EMO:mal.append(f"escena {i}: pose o emo desconocida {d}")
        for l in E["lineas"]:
            if l[0] not in P:mal.append(f"escena {i}: no hay personaje {l[0]}")
        if E["set"] not in SETS or E.get("luz","neutra") not in LUZ or E.get("frente",list(FRENTE)[0]) not in FRENTE:mal.append(f"escena {i}: set, luz o frente desconocido")
    if mal:sys.exit("\n".join(mal))
# ---------- audio ----------
def trozos(s,n=16):
    out=[];cur=""
    for w in s.split():
        if cur and len(cur)+1+len(w)>n:out.append(cur);cur=w
        else:cur=(cur+" "+w).strip()
        if w[-1] in ",.?!:;…":out.append(cur);cur=""
    return out+([cur] if cur else [])
def musica(N,partes):
    """partes: [(muestra_ini, animo)]; compuesta aqui, sin derechos de terceros"""
    m=np.zeros(N);C_={"intriga":([(110,220,261.6,329.6),(103.8,207.7,261.6,311.1),(98,196,233.1,293.7),(103.8,207.7,246.9,329.6)],3.0,8),
     "comico":([(130.8,261.6,329.6,392),(110,220,261.6,329.6),(146.8,293.7,349.2,440),(98,196,246.9,293.7)],2.0,8),
     "calido":([(130.8,261.6,329.6,392),(87.3,261.6,349.2,440),(98,246.9,293.7,392),(110,220,329.6,392)],3.6,8),
     "tension":([(73.4,146.8,174.6,220),(69.3,138.6,174.6,207.7)],2.4,12),"triste":([(87.3,261.6,349.2,440),(98,246.9,293.7,392),(82.4,246.9,329.6,392),(110,220,261.6,329.6)],4.0,8)}
    rng=np.random.default_rng(4)
    for (a,an),b in zip(partes,[p[0] for p in partes[1:]]+[N]):
        ch,bar,sub=C_[an];x=np.zeros(b-a);k=0
        while k*bar*SR<b-a:
            c=ch[k%len(ch)]
            for j in range(sub):
                i=int((k*bar+j*bar/sub)*SR)
                if i>=b-a:break
                f=c[[0,1,2,3,2,3,1,2,3,1,2,3][j]]*(2 if an=="triste" and j%2 else 1);n=min(b-a-i,int(1.6*SR));t=np.arange(n)/SR
                dec={"comico":9,"tension":7}.get(an,2.6);x[i:i+n]+=(np.sin(2*PI*f*t)+.35*np.sin(4*PI*f*t)+.12*np.sin(6*PI*f*t))*np.exp(-t*dec)*np.minimum(t/.006,1)
                if an in("comico","tension") and j%2==0:
                    n2=min(b-a-i,int(.05*SR));x[i:i+n2]+=.35*rng.normal(size=n2)*np.exp(-np.arange(n2)/SR*90)
            n=min(b-a-int(k*bar*SR),int(bar*SR));t=np.arange(n)/SR;x[int(k*bar*SR):][:n]+=.55*sum(np.sin(2*PI*f*t+i) for i,f in enumerate(c[:3]))*np.sin(PI*t/bar)**.6*.4
            k+=1
        r=min(len(x)//3,int(.4*SR));e=np.ones(len(x));e[:r]=np.linspace(0,1,r);e[-r:]=np.linspace(1,0,r);m[a:b]+=x*e/max(1e-6,np.percentile(abs(x),99))
    return m*.075
def sfx(k):
    r=np.random.default_rng(1);t=lambda d:np.arange(int(d*SR))/SR
    if k=="barrido":x=t(.32);n=r.normal(size=len(x));n=np.convolve(n,np.ones(9)/9,"same");return .5*n*np.sin(PI*x/.32)**2
    if k=="pop":x=t(.12);return .35*np.sin(2*PI*(420*x+1500*x*x))*np.exp(-x*30)
    if k=="mensaje":x=t(.4);return .22*(np.sin(2*PI*880*x)*np.exp(-x*12)+np.sin(2*PI*1318*np.maximum(0,x-.09))*np.exp(-np.maximum(0,x-.09)*10)*(x>.09))
    if k=="golpe":x=t(.6);return .7*np.sin(2*PI*(48*x+5*(1-np.exp(-x*20))))*np.exp(-x*7)
    if k=="puerta":
        o=np.zeros(int(.7*SR))
        for i in(0,.2,.4):x=t(.12);a=int(i*SR);o[a:a+len(x)]+=.6*(np.sin(2*PI*140*x)+.4*r.normal(size=len(x)))*np.exp(-x*45)
        return o
    if k=="latido":
        o=np.zeros(int(.9*SR))
        for i in(0,.24):x=t(.3);a=int(i*SR);o[a:a+len(x)]+=.8*np.sin(2*PI*52*x)*np.exp(-x*16)
        return o
    if k=="ladrido":
        o=np.zeros(int(.6*SR))
        for i in(0,.27):x=t(.17);a=int(i*SR);o[a:a+len(x)]+=.75*(np.sign(np.sin(2*PI*(430*x-700*x*x)))*.45+.55*np.convolve(r.normal(size=len(x)),np.ones(5)/5,"same"))*np.sin(PI*x/.17)**1.5
        return o
    if k=="rasgar":x=t(.35);return .55*r.normal(size=len(x))*np.sin(PI*x/.35)*(.5+.5*np.sign(np.sin(2*PI*38*x)))
    if k=="vaso":x=t(.5);return .5*r.normal(size=len(x))*np.exp(-x*14)+.2*np.sin(2*PI*2300*x)*np.exp(-x*22)
    if k=="tono":x=t(1.0);return .2*np.sin(2*PI*425*x)*(x<.9)
    if k=="corte":x=t(.09);return .25*r.normal(size=len(x))*np.exp(-x*60)
    if k=="error":x=t(.45);return .16*np.sign(np.sin(2*PI*(196-60*(x>.2))*x))*np.exp(-x*3)
    raise KeyError(k)
def audio(EP,dst):
    from kokoro_onnx import Kokoro
    from faster_whisper import WhisperModel
    import hashlib,pickle
    modelos();K=Kokoro(f"{MOD}/kokoro-v1.0.onnx",f"{MOD}/voices-v1.0.bin");M=WhisperModel("small",compute_type="int8")
    def di(txt,voz,vel=1):
        v,tono,sp=VOCES[voz];a,_=K.create(txt,voice=v,speed=sp*vel/tono,lang="es-419",trim=False)
        p=subprocess.run(f"ffmpeg -v error -f f32le -ar {SR} -ac 1 -i - -af asetrate={int(SR*tono)},aresample={SR},highpass=f=65,equalizer=f=150:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120 -f f32le -ar {SR} -".split(),input=a.astype("<f4").tobytes(),capture_output=True,check=True)
        a=np.frombuffer(p.stdout,"<f4").copy();a/=abs(a).max();z=np.where(abs(a)>.004)[0];return a[max(0,z[0]-900):z[-1]+900]
    def curva(a):
        x=np.interp(np.arange(0,len(a)/SR,1/16000),np.arange(len(a))/SR,a).astype("f4");ws=[w for g in M.transcribe(x,language="es",word_timestamps=True)[0] for w in g.words]
        if not ws:return [0,1],[0,len(a)/SR]
        n=np.cumsum([0]+[len(w.word.strip()) for w in ws]);return list(n/n[-1]),[w.start for w in ws]+[len(a)/SR]
    esc=[];pista=[];pos=0;golpes=[];part=[]
    for i,E in enumerate(EP["escenas"]):
        t=.12;b=[np.zeros(int(t*SR))];ls=[]
        for l in E["lineas"]:
            quien,txt=l[0],l[1];op=l[2] if len(l)>2 else {}
            if op.get("pausa"):b.append(np.zeros(int(op["pausa"]*SR)));t+=op["pausa"]
            fic=EP["personajes"].get(quien,{});cl_=(op.get("decir",txt),fic.get("voz","narrador"),op.get("vel",1));cf="/tmp/voz_cache/"+hashlib.md5(repr((cl_,VOCES[cl_[1]])).encode()).hexdigest()
            if os.path.exists(cf):a,n,ts=pickle.load(open(cf,"rb"))
            else:a=di(*cl_);n,ts=curva(a);os.makedirs("/tmp/voz_cache",exist_ok=True);pickle.dump((a,n,ts),open(cf,"wb"));d=len(a)/SR
            d=len(a)/SR;pal=txt.split();cum=np.cumsum([0]+[len(w) for w in pal])/sum(map(len,pal));st=[max(0,float(np.interp(z,n,ts))-.03) for z in cum[:-1]];st[0]=0;st=list(np.maximum.accumulate(st))+[d]
            k=0;caps=[]
            for tr in trozos(txt,30 if EP.get("formato")=="largo" else 16):
                m=len(tr.split());caps.append(dict(a=t+st[k],b=t+st[k+m],p=[(w,t+st[k+q]) for q,w in enumerate(tr.split())]));k+=m
            env=[float(np.sqrt((a[int(q*SR/FPS):int((q+1)*SR/FPS)]**2).mean()+1e-9)) for q in range(int(d*FPS))];mx=np.percentile(env,92)
            ls.append(dict(quien=quien,a=t,b=t+d,caps=caps,env=[min(1,max(0,e/mx-.12)) for e in env]));b+=[a,np.zeros(int(.12*SR))];t+=d+.12
        t+=E.get("cola",.1);nf=int(np.ceil(t*FPS));x=np.concatenate(b);y=np.zeros(nf*SR//FPS);y[:min(len(x),len(y))]=x[:len(y)];pista.append(y)
        T_=lambda m:tiempo(ls,nf/FPS,m)
        if i:golpes.append((pos-int(.1*SR),"barrido" if E.get("corte","barrido")=="barrido" else "golpe"))
        for k,m in E.get("sonidos",[]):golpes.append((pos+int(T_(m)*SR),k))
        for q in E.get("insertos",[]):
            if q.get("sonido","pop"):golpes.append((pos+int(T_(q["de"])*SR),q.get("sonido","pop")))
        for q in E.get("planos",[])[1:]:golpes.append((pos+int(T_(q[0])*SR),"corte"))
        an=E.get("musica");
        if an and (not part or part[-1][1]!=an):part.append((pos,an))
        esc.append(dict(n=nf,lineas=ls));pos+=len(y)
    v=np.concatenate(pista);v*=.89/abs(v).max();mu=musica(len(v),part or [(0,"intriga")])
    for a,k in golpes:
        s=sfx(k)*.45;a=max(0,a);n=min(len(s),len(v)-a);mu[a:a+n]+=s[:n]
    x=np.clip(v+mu,-1,1);w=wave.open(dst+"/mix.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype("<i2").tobytes());w.close()
    json.dump(esc,open(dst+"/tiempos.json","w"),ensure_ascii=False);print("duracion %.1f s"%(len(v)/SR))
def tiempo(ls,D,m):
    """marca: numero=segundos | (linea,fraccion) | 'fin'"""
    if m=="fin":return D
    if isinstance(m,(int,float)):return float(m)
    l=ls[m[0]];return l["a"]+(l["b"]-l["a"])*m[1]
# ---------- imagen ----------
cl=lambda x:max(0,min(1,x));sua=lambda x:(lambda q:q*q*(3-2*q))(cl(x));sal=lambda x:1-(1-cl(x))**3
def reb(x):
    x=cl(x);return 0 if x<=0 else 1+2.3*(x-1)**3+1.3*(x-1)**2
_c={}
def capas(n):
    if len(_c)>5:[_c.pop(k) for k in list(_c) if k not in("v",n)]
    if n not in _c:
        o=[]
        for f in(1,0):
            s=C.ImageSurface(C.FORMAT_ARGB32,2210,2990);c=C.Context(s);c.scale(1.3,1.3);c.translate(310,190);SETS[n](c,f);o.append(s)
        _c[n]=o
    return _c[n]
def vineta():
    if "v" not in _c:
        s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s);g=C.RadialGradient(W/2,H*.46,620 if HZ else 520,W/2,H/2,1250);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,.03,0,.1,.72);c.set_source(g);c.paint();_c["v"]=s
    return _c["v"]
def texto(c,x,y,s,z,col=CR,al=.5,borde=0,cb=INK,maxw=0):
    c.select_font_face("Archivo Black");c.set_font_size(z);w=c.text_extents(s)[4]
    if maxw and w>maxw:z*=maxw/w;c.set_font_size(z);w=maxw
    X=x-al*w
    if borde:c.new_path();c.move_to(X,y);c.text_path(s);c.set_line_join(1);c.set_line_width(borde);c.set_source_rgb(*cb);c.stroke()
    c.new_path();c.move_to(X,y);c.set_source_rgb(*(hx(col) if isinstance(col,str) else col));c.show_text(s);return w
def estado(A,cambios,t):
    """aplica los cambios de actuacion con transicion suave"""
    st=dict(pose="idle",emo="neutral",x=540,y=1330,f=1,obj=None,mira=(.4,0),lagrimas=False,sentado=False,z=1);st.update({k:v for k,v in A.items() if k!="id"})
    num=objetivo(st);num["x"],num["y"]=st["x"],st["y"];cam=False
    for tc,ch in cambios:
        if t<tc:break
        st.update(ch);ob=objetivo(st);ob["x"],ob["y"]=st["x"],st["y"]
        dx=max(.01,abs(ob["x"]-num["x"])/480)
        for k in ob:
            if k=="x":q=cl((t-tc)/dx);cam=cam or(q<1 and abs(ob["x"]-num["x"])>30);num[k]+=(ob[k]-num[k])*q
            else:
                q=cl((t-tc)/.3);q=1+2.0*(q-1)**3+1.0*(q-1)**2;num[k]+=(ob[k]-num[k])*q
    return st,num,cam
def inserto(c,q,t,ta,tb):
    k=reb((t-ta)/.32)*(1-sal((t-tb+.15)/.15));
    if k<=.01:return
    u=t-ta;tp=q["tipo"];c.save();modal=tp in("celular","lista","tarjeta","libreta")
    if modal:c.set_source_rgba(.05,.02,.12,.62*cl(k));c.paint()
    if HZ and tp!="votos":e_=q.get("esc",.84);c.translate(W/2-540*e_+q.get("dx",0),H/2-(740 if modal else 600)*e_-(30 if modal else 0));c.scale(e_,e_)
    if tp=="celular":  # msgs: [(quien 0=ellos 1=yo, texto, retraso)]
        c.translate(540,740+(1-cl(k))*900);c.rotate(-.02+.012*math.sin(t*1.4));R(c,-350,-560,700,1120,"1B1622",0,80);R(c,-322,-532,644,1064,q.get("fondo","EFE6D8"),0,56)
        R(c,-322,-532,644,140,"2F3F6B",0,56);c.rectangle(-322,-460,644,68);c.set_source_rgb(*hx("2F3F6B"));c.fill();oval(c,-250,-462,40,40);c.set_source_rgb(*hx("FFD23F"));c.fill();texto(c,-190,-446,q["titulo"],44,CR,0,maxw=470)
        y=-340
        for yo,s,ret in q["msgs"]:
            m=reb((u-ret)/.28);c.select_font_face("Archivo Black");c.set_font_size(42);w=min(560,c.text_extents(s)[4]+60)
            if m>0:c.save();c.translate(296 if yo else -296,y);c.scale(m,m);R(c,-w if yo else 0,-54,w,96,"2E8C86" if yo else "FFFFFF",0,34);texto(c,-w/2 if yo else w/2,8,s,42,CR if yo else INK,maxw=w-50);c.restore()
            y+=118
    elif tp=="lista":  # pantalla con renglones: items [(texto, color, retraso)]
        c.translate(540,720);c.scale(k,k);n=len(q["items"]);h=230+n*104;R(c,-440,-h/2,880,h,"1B1622",0,44);R(c,-418,-h/2+22,836,h-44,"F6F1E7",0,30);texto(c,0,-h/2+112,q["titulo"],58,"1B1622",maxw=760);linea(c,[(-370,-h/2+142),(370,-h/2+142)],6,hx("D9CDB8"))
        for i,(s,col,ret) in enumerate(q["items"]):
            m=sal((u-ret)/.22)
            if m>0:
                yy=-h/2+218+i*104;c.save();c.translate((1-m)*-60,0);
                for g in range(3):c.new_path();c.arc(-345,yy+4,12+g*13,-PI*.75,-PI*.25);c.set_source_rgba(*hx(col),m);c.set_line_width(8);c.stroke()
                texto(c,-280,yy+4,s,46,col,0,maxw=650);c.restore()
    elif tp=="tarjeta":  # publicacion con el diseno propio del canal: titulo y texto que se escribe en "leer" segundos
        w=1640 if HZ else 960;ins=70
        def parte(s,z,m):
            c.select_font_face("Archivo Black");c.set_font_size(z);L=[""]
            for p in s.split():
                if L[-1] and c.text_extents(L[-1]+" "+p)[4]>m:L.append(p)
                else:L[-1]=(L[-1]+" "+p).strip()
            return L
        zt,zb=(92,48) if HZ else (68,42);tl=parte(q["titulo"],zt,w-2*ins);bl=parte(q["texto"],zb,w-2*ins) if q.get("texto") else [];h=175+len(tl)*zt*1.18+(20+len(bl)*zb*1.4 if bl else 0)+140
        c.translate(540,740);c.rotate(-.012*(1-cl(u/3)));c.scale(k*(1+.012*u),k*(1+.012*u));R(c,-w/2+14,-h/2+16,w,h,"1B1622",0,40);R(c,-w/2,-h/2,w,h,"FFFDF7",9,40);x=-w/2+ins;y=-h/2+92
        oval(c,x+42,y,42,42);fillo(c,hx("E2502C"),6);texto(c,x+42,y+17,"¿?",44,CR);texto(c,x+106,y-2,q.get("autor","Caso anónimo"),40,INK,0);texto(c,x+106,y+38,q.get("sub","Historia de ficción"),28,"8A8397",0);y+=62+zt
        for s_ in tl:texto(c,x,y,s_,zt,INK,0);y+=zt*1.18
        n=int(sum(len(b)+1 for b in bl)*cl((u-.4)/q.get("leer",2.5)));y+=4
        for s_ in bl:texto(c,x,y,s_[:max(0,n)],zb,"4A4358",0);n-=len(s_)+1;y+=zb*1.4
        y=h/2-66
        for i,(s_,cc) in enumerate((("CULPABLE","E2502C"),("INOCENTE","2E8C86"),("COMENTAR","8A8397"))):R(c,x+i*275,y-34,250,66,cc,0,33);texto(c,x+i*275+125,y+10,s_,30,CR)
    elif tp=="onda":  # grabacion de voz
        c.translate(540,q.get("y",420));c.scale(k,k);R(c,-430,-110,860,220,"1B1622",9,50);oval(c,-335,0,54,54);c.set_source_rgb(*hx("E2502C"));c.fill();path(c,[(-350,-26),(-350,26),(-308,0)]);c.set_source_rgb(1,1,1);c.fill()
        for i in range(30):a=18+52*abs(math.sin(i*1.7+t*9)*math.sin(i*.6+t*4));linea(c,[(-240+i*21,-a),(-240+i*21,a)],11,AM if i/30<(u%4)/4 else CR)
    elif tp=="objeto":  # objeto gigante
        kk=k*q.get("z",4);c.translate(q.get("x",540),q.get("y",600));c.scale(kk,kk);c.rotate(math.sin(t*3)*.05);objeto(c,q["obj"],0,0,t)
    elif tp=="libreta":  # hoja con renglones que se van escribiendo
        w,h=1080,760;c.translate(540,720);c.scale(k*(1 if HZ else .88),k*(1 if HZ else .88));c.rotate(-.025);R(c,-w/2,-h/2,w,h,"FFF6DC",9,16);[linea(c,[(-w/2+30,-h/2+130+i*82),(w/2-30,-h/2+130+i*82)],4,hx("C9D8E6")) for i in range(8)];linea(c,[(-w/2+100,-h/2+10),(-w/2+100,h/2-10)],5,hx("E8A0A0"))
        n=int(sum(map(len,q["renglones"]))*cl((u-.2)/q.get("leer",3)))
        for i,s_ in enumerate(q["renglones"]):texto(c,-w/2+125,-h/2+118+i*82,s_[:max(0,n)],q.get("z",50),"2B3A67",0,maxw=920);n-=len(s_)
    elif tp=="cifra":
        c.translate(540,q.get("y",520));c.scale(k,k);c.rotate(-.04);texto(c,0,60,q["texto"],q.get("z",190),q.get("color","FFD23F"),borde=36,maxw=960)
    elif tp=="cartel":
        c.translate(540,q.get("y",420));c.scale(k,k);c.rotate(q.get("giro",-.03));c.select_font_face("Archivo Black");c.set_font_size(66);w=max(min(860,c.text_extents(s)[4]) for s in q["lineas"])+90;h=60+len(q["lineas"])*84;R(c,-w/2,-h/2,w,h,q.get("fondo","FFD23F"),10,22)
        for i,s in enumerate(q["lineas"]):texto(c,0,-h/2+94+i*84,s,66,q.get("tinta","1B1622"),maxw=860)
    elif tp=="piensa":
        x,y=q.get("x",760),q.get("y",330);c.translate(x,y+math.sin(t*2)*8);c.scale(k,k)
        for a,b,r in((-120,190,18),(-90,150,28)):oval(c,a*q.get("lado",1),b,r,r*.9);fillo(c,CR,8)
        for a,b,r in((-120,20,86),(-20,-50,112),(105,-5,100),(20,55,100),(-60,50,84)):oval(c,a,b,r,r*.85);c.set_source_rgb(*INK);c.set_line_width(18);c.stroke()
        for a,b,r in((-120,20,86),(-20,-50,112),(105,-5,100),(20,55,100),(-60,50,84)):oval(c,a,b,r,r*.85);c.set_source_rgb(1,1,1);c.fill()
        texto(c,-5,32,q["texto"],q.get("z",90),q.get("color","C8402F"),maxw=330)
    elif tp=="votos" and HZ:
        texto(c,960,150,"¿QUIÉN TUVO LA CULPA?",120,AM,borde=30)
        for i,(x,s) in enumerate(((330,q["a_txt"]),(1590,q["b_txt"]))):
            m=reb((u-q.get("ret",(.8,1.6))[i])/.3)
            if m>0:c.save();c.translate(x,600);z_=m*(1+.025*math.sin(t*5+i*2));c.scale(z_,z_);R(c,-240,-85,480,170,("E2502C","2E8C86")[i],11,40);texto(c,0,30,s,84,CR,maxw=420);c.restore()
    elif tp=="votos":
        texto(c,540,430,"¿QUIÉN TUVO",112,CR,borde=26);texto(c,540,550,"LA CULPA?",140,AM,borde=30)
        for i,(x,s) in enumerate(((290,q["a_txt"]),(790,q["b_txt"]))):
            m=reb((u-q.get("ret",(.8,1.6))[i])/.3)
            if m>0:c.save();c.translate(x,1480);c.scale(m*(1+.025*math.sin(t*5+i*2)),m*(1+.025*math.sin(t*5+i*2)));R(c,-215,-78,430,156,("E2502C","2E8C86")[i],11,36);texto(c,0,28,s,78,CR,maxw=380);c.restore()
    c.restore()
def cuadro_(EP,ES,i,fr):
    E,X=EP["escenas"][i],ES[i];ls=X["lineas"];D=X["n"]/FPS;t=fr/FPS;sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf)
    TT=lambda m:tiempo(ls,D,m)
    # camara: [(marca,x,y,zoom)]
    cam=E.get("camara") or [(0,540,960,1.0),("fin",540,900,1.1)];ks=[(TT(a),x,y,z) for a,x,y,z in cam];cx,cy,z=ks[0][1:]
    for (a,*p),(b,*q) in zip(ks,ks[1:]):
        if t>=a:u=sua((t-a)/max(.01,b-a));cx,cy,z=[m+(n-m)*u for m,n in zip(p,q)]
    if E.get("planos"):  # cortes secos: [(marca,x,y,zoom)], cada plano con acercamiento lento
        P=[(TT(a),x,y,q) for a,x,y,q in E["planos"]];j=max([k for k,p in enumerate(P) if t>=p[0]-.001] or [0]);a,cx,cy,z=P[j];fin=P[j+1][0] if j+1<len(P) else D
        if not HZ and EP.get("ph"):  # escrito para horizontal: se reencuadra en vertical
            if z<1.45:cx=540+(cx-540)*.35;z=1.02
            else:z*=.82
            cy-=60
        u=(t-a)/max(.01,fin-a);z*=1+.07*(u if j%2==0 else 1-u);z*=1+.05*(1-sal((t-a)/.18))
    cx+=math.sin(t*.9)*5;cy+=math.sin(t*1.3)*4
    for m in E.get("sacudir",[]):
        u=t-TT(m)
        if 0<=u<.45:cx+=math.sin(u*70)*20*(1-u/.45);cy+=math.cos(u*63)*16*(1-u/.45)
    if i and t<.26:
        u=1-sal(t/.26)
        if E.get("corte","barrido")=="barrido":cx-=u*620*(1 if i%2 else -1)
        else:z*=1+.35*u
    z=max(z,1.0,W/1690);X0,Y0=W/2,H/2;cx=max(-310+X0/z,min(1390-X0/z,cx));cy=max(-190+Y0/z,min(2110-Y0/z,cy))
    fo,pr=capas(E["set"])
    for s,pa in((fo,.88 if E["set"] in("edificio","playa") else 1),(pr,1)):
        zz=max(1+(z-1)*pa,W/1690);c.save();c.translate(X0,Y0);c.scale(zz,zz);c.translate(-(540+(cx-540)*(pa if not HZ else 1)),-(960+(cy-960)*pa));c.translate(-310,-190);c.scale(1/1.3,1/1.3);c.set_source_surface(s,0,0);c.paint();c.restore()
    mundo=lambda:(c.save(),c.translate(X0,Y0),c.scale(z,z),c.translate(-cx,-cy))
    mundo();ac=E.get("actores",[]);F=E.get("frente")
    for x,y,k_,fa in E.get("cohetes",[]):  # fuegos artificiales: (x,y,tamano,fase)
        v_=t/1.5+fa;u=v_%1;r=random.Random(int(v_)*13+int(x));x+=r.uniform(-50,50);y+=r.uniform(-30,30);cc=hx(r.choice(["FFD23F","FF7A5C","7FE0D0","F7A0D0","9FC8FF"]));ra=170*k_*sal(u*1.15)
        for j in range(16):
            a=j*PI/8+.1;q=(ra if j%2 else ra*.66);c.new_path();c.move_to(x+math.cos(a)*q*(.35+.55*u),y+math.sin(a)*q*(.35+.55*u)+40*u*u);c.line_to(x+math.cos(a)*q,y+math.sin(a)*q+50*u*u);c.set_line_cap(1);c.set_line_width(9*k_);c.set_source_rgba(*cc,(1-u)**.8);c.stroke()
    for n_,x,y,*q in E.get("muebles",[]):  # 4o valor opcional: marca en que desaparece
        if q and t>=TT(q[0]):continue
        c.save();c.translate(x,y);MUEBLES[n_](c);c.restore()
    pos={}
    for A in sorted(ac,key=lambda a:a.get("capa",0)):
        cam_=sorted([(TT(m),ch) for m,quien,ch in E.get("acciones",[]) if quien==A["id"]],key=lambda q:q[0]);st,e,cam=estado(A,cam_,t);p=EP["personajes"][A["ficha"] if "ficha" in A else A["id"]];boca=0
        for l in ls:
            if l["quien"]==A["id"] and l["a"]<=t<l["b"]:boca=l["env"][min(len(l["env"])-1,int((t-l["a"])*FPS))]
        k_=p.get("alto",1)*st["z"];pos[A["id"]]=(e["x"]+st["f"]*k_*(((42 if st["sentado"] else 94)) if p.get("perro") else e["rx"]),e["y"]+k_*(-236 if p.get("perro") else e["ry"]))
        c.save();c.translate(e["x"],e["y"]);c.scale(st["z"],st["z"]);dibuja(c,p,e,t,boca,st["f"],cam,st["mira"],st["obj"],st["sentado"],st["lagrimas"],st.get("obj2"));c.restore()
    for a_,b_ in E.get("correa",[]):  # (persona, perro)
        (xa,ya),(xb,yb)=pos[a_],pos[b_];h_=max(20,190-abs(xa-xb)*.45);pt=[(xa,ya),(xa+(xb-xa)*.3,ya+(yb-ya)*.4+h_,xa+(xb-xa)*.7,ya+(yb-ya)*.8+h_,xb,yb)];linea(c,pt,20);linea(c,pt,9,hx("E2502C"))
    if E.get("agua"):  # (marca,x,y) salpicadura
        u=t-TT(E["agua"][0])
        if 0<=u<.9:
            for k in range(46):
                q=random.Random(k);a=q.uniform(-2.7,-.2);v=q.uniform(150,620);oval(c,E["agua"][1]+math.cos(a)*v*u,E["agua"][2]+math.sin(a)*v*u+900*u*u,q.uniform(6,17),q.uniform(8,22));c.set_source_rgb(*hx("8FD8F5"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
    for ob,m0,m1,xa,xb,y,k_,*q in E.get("desliza",[]):  # objeto acostado que resbala por el piso de xa a xb
        if TT(m0)<=t<(TT(q[0]) if q else 1e9):u=sal((t-TT(m0))/max(.01,TT(m1)-TT(m0)));c.save();c.translate(xa+(xb-xa)*u,y);c.scale(k_,k_*.5);objeto(c,ob,0,0,t);c.restore()
    if F:FRENTE[F](c)
    c.restore()
    col,fs=LUZ[E.get("luz","neutra")];c.set_operator(C.OPERATOR_MULTIPLY);c.set_source_rgb(*hx(col));c.paint();c.set_operator(C.OPERATOR_SCREEN)
    for x,y,r,k,a in fs:
        x,y=X0+(x-cx)*z,Y0+(y-cy)*z;g=C.RadialGradient(x,y,10,x,y,r*z);g.add_color_stop_rgba(0,*hx(k),a*(.94+.06*math.sin(t*5)));g.add_color_stop_rgba(1,*hx(k),0);c.set_source(g);c.paint()
    c.set_operator(C.OPERATOR_OVER);fx=E.get("fx")
    if fx in("lluvia","nieve"):
        for k in range(170 if HZ else 110):
            r=random.Random(k);v=r.uniform(1500,2200) if fx=="lluvia" else r.uniform(120,260);x=(r.random()*(W+120)+(-.15*v*t if fx=="lluvia" else math.sin(t+k)*40))%(W+120)-60;y=(r.random()*(H+80)+v*t)%(H+80)-40
            if fx=="lluvia":linea(c,[(x,y),(x-9,y+58)],4,hx("A9C8EE"))
            else:oval(c,x,y,r.uniform(4,10),r.uniform(4,10));c.set_source_rgba(1,1,1,.8);c.fill()
    for m in E.get("lineas_fx",[]):  # lineas de accion comic
        u=t-TT(m)
        if 0<=u<.7:
            for k in range(26):
                r=random.Random(k*7+int(t*12));a=r.random()*2*PI;d=r.uniform(560,720);sx,sy=(1.45,.8) if HZ else (1,1.3);path(c,[(X0+math.cos(a)*d*sx,Y0+math.sin(a)*d*sy),(X0+math.cos(a-.025)*1700,Y0+math.sin(a-.025)*1700),(X0+math.cos(a+.025)*1700,Y0+math.sin(a+.025)*1700)]);c.set_source_rgba(1,1,1,.85);c.fill()
    c.set_source_surface(vineta(),0,0);c.paint()
    for q in E.get("insertos",[]):
        a,b=TT(q["de"]),TT(q.get("a","fin"))
        if a<=t<b+.01:inserto(c,q,t,a,b)
    if i and t<.1:c.set_source_rgba(1,1,1,.35*(1-t/.1));c.paint()
    # subtitulos con la palabra activa en amarillo
    if not E.get("sin_subs"):
        for l in ls:
            for p in l["caps"]:
                if p["a"]<=t<p["b"]:
                    ws=[w.strip(".,:;…").upper() for w,_ in p["p"]];c.select_font_face("Archivo Black");c.set_font_size(86);an=[c.text_extents(w)[4] for w in ws];esp=28;tot=sum(an)+esp*(len(ws)-1);k=min(.72 if HZ else 1,(1650 if HZ else 940)/tot)*(.9+.1*sal((t-p["a"])/.1));c.save();c.translate(X0,985 if HZ else 1500);c.scale(k,k);x=-tot/2
                    act=max([j for j,(w,tw) in enumerate(p["p"]) if tw<=t+.01] or [0])
                    for j,w in enumerate(ws):texto(c,x,0,w,86,AM if j==act else CR,0,borde=26);x+=an[j]+esp
                    c.restore()
    return sf
def _esc(a):
    ruta,dst,i=a;EP=runpy.run_path(ruta)["EP"];formato(EP);ES=json.load(open(dst+"/tiempos.json"))
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf {23 if HZ else 21} -preset veryfast -pix_fmt yuv420p {dst}/tmp{i}.mp4".split(),stdin=subprocess.PIPE)
    for f in range(ES[i]["n"]):p.stdin.write(bytes(cuadro_(EP,ES,i,f).get_data()))
    p.stdin.close();assert p.wait()==0;os.rename(f"{dst}/tmp{i}.mp4",f"{dst}/s{i}.mp4")
def main():
    ruta=sys.argv[1];modo=sys.argv[2] if len(sys.argv)>2 else "todo";EP=runpy.run_path(ruta)["EP"];formato(EP);nom=os.path.splitext(os.path.basename(ruta))[0];dst=f"/tmp/{nom}";os.makedirs(dst,exist_ok=True);n=len(EP["escenas"])
    valida(EP)
    if modo=="audio" or not os.path.exists(dst+"/mix.wav"):audio(EP,dst)
    if modo=="audio":return
    if modo=="hoja":  # 3 cuadros por escena para revisar
        from PIL import Image
        ES=json.load(open(dst+"/tiempos.json"));sh=[]
        for i in range(n):
            for q in(.15,.55,.9):s=cuadro_(EP,ES,i,int(ES[i]["n"]*q));sh.append(Image.frombuffer("RGB",(W,H),bytes(s.get_data()),"raw","BGRX",0,1).resize((W//4,H//4)))
        co=6 if HZ else 9;im=Image.new("RGB",(W//4*co,H//4*math.ceil(len(sh)/co)))
        for k,s in enumerate(sh):im.paste(s,(k%co*(W//4),k//co*(H//4)))
        im.save(dst+"/hoja.png");print(dst+"/hoja.png");return
    ids=[int(x) for x in sys.argv[3:]] or range(n)
    with Pool(os.cpu_count()) as p:p.map(_esc,[(ruta,dst,i) for i in ids],1)
    open(dst+"/l.txt","w").write("".join(f"file s{i}.mp4\n" for i in range(n)));out=f"{dst}/{nom}.mp4"
    subprocess.run(f"ffmpeg -v error -y -f concat -safe 0 -i {dst}/l.txt -i {dst}/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 160k -movflags +faststart {out}".split(),check=True);print(out,os.path.getsize(out)//1024,"KB")
if __name__=="__main__":main()
