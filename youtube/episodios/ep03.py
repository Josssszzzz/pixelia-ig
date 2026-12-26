# Short sacado del video largo L01
import runpy,copy,os
_L=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../largos/L01.py"));L=_L["EP"];P,D,N="",_L["D"],"n";P=_L["P"];pl=_L["pl"]
e=lambda i,**k:dict(copy.deepcopy(L["escenas"][i]),**k)
EP=dict(titulo="La grabación que destruyó a mi familia #shorts",ph=True,personajes=L["personajes"],escenas=[
 e(0),
 dict(set="casa",luz="tarde",corte="zoom",planos=pl((0,(540,820,1.15)),((0,.5),(540,900,1.7))),lineas=[(N,"Me dejó su casa a mí. Y todos dicen que se la robé.")],insertos=[dict(tipo="cifra",de=(0,.15),texto="$3,000,000",z=170,y=420)]),
 e(13),e(15),e(17),
 e(25),e(26),e(27),
 dict(set="foco",corte="zoom",musica="intriga",cola=1.6,sin_subs=True,camara=[(0,540,960,1.0),("fin",540,960,1.0)],
  actores=[dict(id="norma",x=290,y=1310,z=.86,emo="triste",pose="idle"),dict(id="yo",x=790,y=1310,z=.86,f=-1,emo="culpa",pose="telefono",obj="libreta")],
  lineas=[(N,"Y falta lo que encontré en su libreta. Está completo en el canal."),(N,"¿Quién tuvo la culpa? ¿Ellos, o yo?")],acciones=[((1,.2),"norma",dict(pose="encoger")),((1,.5),"yo",dict(pose="encoger",obj=None))],
  insertos=[dict(tipo="votos",de=0,ret=(4.6,5.3),a_txt="ELLOS",b_txt="YO")])])

EP["escenas"][2]["insertos"][0].update(y=330,z=200)
