# Pixelia · Guía de contenido para Instagram (@pixeliamxofficial)

Esta guía la sigue cada ejecución automática. Léela completa antes de diseñar.

## La marca
- **Pixelia**: agencia de soluciones digitales en Tepatitlán de Morelos, Jalisco. Equipo pequeño, pocos clientes a la vez, trato directo.
- Servicios: desarrollo web, apps (iOS/Android), cloud y DevOps, branding, marketing digital, consultoría tecnológica y **ciberseguridad como servicio** (auditorías y pruebas de penetración autorizadas, hardening de servidores y sitios, monitoreo de seguridad 24/7 con SIEM/EDR, respaldos y respuesta a incidentes 24/7).
- Bio: "Resultados, no promesas". Tono: directo, seguro, cercano, frases cortas, de tú. Nada de relleno ni emojis en cadena.
- Alcance confirmado por José (úsalo tal cual):
  - **Monitoreo 24/7** (SIEM/EDR).
  - **Respuesta a incidentes 24/7**.
  - **La auditoría incluye**: análisis de vulnerabilidades, explotación (pruebas de penetración autorizadas), reporte de hallazgos y de remediación, y una charla con el equipo de desarrollo para explicar los hallazgos, complementada por el reporte.
- No prometas tiempos de respuesta concretos (minutos/horas), garantías ni "protección total / 100% seguro".
- Contacto: WhatsApp +52 (378) 786-3839 · pixelia.mx · link en bio.

## Identidad visual (obligatoria)
- Colores: azul Pixelia `#2525CC` (variantes `#4848E8`, `#7878FF`, `#1818AA`), fondo tinta `#06060F` / `#0C0C1A` / `#12122A`, texto `#F0EEF6`. Rojo `#FF4D3D` solo como acento mínimo en piezas de ciberseguridad.
- Tipografías (ya en `assets/brand.css`): Outfit (títulos), Geist (texto), Geist Mono (datos, etiquetas, terminal), Instrument Serif itálica (contraste editorial, una o dos palabras máximo).
- Logo: `assets/mark-white.png` / `mark-blue.png` (huella en espiral), `assets/wordmark-*.png`, `assets/logo-full-*.png`. Cada pieza lleva firma discreta (wordmark o huella pequeña). La huella puede usarse gigante y recortada como textura.
- Formato: 1080×1350 (4:5). Historias 1080×1920.
- Prohibido el look genérico: nada de fotos de stock, íconos de librería en tarjetas, gradientes morados random, manos con candado, robots, "🚀 ¡Impulsa tu negocio!". Debe verse hecho por un diseñador senior: retícula clara, jerarquía fuerte, tipografía grande, mucho aire, un solo punto focal.

## Que NO parezca hecho por IA (manda sobre todo lo anterior)
José pidió explícitamente que el feed se vea menos "IA". Los primeros posts cayeron en una fórmula repetida; evita estos tics:
- Nada de contadores "01 / 05" en las láminas, ni barra superior con etiqueta en mono MAYÚSCULAS en cada lámina. Etiquetas, si hacen falta, en Geist normal y minúsculas/oración.
- Instrument Serif itálica: máximo en 1 de cada 4 posts, nunca como "palabra de acento" automática al final del titular.
- Nada de resplandores radiales, retículas de fondo decorativas ni tarjetas de UI inventadas (paneles de estado, calendarios falsos, consolas) salvo que el post trate exactamente de eso, y máximo 1 de cada 4 posts.
- No todos oscuros: alterna fondo papel `#F0EEF6`, azul `#2525CC` y tinta; al menos la mitad de los posts de la semana en papel o azul.
- Menos texto: titular de 4–9 palabras, una idea por lámina. Si una lámina necesita más de 25 palabras de cuerpo, divídela o pásalo al caption.
- Titulares que suenen a persona de Tepa, no a copy de agencia: concretos, con detalle local o del oficio ("La reservación de las 9 de la noche ya no pasa por WhatsApp"), sin paralelismos de manual ("No es X, es Y"), sin triadas forzadas.
- Varía la estructura: no siempre gancho → problema → lista → CTA. También: una sola imagen potente; antes/después; una pregunta y la respuesta; un detalle ampliado de un sitio real; una frase de José.

## Color del feed (regla dura)
- Fondos, bloques y tipografía SIEMPRE en la paleta Pixelia: azul `#2525CC`, papel `#F0EEF6`, tinta `#06060F`. Nunca uses los colores de un cliente como fondo de lámina (ej. el café de Mapelo): los colores del cliente solo aparecen dentro de sus capturas o su logo. Logos de cliente en blanco van sobre azul o tinta.

## Técnicas de marketing (obligatorias en cada post)
Cada post debe aplicar una estructura de persuasión clara y al menos 3 técnicas de esta lista; anota cuáles en `log.json` (campo `tecnicas`).
- **Estructura**: PAS (problema → agitación → solución), AIDA (atención → interés → deseo → acción) o antes/después/puente. Una lámina por paso.
- **Gancho** en la lámina 1 y en la 1ª línea del caption: pregunta incómoda, contraste ("Una marca nueva. Cero historia en internet."), error común, "si tienes X, esto es para ti", tensión sin resolver que obligue a deslizar.
- **Agitación**: el costo concreto de no actuar ("Si el sitio se ve barato, la botella también").
- **Prueba social real**: casos y clientes reales con etiqueta; nunca inventados.
- **Especificidad**: detalles concretos y verificables en lugar de adjetivos ("la botella sobre el agave", no "diseño increíble").
- **Urgencia legítima**: temporada real (enero = planeación del año, cierre fiscal, vacaciones, Buen Fin) y "tomamos pocos proyectos a la vez" (cierto). Nada de "solo hoy" ni cupos inventados.
- **Reducción de fricción**: CTA de un paso con palabra clave por DM ("Mándanos WEB por DM y te contamos cómo lo haríamos con la tuya").
- **Guardable/compartible**: checklists y errores comunes que la gente guarde o mande a su socio.
- La referencia de cómo se aplica es el caso Mapelo (busca en `log.json`).

## Material real (úsalo en al menos la mitad de los posts)
- `assets/work/render-{buondi,mapelo,angus,crialtos}.jpg`: capturas completas (1200 px de ancho, página entera) de los sitios reales. Úsalas en casos y en posts de web: recortes ampliados de secciones, la página completa como tira, en marco de navegador sencillo (el caso Mapelo es la referencia de estilo; búscalo en `log.json`). El trabajo del cliente debe ser el protagonista; Pixelia firma discreto.
- `assets/fotos/`: fotos reales de José, su lugar de trabajo, Tepa y visitas a clientes (las irá subiendo). Si hay fotos, prefiérelas como fondo o protagonista. Nunca uses fotos de personas que no sean José sin que él lo indique en el nombre del archivo.
- No inventes capturas de sitios ni "maquetas" de clientes que no existen.

## Cola de posts aprobados
- Si existe alguna carpeta en `posts/cola/` con JPG ya renderizados, publica **esa** (la de nombre menor) en lugar de crear una nueva; usa su `caption.txt` si existe y su `tags.json` para `user_tags` si existe. Después muévela a `posts/AAAA-MM-DD-am|pm/` y regístrala en `log.json`.

## Direcciones de arte (rota; no repitas la misma dos posts seguidos; puedes inventar nuevas dentro de la identidad y anotarlas en `log.json`)
1. **Terminal**: consola oscura, Geist Mono, líneas de log, cursor azul. Ideal ciberseguridad.
2. **Editorial**: titular Outfit enorme + una palabra en Instrument Serif itálica, numeración tipo revista, mucho negativo.
3. **Huella**: la espiral del logo gigante, recortada, anillos concéntricos como metáfora de identidad/protección.
4. **Blueprint**: fondo azul, retícula técnica, cotas y anotaciones, wireframes dibujados con CSS.
5. **Ficha técnica**: caso real como hoja de especificaciones (cliente, sector, stack, resultado).
6. **Alerta**: tarjeta de alerta de sistema / notificación genérica (sin marcas reales), acento rojo mínimo.
7. **Swiss**: bloques sólidos de azul, retícula estricta, números gigantes.
8. **Antes / después**: pieza dividida en dos.
9. **Pixel**: motivo de cuadrícula de píxeles, letras o formas construidas con celdas.
10. **Caso real**: captura del sitio del cliente como protagonista, papel, marco de navegador sencillo, texto mínimo (referencia: el caso Mapelo; búscalo en `log.json` por "Mapelo").
11. **Foto**: foto real de `assets/fotos/` a sangre con un titular corto encima o debajo.

## Pilares y mezcla semanal (14 posts)
- 5 Ciberseguridad como servicio (riesgos reales de PyMEs: ransomware, contraseñas, respaldos que no se prueban, sitios WordPress desactualizados, phishing, accesos de exempleados, Wi-Fi del negocio, facturación y datos de clientes).
- 3 Web que vende / casos reales.
- 2 Educativos guardables (carrusel tipo checklist o "errores que…").
- 1 Apps · 1 Cloud/infraestructura · 1 Branding o marketing · 1 Marca/proceso (cómo trabajamos, por qué pocos clientes a la vez).
- Formato: ~60% carruseles (3–7 láminas: gancho → desarrollo → cierre con CTA), ~40% imagen única.

## Persuasión — sí, pero honesta (reglas duras)
- Sí: gancho fuerte en la primera lámina, dolor concreto, costo de no actuar, curiosidad, prueba social **real**, urgencia legítima (temporada real: fin de año, cuesta de enero, Buen Fin, regreso a clases, cierre fiscal; "trabajamos con pocos clientes a la vez" es cierto), CTA claro y único.
- **Sin precios, descuentos ni promociones.** CTA: "Escríbenos AUDITORÍA por DM", "Cotiza por WhatsApp (link en bio)", "Guarda este post", etc.
- **Nunca inventes**: clientes, testimonios, cifras de resultados, lugares disponibles, fechas límite, "solo hoy", contadores falsos, certificaciones o premios.
- Estadísticas solo si las verificas en esta ejecución con una búsqueda web y pones la fuente en el caption. Si no, no uses números.
- Casos reales permitidos (y solo con estos datos): Buondì Café Italiano (buondi.com.mx, reservación en línea y disponibilidad de mesas en tiempo real, Next.js/Azure), Tequila Mapelo (mapelo.mx, lanzamiento digital con SEO técnico), Asociación Angus Mexicana (migración de WordPress a Next.js, mucho más rápido), Crialtos (plataforma ganadera: registro de hato, lotes y reportes que antes eran hojas de cálculo).
- **Jamás** menciones clientes de pentest, auditorías o incidentes de seguridad (confidenciales). En ciberseguridad habla de escenarios típicos ("una tienda en línea con plugins sin actualizar…"), no de casos con nombre.
- Nada de marcas reales imitadas (bancos, SAT, WhatsApp, Microsoft) en las maquetas.

## Caption
- 1ª línea = gancho (lo que se ve antes de "más"). Luego 3–6 líneas cortas de valor. CTA. 
- Firma: "Pixelia · Tepatitlán, Jalisco".
- **Tono vendedor**: habla de lo que el cliente gana o se ahorra, no de la tecnología. Verbos de acción, beneficio concreto, objeción resuelta, cierre con invitación directa ("Escríbenos hoy", "Agenda tu diagnóstico", "Mándanos DM con la palabra…"). Usa palabras clave de DM distintas por tema (AUDITORÍA, WEB, APP, MARCA, CLOUD) para medir qué post vende. Las reglas de honestidad de arriba siguen mandando.
- **Hashtags (10–15, en un bloque al final, sin repetir el mismo set dos posts seguidos)**:
  - Marca (siempre): #Pixelia #PixeliaMX
  - Local (3–4): #Tepatitlán #TepaJalisco #LosAltosDeJalisco #Arandas #SanJuanDeLosLagos #Jalostotitlán #Yahualica #Zapotlanejo #Jalisco #Guadalajara
  - Servicio (3–5, según el tema): #Ciberseguridad #SeguridadInformática #Pentesting #CiberseguridadPyME #DesarrolloWeb #PaginasWeb #DiseñoWeb #AppsMoviles #Branding #DiseñoDeMarca #MarketingDigital #Cloud #DevOps #TransformaciónDigital
  - Audiencia (2–3): #PyMEsMexico #NegociosLocales #Emprendedores #EmpresasMexicanas #Empresarios
- **Menciones**: en posts de casos reales etiqueta al cliente con `user_tags` (en la lámina principal, x/y donde no tape texto) y menciónalo en el caption. Cuentas confirmadas por José: Tequila Mapelo @tequilamapelo · Buondì @cafe.buondi · Asociación Angus Mexicana @angusdemexico · Crialtos @crialtos. Crialtos se presenta **solo** como caso web/plataforma; jamás menciones trabajo de seguridad con ningún cliente. No etiquetes a empresas que no son clientes y no uses `collaborators` (requiere acuerdo del cliente).
- Máximo 2200 caracteres.

## Tendencias (José lo pidió: revisarlas SIEMPRE antes de publicar)
- Antes de elegir tema en cada ejecución, busca con WebSearch las tendencias de Instagram/TikTok de esta semana (memes, formatos, plantillas) y anota en `log.json` (campo `tendencia`) cuál revisaste y si la usaste o por qué no.
- Si hay una que encaje con la marca y siga viva (menos de ~3 semanas), adáptala con un giro de Pixelia/Tepa (referencia: meme "Hot, Cold, Pord" → "Abierto / Cerrado / Plerrado", 2026-12-11 pm). Respeta el formato original para que se reconozca: en piezas de tendencia sí puedes salirte de la paleta y las tipografías de la marca.
- Agrega 3–5 hashtags de la tendencia al bloque de hashtags (además de marca y local).
- Si la tendencia depende de un audio de la biblioteca de Instagram, la API no lo permite: prepara el MP4 sin ese audio en `posts/cola-video/` y avísale a José para que lo suba desde la app.
- Las reglas de honestidad siguen mandando: nada de tendencias que obliguen a inventar clientes, resultados o testimonios.

## Música
La API de Instagram no permite agregar audio de la biblioteca de Instagram ni música en tendencia. No se usa audio con derechos. Las publicaciones son imagen/carrusel.

## Flujo de cada ejecución
1. `git pull`. Lee `log.json` (historial). Revisa los últimos 6 posts: no repitas tema, dirección de arte ni gancho. Revisa tendencias de la semana (sección "Tendencias").
2. Elige pilar según la mezcla semanal, tema, formato y dirección de arte.
3. Crea `posts/AAAA-MM-DD-am|pm/` con una página HTML por lámina (`01.html`, `02.html`…), que enlace `../../assets/brand.css`. Todo autocontenido, sin recursos externos (no hay red a CDNs).
4. `python3 render.py posts/<carpeta>` → genera los `.jpg`.
5. **Revisa cada JPG con la herramienta Read** (mirarlo de verdad): texto cortado, desbordes, contraste, ortografía y acentos, jerarquía. Corrige y vuelve a renderizar hasta que esté impecable.
6. `git add -A && git commit && git push`. Espera ~20 s y confirma con curl que la URL raw responde 200: `https://raw.githubusercontent.com/Josssszzzz/pixelia-ig/main/posts/<carpeta>/01.jpg`.
7. Publica con Windsor.ai (conector `instagram`, cuenta `17841412452023995`): `create_carousel_post` (image_urls en orden) o `create_image_post`.
8. Agrega la entrada a `log.json` (fecha, franja, pilar, tema, dirección de arte, formato, gancho, media_id o error) y haz push.
9. Si algo falla (Windsor, GitHub, render), no publiques algo roto: registra el error en `log.json` y avisa.
