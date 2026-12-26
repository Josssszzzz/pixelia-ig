from rig import hx
N="n"
def G(x,y=900,z=1.15):return(x,y,z)          # general
def M(x,y=815,z=1.5):return(x,y,z)           # medio
def P(x,y=708,z=1.95):return(x,y,z)          # primer plano
def D(x,y=655,z=2.6):return(x,y,z)           # detalle de la cara
def pl(*a):return [(m,)+v for m,v in a]
yo=dict(voz="narrador",piel=hx("C98A63"),cpelo=hx("2B1D24"),ropa=hx("8A3B4E"),pant=hx("39405E"),detalle="botones",pelo="corto",barba=1)
EP=dict(formato="largo",ph=True,titulo="Heredé la casa de mi abuelo y mi familia dice que se la robé",
personajes=dict(n=dict(voz="narrador"),yo=yo,
 abuelo=dict(voz="anciano",piel=hx("C98A63"),cpelo=hx("DAD6DC"),ropa=hx("7A6248"),pant=hx("4A4038"),detalle="botones",pelo="calvo",bigote=1,arrugas=1,lentes=1,alto=.93,fase=1),
 norma=dict(voz="tia",piel=hx("D8A27C"),cpelo=hx("8E3B2A"),ropa=hx("6B3FA0"),pant=hx("2C2F45"),pelo="chongo",falda=1,aretes=1,pestanas=1,ancho=1.08,alto=.95,fase=2),
 raul=dict(voz="hombre",piel=hx("B97C56"),cpelo=hx("2B1D24"),ropa=hx("D9E2E8"),pant=hx("2C2F45"),detalle="corbata",pelo="corto",bigote=1,ancho=1.25,fase=3),
 beto=dict(voz="joven",piel=hx("D8A27C"),cpelo=hx("3A2A20"),ropa=hx("E8A33A"),pant=hx("4C6EA0"),detalle="sudadera",pelo="gorra",cgorra=hx("2F6E63"),ancho=.92,alto=.97,fase=4),
 novia=dict(voz="chica",piel=hx("E3B08C"),cpelo=hx("2B1D24"),ropa=hx("2E8C86"),pant=hx("39405E"),pelo="largo",pestanas=1,ancho=.88,alto=.95,fase=5),
 notario=dict(voz="grave",piel=hx("E0AC84"),cpelo=hx("8A8397"),ropa=hx("2C2F45"),pant=hx("1B1622"),detalle="corbata",pelo="corto",lentes=1,arrugas=1,ancho=1.1,fase=6)))
E=[]
# ================= GANCHO: muchos cortes =================
E+=[dict(set="notaria",luz="neutra",musica="tension",planos=pl(((0,0),G(540)),((0,.35),D(330)),((0,.62),P(800)),((0,.8),D(800))),
  actores=[dict(id="norma",x=310,pose="senalar",emo="enojo",obj="vaso"),dict(id="yo",x=810,f=-1,emo="neutral")],agua=((0,.63),770,640),
  lineas=[(N,"Cuando leyeron el testamento de mi abuelo, mi tía me aventó un vaso de agua en la cara.")],
  acciones=[((0,.62),"norma",dict(obj=None,pose="enojo")),((0,.63),"yo",dict(pose="sorpresa",emo="sorpresa")),((0,.85),"yo",dict(emo="cansado",pose="triste"))],sonidos=[("vaso",(0,.62))],sacudir=[(0,.63)]),
 dict(set="notaria",luz="drama",corte="zoom",planos=pl(((0,0),P(540)),((0,.5),D(540))),actores=[dict(id="raul",x=540,pose="senalar",emo="enojo")],
  lineas=[(N,"Mi tío me amenazó con demandarme.")],lineas_fx=[(0,.5)],insertos=[dict(tipo="cartel",de=(0,.55),lineas=["TE VOY A","DEMANDAR"],fondo="E2502C",tinta="FFFFFF",y=330,dx=-520,sonido="golpe")]),
 dict(set="notaria",luz="frio",corte="zoom",planos=pl(((0,0),M(560)),((0,.38),P(560)),((0,.66),D(590,800,2.8)),((1,0),D(560))),actores=[dict(id="beto",x=560,emo="duda",pose="idle")],
  lineas=[(N,"Y mi primo, que llevaba años sin aparecerse, sacó su celular, y puso una grabación."),(N,"En esa grabación, se oía mi voz.",dict(pausa=.15))],
  acciones=[((0,.5),"beto",dict(pose="telefono",obj="celular",emo="presumido"))],insertos=[dict(tipo="onda",de=(0,.82),y=880)],sonidos=[("latido",(1,.4))]),
 dict(set="foco",corte="zoom",planos=pl(((0,0),P(540)),((0,.45),D(540)),((0,.75),D(540,640,3.3))),actores=[dict(id="yo",x=540,emo="miedo",pose="idle",mira=(0,0))],lineas=[(N,"Y lo que yo decía ahí, hizo que hasta mi novia se levantara y se fuera.")],acciones=[((0,.4),"yo",dict(pose="cabeza",emo="culpa"))]),
 dict(set="notaria",luz="tarde",planos=pl((0,G(540)),((0,.5),P(760))),actores=[dict(id="yo",x=300,pose="triste",emo="culpa",mira=(.9,0)),dict(id="novia",x=560,emo="triste",f=1)],acciones=[(0.05,"novia",dict(x=1500))],
  lineas=[(N,"Ese día perdí a todos.")]),
 dict(set="casa",luz="tarde",corte="zoom",musica="intriga",planos=pl((0,(540,820,1.15)),((0,.45),(540,900,1.7)),((1,0),(540,640,1.3)),((1,.5),(300,900,2.1))),
  lineas=[(N,"Hoy tengo una casa de tres millones de pesos."),(N,"Y una familia que no me habla.")],insertos=[dict(tipo="cifra",de=(0,.4),a=(0,1),texto="$3,000,000",z=190,y=520)]),
 dict(set="rayos",corte="zoom",planos=pl((0,(540,950,1.15)),((0,.5),(540,950,1.3))),lineas=[(N,"Así que te voy a contar todo, hasta lo que me da vergüenza."),(N,"Y tú me dices quién tuvo la culpa.")],cola=.5,
  insertos=[dict(tipo="tarjeta",de=0,titulo="Heredé la casa de mi abuelo y mi familia dice que se la robé. ¿Soy el malo?",texto="Lo cuidé siete años, yo solo. Pero hice algo que nunca le conté a nadie, y salió a la luz en el peor momento...",leer=3.6,sonido="golpe")]),
]
# ================= 1. EL ABUELO =================
E+=[dict(set="cuarto_abuelo",luz="tarde",musica="calido",planos=pl((0,G(540)),((0,.55),P(560,860)),((1,0),M(400)),((2,0),P(560,860))),muebles=[("sillon",560,1330)],
  actores=[dict(id="abuelo",x=560,y=1330,sentado=True,emo="feliz",pose="idle"),dict(id="yo",x=230,emo="feliz",pose="idle",capa=1)],
  lineas=[(N,"Mi abuelo era carpintero. Crió a tres hijos él solo: mi tía Norma, mi tío Raúl, y mi mamá."),(N,"Ella murió cuando yo tenía quince. Y él me recibió sin preguntar nada."),("abuelo","Aquí hay casa para los dos, mijo. Y frijoles, también.")],
  acciones=[((1,.1),"yo",dict(emo="triste",pose="triste")),((2,0),"abuelo",dict(pose="explicar")),((2,.5),"yo",dict(emo="feliz",pose="idle"))]),
 dict(set="cuarto_abuelo",luz="dia",planos=pl((0,M(540)),((0,.35),P(540)),((1,0),D(540)),((1,.45),M(560))),actores=[dict(id="abuelo",x=540,pose="pensar",emo="duda",mira=(-.6,.2))],
  lineas=[(N,"Cuando yo tenía veintidós, empezó a olvidarse de cosas. Primero, las llaves."),(N,"Luego, la estufa prendida, toda la noche.")],
  acciones=[((0,.6),"abuelo",dict(pose="encoger",emo="culpa")),((1,.1),"abuelo",dict(pose="cabeza",emo="miedo"))],insertos=[dict(tipo="objeto",obj="llaves",de=(0,.68),a=(0,1),z=5,y=330,dx=520)]),
 dict(set="cuarto_abuelo",luz="noche",corte="zoom",musica="triste",planos=pl((0,G(540)),((1,0),P(330)),((1,.6),D(780)),((2,0),P(780))),actores=[dict(id="abuelo",x=320,emo="neutral"),dict(id="yo",x=790,f=-1,emo="neutral")],
  lineas=[(N,"Y una noche, me habló con el nombre de mi mamá."),("abuelo","¿Carmen? ¿Ya llegaste de la escuela, hija?"),("yo","Sí, papá. Ya llegué.",dict(pausa=.35,vel=.88))],
  acciones=[((1,0),"abuelo",dict(emo="feliz",pose="saludar")),((1,.5),"yo",dict(emo="triste")),((2,.2),"yo",dict(pose="corazon",lagrimas=True))]),
 dict(set="consultorio",luz="neutra",musica="intriga",planos=pl((0,G(560)),((0,.5),P(330)),((1,0),M(760))),actores=[dict(id="notario",ficha="doctor",x=780,f=-1,pose="explicar",emo="neutral",obj="papel"),dict(id="yo",x=320,emo="miedo",pose="cruzados")],
  lineas=[(N,"El doctor fue muy claro: ya no podía vivir sin alguien que lo cuidara."),(N,"Así que hice lo que haría cualquiera. Junté a mis tíos.")],acciones=[((0,.6),"yo",dict(emo="triste",pose="cabeza"))]),
 dict(set="sala",luz="tarde",musica="comico",planos=pl((0,G(540)),((1,0),P(270)),((1,.6),D(270)),((2,0),P(830)),((2,.55),M(540)),((3,0),G(540))),
  actores=[dict(id="norma",x=260,emo="culpa",pose="idle"),dict(id="yo",x=545,emo="neutral",pose="cruzados",mira=(-.8,0)),dict(id="raul",x=840,f=-1,emo="presumido",pose="cadera")],
  lineas=[(N,"Les pedí que nos turnáramos."),("norma","Ay, mijo, yo con los niños no puedo. Pero le mando muchos besos."),("raul","Yo pongo dinero. Cada mes, sin falta. Palabra de hombre."),(N,"Mandó dos meses.",dict(pausa=.3))],
  acciones=[((1,0),"norma",dict(pose="encoger")),((1,.7),"norma",dict(pose="corazon",emo="feliz")),((2,0),"raul",dict(pose="hablar",emo="feliz")),((2,0),"yo",dict(mira=(.9,0))),((2,.7),"raul",dict(pose="corazon")),((3,0),"yo",dict(mira=(0,0),emo="cansado"))],
  insertos=[dict(tipo="cifra",de=(3,.1),texto="2 MESES",z=190,y=900)],sacudir=[(3,.1)],cola=.5),
]
# ================= 2. LOS SIETE AÑOS =================
E+=[dict(set="cuarto_abuelo",luz="noche",musica="calido",planos=pl((0,G(540)),((0,.3),P(790)),((0,.65),P(560,860)),((1,0),M(660)),((1,.5),D(790))),muebles=[("sillon",540,1330)],
  actores=[dict(id="abuelo",x=540,sentado=True,emo="cansado"),dict(id="yo",x=800,f=-1,emo="cansado",pose="dar",obj="plato",capa=1)],
  lineas=[(N,"Dejé la universidad, y conseguí trabajo de noche. De día lo bañaba, le daba de comer."),(N,"Y lo calmaba, cuando no sabía dónde estaba.")],
  acciones=[((0,.75),"abuelo",dict(emo="feliz")),((1,0),"abuelo",dict(emo="miedo",pose="encoger")),((1,.2),"yo",dict(pose="corazon",obj=None,emo="feliz")),((1,.6),"abuelo",dict(emo="feliz",pose="idle"))]),
 dict(set="foco",corte="zoom",musica="tension",planos=pl((0,(540,890,1.13)),((1,0),(300,800,1.6)),((2,0),(780,800,1.6)),((2,.5),P(790))),actores=[dict(id="norma",x=290,emo="culpa",f=1),dict(id="raul",x=790,emo="presumido",f=-1,pose="cadera")],
  lineas=[(N,"Fueron siete años. ¿Sabes cuántas veces vinieron?"),(N,"Mi tía, cuatro."),(N,"Mi tío, una. Y fue para pedirle prestado.")],acciones=[((1,0),"norma",dict(pose="encoger")),((2,.4),"raul",dict(pose="dar",obj="dinero",emo="feliz"))],
  insertos=[dict(tipo="cifra",de=0,a=(0,.5),texto="7 AÑOS",z=230,y=560,sonido="golpe"),dict(tipo="cifra",de=(1,.3),a=(1,1),texto="4",z=330,y=520,dx=430),dict(tipo="cifra",de=(2,.12),a=(2,.45),texto="1",z=330,y=520,dx=-430)]),
]
# ================= 3. EL TELÉFONO =================
E+=[dict(set="foco",corte="zoom",musica="intriga",planos=pl((0,P(540)),((0,.5),D(540))),actores=[dict(id="yo",x=540,emo="culpa",mira=(0,0))],lineas=[(N,"Pero aquí viene la parte que casi nadie sabe.")],acciones=[((0,.4),"yo",dict(pose="cabeza"))]),
 dict(set="cuarto_abuelo",luz="tarde",musica="triste",planos=pl((0,G(540)),((0,.5),D(560,810)),((1,0),P(560,860)),((1,.6),M(420))),muebles=[("sillon",560,1330)],
  actores=[dict(id="abuelo",x=560,sentado=True,emo="neutral"),dict(id="yo",x=230,emo="neutral",capa=1)],
  lineas=[(N,"Mi abuelo sí preguntaba por ellos. Todas las tardes, a las seis, me pedía el teléfono."),("abuelo","Márcale a Norma, mijo. Nomás para oírla tantito.")],
  acciones=[((0,.5),"abuelo",dict(pose="telefono",obj="telefono",emo="feliz")),((1,.7),"yo",dict(emo="triste"))]),
 dict(set="cuarto_abuelo",luz="noche",corte="zoom",planos=pl((0,P(560,860)),((1,0),M(480)),((2,0),D(560,810)),((2,.6),G(540))),muebles=[("sillon",560,1330)],
  actores=[dict(id="abuelo",x=560,sentado=True,emo="feliz",pose="llamada",obj="telefono"),dict(id="yo",x=230,emo="neutral",capa=1)],
  lineas=[(N,"Al principio yo marcaba. Y sonaba, y sonaba."),("norma","Ahorita no puedo, papá. Luego te hablo."),(N,"Y luego, nunca era. Él se quedaba ahí, con el teléfono en la mano, hasta una hora.")],
  acciones=[((1,.6),"abuelo",dict(emo="triste")),((2,.2),"abuelo",dict(pose="telefono",mira=(0,.9))),((2,.4),"yo",dict(emo="triste",pose="triste"))],sonidos=[("tono",(0,.35)),("tono",(0,.8))]),
 dict(set="cuarto_abuelo",luz="noche",corte="zoom",musica="tension",planos=pl((0,D(560,810)),((0,.5),G(540)),((1,0),D(240)),((2,0),P(240)),((3,0),M(400)),((4,0),D(560,810))),muebles=[("sillon",560,1330)],
  actores=[dict(id="abuelo",x=560,sentado=True,emo="llanto",pose="llorar",lagrimas=True),dict(id="yo",x=230,emo="triste",capa=1)],
  lineas=[(N,"Una noche lo encontré llorando, sin hacer ruido."),(N,"Y ahí tomé una decisión: dejé de marcar."),(N,"Agarraba el teléfono, hacía como que marcaba, y le decía:"),("yo","No contestan, abuelo. Mañana les hablamos."),(N,"Así, tres años.",dict(pausa=.35))],
  acciones=[((1,.2),"yo",dict(emo="enojo",pose="enojo")),((2,0),"yo",dict(pose="llamada",obj="telefono",emo="culpa",mira=(.6,.3))),((2,0),"abuelo",dict(pose="idle",emo="triste",lagrimas=False)),((3,0),"yo",dict(pose="dar",mira=(.9,.2)))],sonidos=[("latido",(4,0))],cola=.6),
 dict(set="rayos",corte="zoom",musica="intriga",planos=pl((0,(540,950,1.2)),((1,0),(540,900,1.35))),actores=[dict(id="yo",x=540,y=1400,pose="encoger",emo="culpa",mira=(0,0))],
  lineas=[(N,"Párale aquí tantito. ¿Tú qué hubieras hecho?"),(N,"Escríbelo antes de seguir, porque ahorita vas a cambiar de opinión.")],insertos=[dict(tipo="cartel",de=(0,.4),lineas=["¿TÚ QUÉ","HUBIERAS HECHO?"],y=250,dx=-470),dict(tipo="cartel",de=(1,.1),lineas=["ESCRÍBELO","AHORITA"],y=250,dx=470,fondo="2E8C86",tinta="FFFFFF",giro=.04)]),
]
# ================= 4. EL TESTAMENTO =================
E+=[dict(set="notaria",luz="tarde",musica="comico",frente="mesa_notario",planos=pl((0,G(540)),((1,0),P(300)),((2,0),D(540)),((3,0),P(300)),((3,.6),D(300)),((4,0),G(540))),
  actores=[dict(id="abuelo",x=290,emo="feliz"),dict(id="yo",x=540,emo="neutral",mira=(-.8,0)),dict(id="notario",x=850,f=-1,emo="neutral",pose="cruzados")],
  lineas=[(N,"Un día de los buenos, de los que se acordaba de todo, me pidió que lo llevara al notario."),("abuelo","La casa es para el que se quedó."),("yo","Abuelo, eso nos va a traer problemas."),("abuelo","Los problemas ya los tengo, mijo. Se llaman Norma y Raúl."),(N,"El notario pidió un dictamen médico. Estaba lúcido. Y firmó.")],
  acciones=[((1,0),"abuelo",dict(pose="hablar",emo="presumido")),((2,0),"yo",dict(pose="cabeza",emo="miedo")),((3,0),"abuelo",dict(pose="explicar")),((3,.7),"abuelo",dict(emo="risa")),((3,.75),"notario",dict(emo="risa")),((4,.2),"yo",dict(pose="idle",emo="duda")),((4,.3),"notario",dict(emo="neutral",pose="dar",obj="papel"))]),
 dict(set="foco",corte="zoom",musica="tension",planos=pl((0,P(540)),((0,.5),D(540))),actores=[dict(id="yo",x=540,emo="miedo",pose="telefono",obj="papel",mira=(.2,.6))],lineas=[(N,"Yo no le dije nada a nadie. Y ese fue mi primer error.")],acciones=[((0,.5),"yo",dict(emo="culpa",mira=(0,0)))]),
 dict(set="cuarto_abuelo",luz="tarde",musica="triste",planos=pl((0,(560,930,1.2)),((0,.55),(900,800,1.9)),((1,0),(560,900,1.35))),muebles=[("sillon",560,1330)],lineas=[(N,"Murió un domingo, en su sillón, con el radio prendido."),(N,"Yo estaba en la cocina, haciéndole frijoles.",dict(pausa=.25,vel=.92))],cola=.7),
 dict(set="velorio",luz="neutra",planos=pl((0,G(540)),((0,.5),P(270)),((0,.75),P(820)),((1,0),G(540)),((2,0),P(820)),((2,.6),D(540,700,2.4))),
  actores=[dict(id="norma",x=260,emo="llanto",pose="llorar",lagrimas=True),dict(id="raul",x=830,f=-1,emo="llanto",pose="llorar",lagrimas=True),dict(id="yo",x=545,emo="triste",pose="triste",mira=(0,.6))],
  lineas=[(N,"En el velorio, mis tíos lloraron más que nadie."),(N,"Y a los nueve días, ya andaban preguntando por las escrituras."),("raul","Hay que vender. En tres partes iguales, como debe de ser.")],
  acciones=[((1,.1),"norma",dict(emo="duda",pose="cruzados",lagrimas=False)),((1,.1),"raul",dict(emo="presumido",pose="pensar",lagrimas=False)),((2,0),"raul",dict(pose="explicar")),((2,.6),"yo",dict(emo="enojo",mira=(.8,0)))]),
]
# ================= 5. LA LECTURA =================
E+=[dict(set="notaria",luz="neutra",musica="tension",frente="mesa_notario",planos=pl((0,G(540)),((1,0),P(540)),((1,.6),D(540)),((2,0),P(230)),((2,.5),P(860))),
  actores=[dict(id="notario",x=540,pose="telefono",obj="papel",emo="neutral",mira=(.3,.7)),dict(id="norma",x=210,emo="feliz"),dict(id="raul",x=880,f=-1,emo="presumido",pose="cadera")],
  lineas=[(N,"Entonces nos citó el notario."),("notario","La casa queda, completa, a nombre de su nieto."),(N,"Nadie respiró.",dict(pausa=.4))],
  acciones=[((1,.75),"norma",dict(emo="sorpresa",pose="sorpresa")),((1,.75),"raul",dict(emo="sorpresa",pose="idle"))],sonidos=[("latido",(2,0))],cola=.4),
 dict(set="notaria",luz="drama",corte="zoom",planos=pl((0,M(420)),((0,.4),D(300)),((1,0),G(540)),((1,.5),P(800))),actores=[dict(id="norma",x=300,pose="senalar",emo="enojo",obj="vaso"),dict(id="yo",x=810,f=-1,emo="neutral")],agua=((0,.93),770,640),
  lineas=[("norma","¡Lo tenías secuestrado! ¡Te aprovechaste de un viejo enfermo!"),("yo","¿Y ustedes dónde estuvieron siete años?",dict(pausa=.45))],
  acciones=[((0,.92),"norma",dict(obj=None,pose="enojo")),((0,.93),"yo",dict(emo="sorpresa",pose="sorpresa")),((1,0),"yo",dict(emo="enojo",pose="senalar")),((1,.6),"norma",dict(emo="culpa"))],sonidos=[("vaso",(0,.92))],sacudir=[(0,.93)],lineas_fx=[(0,.35)]),
 dict(set="notaria",luz="frio",corte="zoom",planos=pl((0,M(560)),((1,0),P(560)),((1,.45),D(560)),((1,.8),D(590,800,2.8))),actores=[dict(id="beto",x=560,emo="neutral")],
  lineas=[(N,"Y entonces habló mi primo Beto."),("beto","Yo sí vine. Hace dos años. Y grabé esto.")],acciones=[((1,.3),"beto",dict(pose="dar",emo="duda")),((1,.7),"beto",dict(obj="celular",pose="telefono"))],cola=.3),
 dict(set="cuarto_abuelo",luz="frio",corte="zoom",planos=pl((0,G(540)),((0,.4),D(560,810)),((1,0),P(240)),((1,.5),D(240)),((2,0),G(540))),muebles=[("sillon",560,1330)],
  actores=[dict(id="abuelo",x=560,sentado=True,emo="triste",pose="idle"),dict(id="yo",x=230,emo="cansado",pose="llamada",obj="telefono",capa=1)],
  lineas=[("abuelo","¿Ya le marcaste a Norma?"),("yo","No contestan, abuelo. Ya no te quieren hablar."),(N,"Y se oye clarito: yo nunca marqué.",dict(pausa=.3))],
  acciones=[((1,.7),"abuelo",dict(emo="llanto",lagrimas=True))],insertos=[dict(tipo="onda",de=0,y=130,sonido=None)],sonidos=[("latido",(2,.5))],cola=.5),
 dict(set="notaria",luz="drama",corte="zoom",musica="triste",planos=pl((0,P(400)),((1,0),D(400)),((2,0),D(400,660,3.0)),((2,.6),M(420))),actores=[dict(id="norma",x=400,emo="sorpresa",mira=(0,0))],
  lineas=[(N,"Mi tía se puso blanca. Yo pensé que iba a gritar. Pero no."),("norma","Ese día era mi cumpleaños.",dict(vel=.86,pausa=.3)),("norma","Yo estaba esperando que me marcara mi papá.",dict(vel=.86,pausa=.2))],
  acciones=[((0,.7),"norma",dict(emo="triste",pose="triste")),((2,.2),"norma",dict(pose="corazon",lagrimas=True)),((2,.8),"norma",dict(pose="llorar",emo="llanto"))],cola=.8),
 dict(set="notaria",luz="tarde",planos=pl((0,G(540)),((1,0),P(760)),((1,.6),D(760)),((2,0),P(300)),((2,.4),G(560))),actores=[dict(id="yo",x=300,emo="culpa",pose="triste",mira=(.8,0)),dict(id="novia",x=760,f=-1,emo="triste")],
  lineas=[(N,"Mi novia estaba ahí. Ella tampoco sabía."),("novia","Siete años juntos, y nunca me lo contaste."),(N,"Se levantó, y se fue. Y no supe qué decirle.")],acciones=[((1,0),"novia",dict(pose="corazon")),((1,.7),"novia",dict(lagrimas=True)),((2,.1),"novia",dict(x=1500,f=1,lagrimas=False)),((2,.6),"yo",dict(pose="cabeza"))]),
]
# ================= 6. LA LIBRETA =================
E+=[dict(set="cuarto_abuelo",luz="noche",musica="intriga",planos=pl((0,G(560)),((0,.55),P(560)),((1,0),D(590,800,2.6)),((1,.5),P(560))),actores=[dict(id="yo",x=560,emo="triste",pose="idle")],
  lineas=[(N,"Yo creí que ahí se acababa. Pero la semana pasada, arreglando su cuarto, encontré una libreta."),(N,"Cada tarde, a las seis, mi abuelo escribía lo mismo.")],acciones=[((0,.75),"yo",dict(pose="telefono",obj="libreta",emo="duda",mira=(.5,.6)))],insertos=[dict(tipo="objeto",obj="libreta",de=(0,.82),a=(0,1),z=4,y=520,dx=520)]),
 dict(set="cuarto_abuelo",luz="noche",corte="zoom",planos=pl((0,G(560)),((1,0),D(560))),actores=[dict(id="yo",x=560,emo="triste",pose="telefono",obj="libreta",mira=(.5,.6))],lineas=[("abuelo","Hoy tampoco contestaron.",dict(vel=.9)),(N,"Cientos de hojas. Así, todas. Menos la última.",dict(pausa=.3))],
  insertos=[dict(tipo="libreta",de=0,a=(1,.45),renglones=["Lunes. Hoy tampoco","contestaron.","Martes. Hoy tampoco","contestaron.","Miércoles. Hoy tampoco","contestaron."],leer=3.2,sonido=None)],acciones=[((1,.6),"yo",dict(emo="sorpresa",mira=(.3,.7)))],cola=.3),
 dict(set="cuarto_abuelo",luz="noche",corte="zoom",musica="triste",planos=pl((0,(560,900,1.3)),((3,0),D(560))),actores=[dict(id="yo",x=560,emo="llanto",pose="corazon",lagrimas=True)],
  lineas=[("abuelo","Mi nieto cree que no me doy cuenta de que no marca.",dict(vel=.88)),("abuelo","Lo hace para que no me duela.",dict(vel=.88)),("abuelo","No le digan que ya sé.",dict(vel=.84,pausa=.25)),(N,"Él sabía. Todo el tiempo, él sabía.",dict(pausa=.7,vel=.92))],
  insertos=[dict(tipo="libreta",de=0,a=(3,0),renglones=["Mi nieto cree que no","me doy cuenta de que","no marca.","Lo hace para que no","me duela.","","No le digan que ya sé."],leer=8.0,sonido=None)],cola=1.0),
 dict(set="foco",corte="zoom",musica="intriga",planos=pl((0,P(540)),((0,.5),D(540)),((1,0),G(540)),((1,.5),P(250))),actores=[dict(id="yo",x=540,emo="duda",pose="telefono",obj="libreta",mira=(0,0)),dict(id="norma",x=230,emo="triste",pose="triste",z=.9)],
  lineas=[(N,"No se la he enseñado a nadie. Porque si la enseño, gano."),(N,"Pero mi tía se va a quedar, para siempre, sabiendo que su papá escribió eso cientos de veces.")],acciones=[((1,.5),"norma",dict(lagrimas=True,emo="llanto"))]),
]
# ================= 7. EL VEREDICTO =================
E+=[dict(set="casa",luz="noche",planos=pl((0,(540,820,1.15)),((0,.5),(540,900,1.6)),((1,0),(300,900,1.8)),((1,.5),(780,900,1.8))),lineas=[(N,"Mi tío ya metió la demanda. Me ofrecen un trato: vender, y partir en tres."),(N,"Unos me dicen que me la gané. Otros, que le robé a mi abuelo sus últimas llamadas.")],
  insertos=[dict(tipo="cartel",de=(0,.55),a=(0,1),lineas=["¿VENDER Y","PARTIR EN TRES?"],y=330)]),
 dict(set="foco",corte="zoom",cola=.6,sin_subs=True,planos=pl((0,(540,900,1.17))),actores=[dict(id="norma",x=330,emo="triste",pose="idle",z=.8),dict(id="raul",x=500,emo="duda",pose="cruzados",z=.8),dict(id="yo",x=780,f=-1,emo="culpa",pose="idle",z=.8)],
  lineas=[(N,"Entonces, ¿quién tuvo la culpa? ¿Ellos, por no estar?"),(N,"¿O yo, por decidir por todos?")],acciones=[((0,.6),"raul",dict(pose="encoger")),((0,.6),"norma",dict(pose="encoger")),((1,.1),"yo",dict(pose="encoger"))],insertos=[dict(tipo="votos",de=0,ret=(2.6,5.0),a_txt="ELLOS",b_txt="YO")]),
 dict(set="rayos",corte="zoom",cola=1.4,planos=pl((0,(540,900,1.2))),actores=[dict(id="yo",x=540,y=1400,pose="dar",obj="libreta",emo="duda",mira=(0,0))],lineas=[(N,"Y dime otra cosa. La libreta, ¿la enseño, sí o no?"),(N,"Los leo a todos.")],
  insertos=[dict(tipo="cartel",de=(0,.3),lineas=["¿ENSEÑO","LA LIBRETA?"],y=280,dx=-480),dict(tipo="cartel",de=(0,.7),lineas=["SÍ / NO"],y=280,dx=480,fondo="2E8C86",tinta="FFFFFF",giro=.04)]),
]
EP["personajes"]["doctor"]=dict(EP["personajes"]["notario"],ropa=hx("F4F7F8"),detalle="botones",pelo="calvo",cpelo=hx("4A3327"))
EP["escenas"]=E
