# ¿Quién tuvo la culpa? — guía del canal

Shorts diarios de historias de ficción con dilema moral. Dueño: José. Canal de YouTube separado de Pixelia: **no mencionar Pixelia ni a José**.
Cuenta de Windsor: conector `youtube`, account `262338`.

## Historia (lo más importante)
- **Original.** Estilo "¿soy el malo?" de Reddit, pero inventada. Nunca copiar ni parafrasear una publicación real.
- Español de México, natural y hablado. Frases cortas. Primera persona. 60 a 100 segundos (170 a 260 palabras).
- Estructura: 1) gancho en los primeros 3 s con lo más fuerte del final, sin explicarlo; 2) contexto mínimo; 3) escalada con diálogo actuado; 4) lo que hizo el narrador; 5) **giro** que cambia quién parece el malo; 6) pregunta final con dos opciones. Los dos lados deben tener algo de razón.
- Cada escena debe avanzar la historia o dar una sorpresa. Mínimo 4 líneas de diálogo de personajes, no solo narrador.
- Alternar temas: pareja, familia, trabajo, vecinos, amigos, dinero, bodas, escuela/universidad (adultos), compadres, mascotas. No repetir tema de los últimos 3 ni premisa de `historial.json`.
- Congruencia: revisar cifras, tiempos y quién sabe qué.
- Sin personas ni marcas reales, sin política ni religión, sin contenido sexual, sin violencia gráfica, sin suicidio ni autolesión, sin burlas por origen, cuerpo, discapacidad u orientación. Nada peligroso que se pueda imitar.

## Animación (que no se vea genérica)
- 10 a 14 escenas; cambiar de escenario, encuadre o luz en cada una. Ninguna escena de más de ~7 s sin que algo cambie.
- Los personajes **actúan**: caminan, reaccionan mientras el otro habla, cambian de pose y emoción dentro de la escena.
- Diseñar personajes nuevos por historia (ropa, pelo, tono de piel, complexión, accesorios). El narrador también cambia entre episodios.
- **En cada episodio agregar al menos un escenario u objeto nuevo** a `sets.py` / `rig.py` que la historia necesite (coche, boda, tienda, hospital, perro...). Así la biblioteca crece y no se repite.
- Insertos con intención (mensajes, listas, carteles), 3 a 5 por video, y que no tapen caras. Subtítulos en y=1500: no poner nada importante ahí ni debajo de y=1600.

## Formato del episodio (`episodios/epNN.py`, ver ep02.py)
`EP = dict(titulo, personajes={id: ficha}, escenas=[...])`
- **ficha**: `voz` (narrador, hombre, grave, joven, mujer, senora, chica), `piel`, `cpelo`, `ropa`, `pant` con `hx("RRGGBB")`; `pelo` corto/largo/chongo/cola/rizado/calvo/gorra; `detalle` sudadera/mandil/corbata/rayas/botones; `falda, lentes, bigote, barba, arrugas, aretes, pestanas`=1; `alto, ancho` (~0.85 a 1.25); `manga="corta"`; `fase` distinto por personaje. El narrador va dos veces: `n` (voz en off, no se dibuja) y `yo` (en pantalla, habla en diálogos).
- **escena**: `set` (ver SETS), `luz` (ver LUZ), `musica` intriga/comico/tension/triste (se mantiene hasta que cambie), `corte` barrido/zoom, `frente` mesa/escritorio, `fx` lluvia/nieve, `cola` segundos extra al final.
  - `lineas=[(id, texto, {pausa, vel, decir})]`: `decir` sirve para corregir pronunciación.
  - `actores=[dict(id, x, y=1330, f=1 derecha / -1 izquierda, pose, emo, mira, obj, z, capa)]`. x visible: 150 a 930; fuera de cuadro: -150 / 1250.
  - `acciones=[(marca, id, {cambios})]`; cambiar `x` hace que camine.
  - `camara=[(marca, x, y, zoom), ...]`: con 2 o más personajes, zoom máximo ~1.2.
  - `insertos`: tipos celular, lista, cifra, cartel, piensa, votos, con `de` y `a`. `sacudir`, `lineas_fx`: marcas. `sonidos=[(nombre, marca)]`: barrido, pop, mensaje, golpe, puerta, latido, error.
  - **marca** = segundos, `(línea, fracción)` o `"fin"`.
- La última escena siempre es `foco` con inserto `votos` (`a_txt`, `b_txt`, máx. 9 letras), `cola=1.9` y `sin_subs=True`.

## Producir
```
pip install --break-system-packages -r requirements.txt
cd youtube && export PYTHONPATH=.
python3 motor.py episodios/epNN.py audio   # voz y tiempos (baja las voces la primera vez)
python3 motor.py episodios/epNN.py hoja    # /tmp/epNN/hoja.png: 3 cuadros por escena
python3 motor.py episodios/epNN.py todo    # /tmp/epNN/epNN.mp4 (unos 2 a 4 min; timeout de 10 min)
python3 motor.py episodios/epNN.py todo 3 5  # solo rehace esas escenas y vuelve a unir
```
Si cambia una línea, volver a correr `audio` y luego `todo`.

## Revisión antes de subir
1. Ver `hoja.png` completa: caras cortadas, objetos encimados, texto cortado, personajes fuera de cuadro, escenas iguales.
2. Transcribir el video final con faster-whisper y comparar con el guion; corregir con `decir` lo que se entienda mal.
3. Duración entre 60 y 110 s, con audio y 1080x1920.
4. Preguntarse: ¿el gancho detiene el dedo?, ¿el giro sorprende?, ¿la gente discutiría? Si no, reescribir.

## Subir
1. El video va en la rama `youtube-videos` (solo el más reciente, sin historial, para no inflar el repo): `bash publicar.sh /tmp/epNN/epNN.mp4 epNN.mp4` imprime la URL pública.
2. Windsor `youtube_upload_video`: `privacy_status="private"`, `publish_at` = hoy a las 19:00 `-06:00`, `made_for_kids=false`, `category_id="24"`.
3. Título: máx. 70 caracteres, con intriga y sin mentir, terminando en `#shorts`. Descripción: pregunta para votar + "Historia de ficción narrada con voz generada por IA." + 3 hashtags.
4. Anotar en `historial.json` y hacer push a `main`.

## Límite y cola
- El plan actual de Windsor permite **1 subida al día** (se reinicia a medianoche del Pacífico, 1 a 2 am de México). Nunca intentar dos.
- Si `historial.json` tiene una entrada con `estado: "en cola"`, ese día se sube esa (usar su `url`; si ya no responde, volver a producirla con `motor.py` y `publicar.sh`) y no se crea otra. Al subirla: poner `fecha` y `video_id`, quitar `estado` y `url`.
- **Antes de subir un episodio en cola**, consultar los títulos del canal (Windsor `get_data`, connector `youtube`, campos `video` y `video_title`, `last_7dT`). José a veces lo sube a mano: si ya está, NO subirlo otra vez; poner su `video_id` y fecha real, quitar `estado` y `url`, y crear y subir una historia nueva ese día.
