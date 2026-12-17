# El look collage (scrapbook)

Traído de `/editar-reel-mira` (reel "cómo venimos", diciembre 2026). Estímulo visual todo el tiempo, recursos
reales de Pinterest, animaciones hechas a mano, y que **no se note que lo editó una IA**. Usalo cuando la persona
pida el look collage o scrapbook, o "más estímulo", "que no se note IA". Mientras se usa, este archivo le gana a
`estilo.md` y `animaciones.md` donde choquen (movimiento, destacados, píldoras, íconos animados).

No es lo mismo que el preset **Collage** del estudio (`frame`: el video en una ventana sobre un fondo de color):
se pueden combinar, pero son cosas distintas.

## La idea
Un scrapbook editorial en movimiento. Quien habla es la voz del reel, pero en pantalla se la ve poco: **más o
menos un tercio del tiempo** (el gancho, los momentos de confianza y el CTA). El resto son cortes a pantalla
completa con collages de recortes reales, grabaciones de pantalla, b-roll propio y, a veces, su personaje.

## Reglas que no se negocian
1. **Nunca más de 1.5 s sin algo nuevo en pantalla.** Un papel que cae, una palabra que se escribe, una personita,
   un corte, un video que se mueve. Los subtítulos solos no cuentan. Se verifica con `scripts/gaps.py` antes de
   mostrar cada versión.
2. **Nada que se vea hecho por IA:** sin push-ins ni zooms animados de cámara, sin píldoras en los destacados
   (destacado = color o solo más grande, sin caja ni píldora), sin rebotes con easing, sin íconos ni stickers
   dibujados por vos (SVG propios), sin emojis, sin pops, dings ni whooshes.
3. **Recursos reales, no generados:** papeles, cintas, chinches, polaroids, telas y fondos salen de Pinterest
   (o de la biblioteca de la skill, que ya los tiene). Las personitas ilustradas, también.
4. **Nada sobre la cara.** Los recortes que conviven con quien habla van arriba (y 220-600) o a los costados;
   la cara, la boca y el mentón quedan libres. Si el cierre la tapa, sacale el zoom a esa toma.
5. Nada flúo (paleta frambuesa, terracota, lavanda, mostaza, salvia, azules).
6. Que no se repita un recurso: no abuses de los post-its (solo clavados en un corcho, una o dos veces). Variá
   entre papel roto, sobre con lacre, polaroid, hoja cuadriculada, calendario, personitas, cinta.

## Movimiento: stop-motion, no easing
- Cada recorte **aterriza en dos cuadros a mano**: aparece 2.5° de más, 3.5 % más grande y 14 px más arriba, y
  0.067 s después queda en su lugar. Sin `back.out`, sin rebote (`collage.py` lo hace solo; `jolt: 0` para algo
  que no se mueve al caer, como una chinche).
- Para algo que flota (logos, íconos): `float: 12` (px de vaivén), `until` (segundos) y `phase` para desfasar varios.
  Se mueve en pasos de 8 cuadros por segundo, no con easing, así sigue pareciendo stop-motion.
- El texto a mano (Caveat Bold, negro o azul `#2A5B98`) **se escribe letra por letra** con sonido de lápiz.
- Tachados y círculos de marcador se dibujan (`line`, `ring`), en negro o azul.
- Los únicos movimientos de cámara permitidos son los que cuentan algo: el paneo fuerte sobre un comentario real,
  el scroll de un calendario o de una rueda de meses.

## Recursos y cuándo usarlos
| Lo que se dice | Recurso |
|---|---|
| Gancho con una fecha o un plazo ("tengo 54 días") | Grabación real del calendario del iPhone **encima de quien habla** con `blend: "screen"` y `opacity: 0.9` (el negro desaparece y los números flotan) |
| "Hace un mes", "en octubre" | Rueda de meses (`assets/fx/meses.*`): fondo negro, meses en mayúscula que scrollean y frenan en el mes, flecha, bordes desenfocados. Ajustá el mes de inicio y de llegada en el `.js` |
| Una cifra que se propuso o se consiguió | Fondo de Pinterest con objeto (el teléfono naranja con el globo) y la cifra escrita a mano adentro del globo |
| "X personas", comunidad, waitlist | Personitas ilustradas (`lib/personitas/`) que aparecen de a una, cada ~0.1 s, en filas que no salgan del cuadro |
| Cuentas, ritmo, metas | Hoja cuadriculada con papel roto clavado con chinche, la cuenta a mano y personitas que se suman |
| "Las N cosas que aprendí" | Corcho sobre cielo con post-its clavados que dicen solo "1", "2", "3" (nunca el contenido: spoilea) |
| Cada aprendizaje | Papel roto "aprendizaje #N" arriba a la izquierda sobre quien habla |
| La app, el producto | Grabación de pantalla real a pantalla completa (`broll`, `still: true`), recortada sin la barra de estado ni el punto rojo de grabación. Subí los subtítulos (`"y": 1000`) si pisan texto de la app |
| IA, "le pregunté a la IA" | Grabación real del chat escribiendo la pregunta (la pide a la persona) |
| Detrás de escena | Montaje de 3-4 planos de 0.6-0.7 s del material propio (equipo con laptops, pantallas, viaje) |
| Un comentario real que se cita | La captura del comentario sobre papel crema con zoom fuerte (1.9 a 2.3) y paneo de izquierda a derecha por el texto (`assets/fx/comentario.*`) |
| "Funcionó", "la gente quiere ser parte", "hate" | El personaje de quien habla (ver abajo), 2 o 3 veces por reel como mucho |
| Un meme de reacción | La imagen de Pinterest que la persona elija, a pantalla completa, 1-1.5 s |
| CTA "comentá X" | Caja de comentario de Instagram que escribe la palabra y publica (`assets/fx/commentbox.*`: cambiá las letras `.a0`-`.a3` del `.html` y sumá o sacá `tl.set` en el `.js` si la palabra no tiene 4 letras), debajo del mentón, y un post-it chico arriba a la derecha |

## El personaje (Remotion)
Es un recurso más, **no el protagonista**: 2-3 escenas por reel, en los momentos con emoción (algo que funcionó,
algo que molesta, el equipo). Solo si la persona tiene un proyecto Remotion de su personaje (caras y cuerpos
recortados, ver la skill `animacion-mira`): guardá su ruta en `config.json` `personajeDir`. Si no hay, salteá esto. La plantilla de escenas para un reel está en `assets/remotion/EscenasPersonaje.tsx`:
copiala a `src/` de ese proyecto con otro nombre, registrala en `Root.tsx` dentro de un `<Folder>`, y renderizá
cada escena con `npx remotion render <id> <proyecto>/assets/personaje/<id>.mp4 --muted --crf 16`.
- Fondo: un fondo de Pinterest (`public/fondos2`), sin contorno blanco, con grano suave.
- Los pies arriba de y 1360 (los subtítulos van en 1420). Si sale otra persona del equipo, confirmá que está de acuerdo.
- Entran al reel como `broll` con `"still": true` (corte seco, sin zoom), y encima un `html` del collage con el
  papel escrito ("funcionó", "hate" tachado) que no le tape la cara.

## Sonido
- **Riser de tensión al principio**, que crezca durante la primera frase y llegue al pico justo cuando termina, más
  un golpe grave (`bass`) en ese instante: `{"name": "riser-tension", "t": 0, "gain": 2.2}` y
  `{"name": "bass", "t": <fin de la frase>, "gain": 0.9}`. Un riser largo usado desde su comienzo casi no se oye:
  `riser-tension` ya es el tramo que sube, normalizado.
- Lápiz mientras se escribe, clic suave (gain 0.25-0.45) cuando cae un papel o una foto, cámara en las polaroids,
  tipeo en las grabaciones de chat. Nada de pops, dings ni whooshes (`"sfx": {"map": {"pop": "click", "ding":
  "click", "whoosh": null}}`).
- Siempre por debajo de la voz (unos 5 dB en el pico del riser).

## Ritmo y cortes
- Silencios entre frases comprimidos a ~0.1 s.
- Si un corte se come el final de una palabra ("parte", "importante"), alargá el `out` 0.1 s: Whisper marca el fin
  de la palabra antes de que termine de sonar.
- Dos tomas seguidas del mismo encuadre: mismo zoom, para que el corte no salte.

## Cómo se arma (herramientas)
- `scripts/collage.py <proyecto>`: `collage.json` -> `fx/<nombre>.html/js`. Capas `bg`, `img`, `photo`, `text`,
  `cal`, `calscroll`, `line`, `ring`. Un `src` que empieza con `lib/` sale de la biblioteca de la skill
  (`assets/collage`: `corcho.jpg`, `note1/2.png`, `torn0/2/3.png`, `tape0-5.png`, `chinche.png`,
  `chinche-rosa.png`, `pola0.png`, `env1-3.png`, `stamp2/5.png`, telas, `papel-crema.jpg`,
  `papel-cuadriculado.jpg`, `telefono.jpg`, `papeles.jpg`, `fondo-*.jpg`, `personitas/p00-p17.png`).
- Videos (grabaciones, personaje, b-roll) **nunca adentro de un collage** (HyperFrames no acepta un video dentro
  de un clip temporizado): van como `broll` con `"still": true`; `"opacity"` y `"blend"` para superponerlos sobre
  quien habla. El collage de texto va encima como `html` (z 6).
- Un `html` que se mueve solo todo el tiempo (rueda, paneo, caja que escribe) lleva `"motion": true` en
  `reel.json`, así `gaps.py` lo cuenta.
- `scripts/gaps.py <proyecto>`: lista los huecos de más de 1.5 s. Tiene que decir "OK" antes de mostrar.
- Pinterest (la persona dio permiso para bajar lo que haga falta): buscá con el navegador integrado ya logueado
  (`https://es.pinterest.com/search/pins/?q=...`), leé los `src` de las imágenes de los resultados desde la página
  (sin la API interna) y bajá el original con `scripts/pinterest/get.sh <carpeta> <nombre> <url 474x>`.
  Si un pin es video, mirá los primeros segundos dibujando cuadros del `<video>` en un canvas, y recreá la idea.
  Fondo blanco o tablero falso: `scripts/pinterest/clean.py in.png out.png flood`. Una hoja con varias
  ilustraciones: `scripts/pinterest/cut_grid.py hoja.jpg salida/ p 3 3`. Lo bueno que sirva para otros reels,
  sumalo a `assets/collage/`.
