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
  - Perro: ficha con `perro=1` (`piel`, `cpelo` manchas, `collar`, `flaco`, `mecate`); usa `emo`, `sentado`, pose `dar` = da la pata; `correa=[(persona, perro)]` en la escena. `muebles=[(nombre, x, y[, marca en que desaparece])]`. Sonidos nuevos: ladrido, rasgar. Ver ep04.py.
  - **marca** = segundos, `(línea, fracción)` o `"fin"`.
- La última escena siempre es `foco` con inserto `votos` (`a_txt`, `b_txt`, máx. 9 letras), `cola=1.9` y `sin_subs=True`.

- De ep05: sets `pasteleria`, `jardin_boda`, `panteon`; frente `mostrador`; muebles `lapida`, `pastel`, `mesa_boda`; objetos `caja`, `pastel`; pose `cargar`; ficha `vestido`, `velo`, `detalle="traje"`. El `pastel` y la `lapida` dicen LAURA: cambiar el texto si se reutilizan.
- De ep06: sets `bodega`, `bodega_posada`, `estacionamiento`; muebles `moto`, `coche`, `interior`, `urna`; frente `coche` con mueble `interior` para ver a alguien dentro (actor en x=465, y=1310, z=.66, sentado); objetos `papelito` (dice PATY), `bolsa`; `detalle="navidad"`.
- De ep07: sets `abarrotes`, `empeno`, `empeno_calle`, `costura`; frentes `barra`, `ventanilla` (persona detrás en x=850), `cobija` (con mueble `catre`); muebles `maquina`, `mesa_costura`, `maq_vitrina`, `maq_regalo`; objetos `sobre_tanda` y `sobre_periodico` (dicen LUPE), `boleta`, `tijeras`; ficha `mojado=1`. Con un personaje en x=330 y otro en x=850, centrar la cámara en x≈510 y zoom máximo 1.1; para acercarse a uno solo, 1.45 o más. La voz de `mujer`/`narrador` pronuncia raro "comadre cose".
- De ep08: sets `aula`, `aula_examen` (con compañeros al fondo), `pasillo_escuela` (salones 3 y 4); mueble `silla`; frentes `pupitre` (persona sentada en x=290), `pupitres` (x=290 y 790), `mesa_libros` (x=440); objetos `mochila`, `acordeon`, `examen`, `examen9`, `papel_carmen1` y `papel_carmen` (dicen CARMEN y TOÑO). La voz `hombre` se come la primera consonante si la línea empieza con "Le" o "Llegó": empezar con "Yo" o "Y". Un `objeto` gigante sobre alguien sentado: y≈320, z≤3.4 y cámara en y≈850 para no tapar la cara.
- De ep09: sets `puerta_corte` (casa partida: adentro x≈250, afuera x≈830, para hablar a través de la puerta), `recibidor`, `fachada`, `fachada_abierta`, `fonda`, `muelle`, `recamara_dia`; frentes `estufa`, `mesa_uvas`; muebles `maleta` (sirve de asiento), `cama_maleta`; objetos `maleta`, `boleto` (dice VERACRUZ), `ultrasonido`, `uvas`; ficha `gorrito=hx(...)`; actor `obj2` = objeto en la otra mano. En la escena: `cohetes=[(x,y,tamaño,fase)]` (fuegos artificiales) y `desliza=[(objeto,marca0,marca1,x0,x1,y,escala[,marca en que desaparece])]`. `sala` tiene ventana de noche. La voz `mujer` se come el inicio de "De viaje" y "¿O yo": empezar con otra palabra.
- De ep10: sets `taqueria`, `taqueria_fiesta`, `taller`, `depto` (puerta cerrada a la derecha, ventana de día), `cuarto_sillas`; frente `barra_tacos` (personas en x=290 y 790); mueble `silla_sol` (persona sentada en el mismo x, y=1330); objeto `cuentota` (se desenrolla entre los segundos 1.2 y 2.6 de la escena); ficha `detalle="overol"`. La voz `narrador` se come el inicio de "Eran" y "¿O fui yo" (se oye "No fui yo"): usar "¿O más bien yo".
- De ep11: sets `sala_papa` y `sala_papa_vacia` (con la huella del sillón), `tianguis`, `azotea`; muebles `sillon_papa`, `sillon_rx` (radiografía con billetes; va antes de `sillon_papa`, que desaparece con su marca), `sillon_tapizado`, `cubeta`; `libreta` acepta `z` (tamaño de letra). La voz se come el inicio de "El día", "En diciembre" y "¿Y mi": anteponer otra palabra.
- Para transcribir, pasar el audio a faster-whisper como arreglo de numpy (ffmpeg a f32le 16 kHz); abrir el mp4 directo falla con la versión actual de `av`.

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
- **Desde el 2 ene 2027** Windsor respondió: plan gratis = **1 subida por SEMANA** (se reinicia el lunes a medianoche del Pacífico, 2 am de México), no por día. Además `get_data` está pausado porque hay 2 cuentas conectadas (Instagram y YouTube) y el plan gratis permite 1: para ver qué se subió, usar `get_action_history` (no muestra lo que José sube a mano). Si José contrata el plan Basic, borrar esta nota.
- El plan actual de Windsor permite **1 subida al día** (se reinicia a medianoche del Pacífico, 1 a 2 am de México). Nunca intentar dos.
- Si `historial.json` tiene una entrada con `estado: "en cola"`, ese día se sube esa (usar su `url`; si ya no responde, volver a producirla con `motor.py` y `publicar.sh`) y no se crea otra. Al subirla: poner `fecha` y `video_id`, quitar `estado` y `url`.
- **Antes de subir un episodio en cola**, consultar los títulos del canal (Windsor `get_data`, connector `youtube`, campos `video` y `video_title`, `last_7dT`). José a veces lo sube a mano: si ya está, NO subirlo otra vez; poner su `video_id` y fecha real, quitar `estado` y `url`, y crear y subir una historia nueva ese día.

## Video largo (horizontal) y su Short
- Archivo `largos/LNN.py` con `formato="largo"` (1920x1080) y `ph=True`; ver L01.py. De 4 a 7 minutos (700 a 1200 palabras). Los subtítulos y encuadres se ajustan solos.
- **Primeros 30 s: 15 a 20 cortes.** Adelanta las 4 o 5 imágenes más fuertes de la historia sin explicarlas; luego la `tarjeta` con el título del caso (diseño propio del canal, nunca copiar la marca ni la interfaz de Reddit).
- `planos=[(marca,x,y,zoom)]` hace cortes secos. Encuadres listos en L01: `G` general, `M` medio, `P` primer plano, `D` detalle. Cambiar de plano cada 1 a 2 s en el gancho y cada 3 a 5 s después; cortar siempre a quien habla o a quien reacciona.
- Un giro nuevo cada 45 a 60 s, una pausa para que el público opine a la mitad, y un segundo giro grande cerca del final. Terminar con dos preguntas.
- Insertos nuevos: `tarjeta`, `onda` (grabación), `objeto`, `libreta`; `muebles`, `agua`; en largos `dx` los mueve a un lado para no tapar caras.
- Short del largo: `episodios/epNN.py` que reutiliza escenas de `largos/LNN.py` (ver ep03.py). Se entiende solo, se guarda un giro y manda al video completo. 55 a 80 s.
- Miniatura 1280x720 en `miniaturas/` (ver miniaturas/L01.py): dos personajes con emoción fuerte y máximo 7 palabras. Se pone con Windsor `youtube_update_video_thumbnail` después de subir.
- El largo tarda unos 10 min en dibujarse: correrlo por partes (`todo 0 1 2 ...`) o en segundo plano y esperar a que termine.
- Orden de la cola: de arriba hacia abajo, 1 por día mientras no cambie el plan de Windsor.
