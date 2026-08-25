# Gavan-Infinity

**El único documento de este repositorio.** Sustituye a `PROJECT-RED.md`,
`ADAPTACION.md`, `BITACORA.md`, `REGISTRO.md`, `ACTUALIZAR.md` y
`SPECIAL-VER.md`, que se borraron al escribirlo.

Si aparece otro `.md` suelto en la raíz, no es un sexto documento: es algo
pendiente de bajar aquí y borrar.

Sirve para dos cosas:

1. **Mantener esta serie.** Cualquier wave nueva, corrección o investigación
   empieza aquí.
2. **Heredarse.** La serie que venga después copia este archivo, lo adapta y le
   añade lo suyo, igual que esta heredó de Omegahorn y Omegahorn de Myth.

> **Si estás arrancando una serie nueva:** lee las partes I, II, III y V, salta
> la IV —son los datos de Gavan Infinity— y usa el §20 como guion.

| | |
|---|---|
| Sitio | https://leonato312.github.io/Project-Red_Gavan-Infinity_Checklist/ |
| Estado | 82 productos · 145 piezas · 14 meses · 492 rutas verificadas |
| Predecesores | Kakusei Hunter Omegahorn → Kamen Rider Myth |

---

# Parte I · Qué es esto

## 1. Las dos preguntas que lo justifican

Todo el diseño sale de servir a estas dos, en este orden:

1. **¿Cuándo llega la próxima wave?** Por eso **el mes es la categoría raíz** y
   todo cuelga de la fecha.
2. **¿Qué me falta del coleccionable?** Las piezas de una temporada son decenas
   y vienen repartidas entre sets, cajas sorpresa y exclusivas. Rastrearlas a
   mano es inviable.

Si una serie futura no tiene un coleccionable masivo repartido, la checklist
sobra y esto se reduce a un calendario.

## 2. Un repositorio por serie

**No metas dos series en el mismo catálogo.** Cada una tiene sus coleccionables,
sus líneas y su calendario, y sobre todo: **una serie sigue sacando producto
después de que acabe su emisión**. Compartiendo repositorio, el catálogo de la
vieja crecería dentro del de la nueva y el calendario dejaría de responder a la
pregunta que lo justifica.

Consecuencia: cada serie tiene su repositorio, su `index.html`, su URL y **su
propia clave de `localStorage`**. El patrón es `<serie>-catalog-v1`; aquí es
`gavan-infinity-catalog-v1`. Si dos catálogos comparten dominio y clave, se
pisan lo que el usuario tenga marcado.

## 3. Cómo se añade una wave

1. Recopilar la ficha y las fotos → **§11, de dónde salen las imágenes**.
2. Crear `CATEGORÍA/NOMBRE DEL PRODUCTO/` y meter los originales: `PACKAGE.jpg`
   si hay caja, luego `01.jpg`, `02.jpg`… correlativas y con cero delante.
3. `python tools/audit.py` — que no salga nada en ALTO.
4. Añadir el producto a `PRODUCTS` y las piezas nuevas a `PIEZAS_CATALOG`, en
   `index.html`. Si el producto **absorbe** a otros, declararlo con `reemplaza`;
   basta lo que absorbe directamente, las cadenas se resuelven solas.
5. Registrar la carpeta en `CARPETA` de `tools/plan.py`. **Este es el paso que
   se olvida:** sin él no se generan sus `.webp` y la tarjeta se queda sin
   imagen.
6. `python tools/build_all.py`
7. `python tools/audit.py` y `python tools/check_urls.py` otra vez.

## 4. Las herramientas

Cuatro scripts, Pillow como única dependencia.

| Script | Lee | Escribe | Qué hace |
|---|---|---|---|
| `audit.py` | `index.html` + disco | nada | 5 secciones, y la 4b deduce cobertura comparando contenidos |
| `plan.py` | disco | nada | qué portada y galería saldrían |
| `build_all.py` | `plan.py` | `.webp` + `index.html` | convierte y repunta rutas |
| `check_urls.py` | `index.html` + disco o servidor | nada | mayúsculas y rutas publicadas |

**Los de solo lectura se corren siempre antes.** `audit.py` sale con código 1 si
hay algo en ALTO, así que se puede encadenar.

**Su lector de piezas tiene una trampa.** Lee cada entrada con un `(.*?)\}`
perezoso, que corta en la primera llave de cierre; en una pieza con `variants`
esa llave es la de `{id:"std", …}` y la sub-variante casa como si fuera una
pieza. El parser exige `name` justo detrás de `id` **con un lookahead**, que es
lo que distingue una pieza de una sub-variante sin consumir el campo:

```python
re.finditer(r'\{\s*id:"([a-z0-9\'-]+)",\s*(?=name:")(.*?)\}', bloque_piezas, re.S)
```

Si alguna vez lo tocas, **comprueba que siguen saliendo los mismos ids _y los
mismos campos_**, no solo los ids: una variante de este arreglo sin el
lookahead pasa la prueba de los ids y rompe la auditoría igualmente.

### check_urls.py, y por qué hizo falta

`audit.py` comprueba rutas con `os.path.exists`, que **en Windows no distingue
mayúsculas**. Una ruta mal capitalizada pasa la auditoría en local y da 404
publicada. Es el fallo que Myth llamaba «el más traicionero de todo el sistema»,
y la propia auditoría reconocía no poder verlo.

`check_urls.py` compara **cada tramo contra el nombre real del directorio**,
letra a letra, que es lo que hará el servidor. Con `--servidor <URL>` pide las
rutas al sitio publicado.

```bash
python tools/check_urls.py
python tools/check_urls.py --servidor https://leonato312.github.io/Project-Red_Gavan-Infinity_Checklist
```

**No lo canalices.** `check_urls.py | tail -4` devuelve el código de salida de
`tail`, no el suyo, y un fallo pasa por bueno. Usa `${PIPESTATUS[0]}`.

### Una auditoría con falsos positivos es peor que ninguna

Lección heredada de Myth: su primera auditoría contaba los `.webp` derivados
como fotos y avisaba de huecos inexistentes. Con 74 avisos de los que 70 eran
ruido, nadie los lee. La actual reconoce las copias espejo de `alsoIn` y los
productos de una sola imagen.

---

# Parte II · El motor

## 5. Cómo está montado el `index.html`

Un solo archivo: HTML5 + CSS3 + Vanilla JS. Sin frameworks, sin build, sin
dependencias. Se abre con doble clic y funciona igual en local que publicado.

| Bloque | Qué hay | ¿Se toca al cambiar de serie? |
|---|---|---|
| CSS, 8 secciones | tokens → base → cabecera → acordeón → tarjetas → sub-acordeón → visor → panel → responsive | solo los tokens de color |
| **1 · Configuración** | categorías, meses, colecciones, familias, líneas | **entero** |
| **2 · `PIEZAS_CATALOG`** | catálogo maestro de coleccionables | **entero** |
| **3 · `PRODUCTS`** | los productos | **entero** |
| 4 · Estado | `localStorage` | solo `STORAGE_KEY` |
| 5–10 | índices, utilidades, render, eventos, arranque | **no** |

El `<body>` es mínimo: cabecera, `<main id="catalog">` vacío, el visor, el
backdrop y el `<aside id="panel">`. **Todo el contenido se genera desde JS.**

**El coste:** un error de sintaxis en los datos deja la página en blanco, porque
todo se genera en tiempo de ejecución. De ahí que **`git init` sea el paso 1**,
antes de escribir una línea.

## 6. El flujo de datos, y la regla de oro

```
PRODUCTS[].date  ──> p.month = date.slice(0,7)  ──> acordeón de meses

PRODUCTS[].contains ─┐
                     ├─> ownedVariantSet() ─> checklist + barras
PIEZAS_CATALOG ──────┘

PRODUCTS[].reemplaza ──> coveredMap() ──> isResolved() ──> "cubierto"
PRODUCTS[].contains  ──> SOURCES ──> salto desde la checklist al producto
```

**Solo se persiste `{products:{id:estado}, ui:{...}}`. La checklist nunca se
guarda: se deriva de los productos en cada render.** Esa es la razón de que no
puedan desincronizarse.

`loadState()` descarta ids que ya no existen. **Aquí hizo falta de verdad:** los
ids cambiaron varias veces —`sg-emolgear-01` → `sg-random-box-01`— y sin eso el
guardado habría acumulado basura invisible.

**`date` es la única fuente de verdad temporal.** El mes se deriva de ella al
cargar. Guardar mes y fecha por separado los deja desincronizarse.

## 7. Los tres mecanismos de checklist

**a) Coleccionable repartido** — `PIEZAS_CATALOG` + `contains`. La pieza no
tiene producto propio; el progreso se deriva. Es lo que usan las dos colecciones
de esta serie.

**b) Checklist de producto** — `PRODUCT_CHECKLISTS` + `catProgress(cat)`. Cada
producto de una categoría **es** la pieza. Vacío aquí y en Omegahorn, usado en
Myth para TAF, SO-DO, Buckles y Vinyl.

**c) Cobertura** — `reemplaza` + `coveredMap()`. Recursivo con corte de ciclos,
así que basta declarar lo que se absorbe **directamente**.

**Cuidado con «cubierto»:** en la tarjeta significa *no necesitas comprarlo* y se
atenúa; en la checklist significa *lo tienes* y se marca en verde. Misma
información, dos preguntas distintas.

## 8. Modelo de pieza y de producto

```js
{ id:"eg-gekido",
  name:"Gekido Emolgear",
  collection:"emolgear",     // clave de COLECCIONES
  type:"emolgear",           // clave de FAMILIAS; agrupa dentro del panel
  line:"DX",                 // clave de LINES; contadores separados
  meaning:"Electric Horn",   // OPCIONAL, pista bajo el nombre
  variants:[…] }             // OPCIONAL, versiones de la MISMA pieza
```

```js
{ id:"dx-trigger",                    // <línea>-<producto>, minúsculas
  title:"DX GAVARION TRIGGER",
  category:"DX GAVARION",             // una de CATEGORY_ORDER
  date:"2026-02-14",                  // de aquí sale el mes
  dateType:"release",                 // "release" | "preorder"
  dateExact:false,                    // OPCIONAL: mes sí, día no → N/D
  price:7480,                         // con impuestos, o null
  priceLabel:"Premio de campaña",     // OPCIONAL
  exclusiva:"Premium Bandai",         // OPCIONAL
  reservas:"6 jul - 4 oct 2026",      // OPCIONAL
  alsoIn:["ARMAS"],                   // OPCIONAL: producto en dos categorías
  reemplaza:["id"],                   // OPCIONAL: productos que absorbe
  img:"…/PACKAGE-thumb.webp",
  gallery:["….webp"],
  contains:["eg-gekido","gv-trigger"] }
```

### Las cuatro reglas que más se prestan a error

**Líneas separadas.** Si dos líneas sacan piezas exclusivas, van con contadores
independientes. Fundirlas hace que «me faltan 3» no signifique nada.

**Variantes contra piezas propias:**

| Situación | Cómo va |
|---|---|
| Misma pieza reeditada, otro acabado | `variants` — una línea, cualquier versión cuenta |
| Piezas que aluden a criaturas o personajes distintos | entradas separadas |
| Piezas distintas de una caja sorpresa | **entradas separadas, siempre** |

Esa tercera es de Omegahorn: en una caja sorpresa cada pieza es un SKU. Si
fueran variantes, sacar la normal marcaría la línea completa mientras te sigue
faltando algo que solo se consigue con otra compra. **El contador mentiría.**

**Si la pieza declara `variants`, su referencia lleva `@` siempre, también
`@std`.** El motor normaliza la referencia desnuda, así que funciona sin ello;
pero `"eg-gekido"` en un `contains` *parece* declarar la pieza cuando declara
una versión concreta. Myth arrastra justo esa inconsistencia —`"ride-eggs-1"`
en un producto y `"ride-eggs-4@std"` en otro, mismo significado y dos grafías—
y no compensa heredarla.

**Basta con tener una versión para que la pieza cuente.** Es deliberado: el
furoku de una revista de hace dos años no se «consigue», y dejar la línea
clavada al 96 % para siempre convierte el contador en ruido. La pieza queda en
`partial` —punto naranja— y el panel te sigue diciendo que esa versión existe y
de dónde sale.

**Una línea nunca es variante de otra.** Aquí lo confirmó la propia caja,
impreso: *«DXエモルギア ギャバン・ライヤセット付属のキーグエモルギーとは仕様が
異なり絵柄は2種類のみになります»* — el Kigu de SG tiene otra especificación que
el de DX y solo dos dibujos en vez de tres.

**Una familia se define por un criterio, no por una lista.** Con un criterio,
una pieza migra sola de familia cuando cambian sus circunstancias; con una
lista, hay que acordarse de moverla.

**Qué alimenta la checklist.** Solo el coleccionable de verdad. Los accesorios a
escala de una figura no son la pieza: los tres S.H.Figuarts traen un «Emolgear»
que es parte de la figura, no el juguete, y contarlo inflaría el progreso.

## 9. Los tres enganches que añadió esta serie

Ninguna anterior los necesitaba. **Toda serie futura va a necesitarlos.**

### `CATEGORY_BADGE` — el distintivo declarado, no deducido

El motor lo sacaba de `p.category.startsWith("SG")` y todo lo demás recibía
«DX». Con dos líneas colaba; en cuanto hay una categoría que no es de ninguna
—`TAF`, `SHF`, `SOFTVINYL`, un premio— la tarjeta miente.

```js
const CATEGORY_BADGE = { "DX SETS":"DX", "SG MINIPLA":"SG", "GP GASHAPON":"GP", … };
const linea = CATEGORY_BADGE[p.category] || "";
```

**Sin entrada, sin distintivo.** Mejor nada que una línea equivocada.

### `exclusiva` y `reservas` — Premium Bandai no tiene fecha de tienda

Sus fichas dan «Reservations open / closed» y ninguna fecha de salida.
`exclusiva` va **aparte de `dateType`** a propósito: son dos hechos distintos, y
el día que un producto de tienda salga con reserva, tenerlos fundidos obliga a
deshacerlo.

Y la decisión de fondo: **`date` es la fecha de ENTREGA, no la de reserva.** Un
producto que se entrega en marzo de 2027 no pinta nada en el acordeón de julio
de 2026, que es cuando abrió el plazo.

### `LINE_LABEL` — claves sin espacios, rótulos con ellos

La clave de `LINES` hace de clase CSS, así que no admite espacios. Con `DX` y
`SG` daba igual; con `PLADELUXE` la cabecera salía «EMOLGEAR PLADELUXE».

```js
const LINE_LABEL = { PLADELUXE:"Pla Deluxe", MEMORIAL:"Memorial" };
```

Lo que no esté en el mapa usa su clave. **Solo hace falta con claves compuestas.**

## 10. Cuántas líneas caben en la cabecera

La colección principal se parte por línea; las secundarias van con una barra
cada una.

| Barras | Qué pasa |
|---|---|
| 2–6 | de sobra |
| **7** | **justas en la fila del título a 1280 px, con cero holgura** — es lo que tiene esta serie |
| 8+ | sin medir |

**Esta tabla estaba mal y se corrigió midiendo.** Venía heredada de Myth, que
decía que la séptima barra ocupa dos líneas casi siempre; al añadir la séptima
aquí resultó que **sí cabe a 1280**. Lo que había debajo era peor: entre 1081 y
1279 px quedaba una barra huérfana en una segunda fila, porque el responsive
bajaba las barras a su propia fila solo por debajo de 1080.

La salida no fue quitar barras sino **subir ese umbral a 1279**, en su propia
consulta para no adelantar el resto del responsive. Por encima comparten fila
con el título; por debajo, fila entera para ellas y caben de sobra.

**La lección no es el número, es que el número había que medirlo.** Un límite
heredado de otra serie describe los anchos de *sus* rótulos, no los tuyos.

**Y no atenúes las secundarias con `opacity`:** se leen como deshabilitadas. La
jerarquía la dan el color y el ancho.

### Y cuántas piezas caben en el panel

La misma pregunta un nivel más abajo. Una colección se dibuja como una sección
por línea, y con volumen eso se va de las manos: las 125 piezas de Emolgear en
cinco líneas eran **152 elementos en un mismo scroll** contando encabezados.

Myth ya descartó apilar así con **41 piezas**, y su razón vale igual aquí: quien
sigue una sola línea no debería recorrer las demás para llegar a la suya. La
salida es la misma máquina que el acordeón de meses —`max-height` y
`data-open`—, aplicada a la sección de línea, con lo abierto guardado en
`ui.openLines`.

**Cerrado no puede esconder el resumen.** El encabezado mantiene nombre,
contador y barra, y por eso en la primera visita van todas cerradas: cinco
barras juntas ya son la respuesta que se viene a buscar. Es la excepción
deliberada al acordeón de meses, que sí abre la próxima wave.

**La regla práctica:** si una colección pasa de unas 40 piezas, pliégala por
línea desde el principio. Es más barato que rehacerlo con el catálogo lleno.

**Y si la colección tiene una sola familia, no dibujes su encabezado.** Repite
el nombre de la colección y no organiza nada. Le pasa a `gavarion-blade`, cuyos
cinco Blade son todos de la misma familia: el encabezado habría aparecido tres
veces, una por línea, para agrupar tres piezas, una y una.

---

# Parte III · Los datos

## 11. De dónde salen las imágenes

Ninguna serie tiene todas sus fotos en un sitio. Este es el orden de búsqueda.

| Fuente | Para qué |
|---|---|
| `toy.bandai.co.jp` | ficha: fotos, fecha, precio, contenidos |
| **CDN de Akamai** | fotos de cualquier producto, aunque su página no abra |
| `bandai.co.jp/candy` | la raíz de SG |
| `tamashiiweb.com` | S.H.Figuarts: datos buenos, fotos pequeñas |
| `p-bandai.jp` | **geobloqueado** |
| `1999.co.jp` | **las fotos de caja** |
| `tokullectibles.com` | números de modelo, contenidos y banners |
| la wiki de la serie | premios, que ninguna tienda vende |
| el repositorio hermano | piezas de crossover |

**1 · La ficha de Bandai.** Conviven dos hosts y hay que mirar los dos:

```
bandai-a.akamaihd.net/bc/img/model/xl/<nº modelo>_<n>.jpg      fichas antiguas
assets-toy.bandai.co.jp/toy/ja/product/AAAA/MM/<hash>/<n>.jpg  nuevas
```

Con solo el primero se quedó fuera **la mitad** de los productos. Se enumera
`_1`, `_2`… hasta el primer 404 y **se conserva el orden del documento**: es el
de la galería oficial.

**2 · El CDN por número de modelo es la llave maestra.** No está geobloqueado y
responde aunque la página no se pueda abrir.

> **La trampa más cara de esta serie: devuelve 200 a cualquier número válido,
> sea de la serie que sea.** Diez fotos de Omegahorn entraron en este catálogo
> porque una tienda daba un número equivocado y la descarga «funcionó». **Abre
> una imagen y mírala** antes de dar por buena una carpeta.

**3 · Bandai Candy**, la raíz de SG:
`bandai.co.jp/candy/search/result.html?q=<término en japonés>`. En la ficha, la
galería propia son las imágenes con pareja `-product-mobile`; las que solo
aparecen como `-product-main` son de otros productos. **Sirve los mismos
archivos que el CDN**, así que aporta datos y no imágenes mejores — pero hay que
ir: destapó un producto que ninguna otra fuente listaba.

**4 · Tamashii Web** para S.H.Figuarts. Datos completos —precio, reservas,
`セット内容`— pero **las fotos más pequeñas** (857×1200) y las fichas nuevas solo
en `.webp`.

**5 · Premium Bandai está geobloqueado.** `p-bandai.jp` devuelve 302 desde fuera
de Japón y `p-bandai.com/us` no distribuye las exclusivas japonesas. **La salida
es el CDN:** el número de item de la URL *es* el número de modelo.

**6 · HobbySearch (`1999.co.jp`) es de donde salen las cajas.** Bandai no
publica la foto del paquete por separado:

```
www.1999.co.jp/itbig<NN>/<id>.jpg     miniatura 224 px
www.1999.co.jp/itbig<NN>/<id>b*.jpg   galería 1200 px
www.1999.co.jp/itbig<NN>/<id>p*.jpg   PAQUETE 1200 px   <- esto
```

Son JPEG de verdad aunque el navegador reciba `.webp`. **Su buscador tiene
truco:** el parámetro que funciona es `searchkey=`, no `sw=`; con `sw=` devuelve
el catálogo entero sin filtrar. No stockea exclusivas de P-Bandai ni premios.

**7 · Tokullectibles**, Shopify, sirve para tres cosas:

```
tokullectibles.com/products/<handle>.json
tokullectibles.com/collections/<slug>/products.json?limit=250
```

- **Números de modelo de todo**, incluidos SG, GP, minipla y yu-dō. Con eso, el
  CDN da las fotos: es la vía más rápida para levantar una línea entera.
- **Contenidos** que a veces Bandai no lista.
- **Banners** que Bandai no publica: se detectan porque su nombre **no** sigue
  el patrón `<nº modelo>_<n>.jpg`.

Dos avisos: **sus copias de Bandai están recomprimidas** —ni un byte coincidía
con las del CDN— y **reutiliza una imagen genérica** en los productos sin foto,
que se detecta porque el mismo nombre aparece en varios. Sus precios son de
importación en dólares.

**8 · La wiki es la única fuente de los premios**: campañas, máquina de garra,
bonos de ropa y regalos de revista. En Fandom los nombres están en
`data-image-name`. Ojo: a veces el original subido es pequeño.

**9 · El repositorio hermano.** Si una pieza es un crossover, puede estar mejor
al otro lado. El premio de la Choco Campaign está en Omegahorn a 1798×1012 y en
la wiki a 300×564.

### Después de descargar, comprueba

**Abre y decodifica todas las imágenes.** Un `PACKAGE.jpg` llegó truncado
—107.826 bytes en vez de 164.106— **con código 200**, y abría como imagen válida
hasta que `build_all` intentó leer el último bloque. Ni el código ni el tamaño
bastan.

### Formatos y trampas de imagen

| Archivo | Lado máx. | Calidad |
|---|---|---|
| `<nombre>.webp` | 1600 px | 80 |
| `<nombre>-thumb.webp` | 700 px | 82 |

En esta serie: 410 fotos, de **129,2 MB a 45,9 MB**, un 64 % menos. Despliegue
total 76,6 MB.

- **Comprueba la resolución de origen antes de recortar.** Un panel recortado de
  una hoja de despiece puede quedar por debajo de los 700 px del thumb.
- **No pongas `loading="lazy"` en las portadas.** Viven en un acordeón con
  `max-height:0`; el navegador las da por fuera de pantalla y aparecen vacías.
- **La galería sí se difiere, pero de verdad:** el visor pide la foto al abrirse.
- **Rutas relativas siempre**, nunca un hosting externo.
- **`build_all.py` se repite cada vez que se regenere el Bloque 3:** el catálogo
  se escribe con rutas `.jpg` y es él quien las repunta a `.webp`.

## 12. Nomenclatura: la caja manda

**La romanización sale de la caja, no de la transcripción.** Las páginas en
inglés de Bandai vienen de traductor automático. Aquí lo demostró tres veces:

- La caja del Trigger pone `DX GAVARION TRIGGER`, con **V**. La web escribe
  «Gabarion» en los contenidos y «Gavalion» en las descripciones.
- Las hojas de LINE UP conservan vocales que la ficha recorta: `ゲキドー` es
  **Gekidō**; `カンキー`, **Kankī**; `ヤーダ`, **Yāda**.
- La wiki escribe «Keeg», «Hisor», «Darooi». El katakana dice `キーグ`, `ヒソオ`,
  `ダルーイ`: **Kigu, Hisoo, Darui**.

**Bandai se contradice dentro de la misma página.** El título del producto pone
`EMORGEAR` y la descripción, dos párrafos más abajo, `Emolgear`.

**Dos términos que se parecen y no son lo mismo.** El arte de caja rotula las
piezas como `〜エモルギー` (**Emorgy**) mientras el producto es
`エモルギアセット` (**Emolgear**). Y `Dark ver.` **nunca** aparece en un Emolgear
—es de los Gavarion y sus unidades— mientras `Nega ver.` nunca aparece fuera de
uno. Se cruzaron los 48 productos para confirmarlo.

**Cuando la wiki se contradiga consigo misma, manda el pie de foto**: rotula las
imágenes reales del producto. El texto de debajo se escribe copiando el anterior
—así apareció un «Darooi» que era «Lonelyne».

**Prima que se entienda sobre la fidelidad literal**, y cuando tomes una
decisión así, **escríbela**, o alguien la «corregirá» meses después creyendo que
es una errata.

**Decide la nomenclatura antes de publicar.** Renombrar es barato en local y
caro cuando ya hay enlaces fuera. Y hazlo completo: nombres visibles, nombres de
archivo e identificadores internos. **Renombrar a medias es peor que no
renombrar.**

## 13. Fechas: qué es dato y qué no

**No todas las fechas de este catálogo son de Bandai, y eso está anotado.**

| Origen | Cuáles |
|---|---|
| Ficha oficial | la mayoría |
| Página de Kodansha | el libro *Let's Play* |
| Estreno de la película | el bono del doble programa |
| **ETA de un intermediario** | Crane y Laser (Dark ver.) |
| **Un comentario** | el Eternity |
| **Puestas a mano** | los cuatro promocionales, mes de estreno |

Van **sin etiqueta de «estimado»**: *o se omite, o se pone sin anunciarlo*. La
etiqueta «Estimado» se probó en Myth y se retiró.

**Pero un dato inventado tiene que estar marcado como inventado en el
registro**, o el motor lo publicará como si fuera cierto. En Omegahorn eso
anunció durante un mes «2 tandas: días 1 y 5» con un día que no existía.

**`dateExact:false`** es la herramienta: la fecha ancla el mes, la tarjeta
muestra **N/D** y ese día no cuenta como tanda ni alimenta la cuenta atrás.

---

# Parte IV · Esta serie

## 14. Configuración

| | |
|---|---|
| `STORAGE_KEY` | `gavan-infinity-catalog-v1` |
| Categorías | 16 |
| Meses | 14, de 2026-02 a 2027-06 |
| Colecciones | `emolgear` (principal, 125) · `gavarion` (15) · `gavarion-blade` (5) |
| Líneas | DX · SG · GP · CG · PLADELUXE · MEMORIAL |
| Familias | 7 |

**Colores** — los dos fuertes para la principal:

```
--dx: #ff4d5e  rojo Gavan      --gp: #9d7cf5  violeta gashapon
--sg: #f0a83c  ámbar dulcería  --cg: #5fb0e8  azul máquina de garra
--pladeluxe: #62b8a8           --memorial: #c9a227
--gavarion:  #7fa8c9  secundaria, tono suave
```

## 15. Decisiones cerradas, y por qué

Escritas para que nadie las deshaga creyendo que son erratas.

**Las cuatro clases de Emolgear salen del arte de caja:** sin sufijo,
`アナザーver.`, `ネガver.` y `超次元`. Van como **familias**, no como `variants`.

**`Special ver.` no es una de ellas.** Llegó a existir como familia y se
retiró: al pasar las reediciones a `variants` (§8) se quedó con un solo
miembro, `eg-limited-special-color`, que estaba ahí **por el nombre y no por el
criterio** —no es la Special ver. de ninguna pieza del catálogo—. La pieza pasó
a `emolgear` y la familia desapareció del mapa. Es el caso literal de la regla
de §8: *una familia se define por un criterio, no por una lista*; cuando el
criterio deja de describir a sus miembros, lo que sobra es la familia.

**Esto la auditoría no lo veía, y ahora sí.** Avisaba de un tipo sin etiqueta,
pero no del caso contrario: una familia declarada que ya no tiene piezas. Como
no dibuja nada, se habría quedado en el mapa indefinidamente sin que nada la
delatara. Se le añadió la comprobación inversa, en BAJO —no rompe, solo miente
sobre cómo está organizada la colección—.

**Las 19 unidades son Emolgear, no Gavarion.** Jimangader GC-R, Silitainer WK-2,
Onnikir 10Q, Deejobdan and C, Ito-Osha GI, Respectron KI, Big Ringer ACE-GO, sus
Dark ver. y sus Pla Deluxe. Manda la wiki, explícita en cada ficha —*«Includes
**Emorgear** Onnikill 10Q»*—, aunque Bandai no les ponga el sufijo `Emorgy`.
Mover esto con el catálogo escrito obligó a rehacer los `.webp`.

**Mecha contra Blade: son dos colecciones, no dos familias.** **El Blade es el
único Gavarion que no trae unidad**; los demás vienen con la suya y transforman.
Por eso sus productos viven en `ARMAS` y no en `DX GAVARION`.

Empezaron como dos familias dentro de `gavarion` y no bastaba. Con los cinco
Blade mezclados entre los quince mecha, «me falta uno» no decía si faltaba un
mecha o un arma; y como el panel agrupa **primero por línea**, los Blade
quedaban repartidos entre DX, GP y MEMORIAL, así que no había forma de verlos
juntos ni abriendo una línea entera. Separarlos en `gavarion-blade` les da
solapa propia, contador propio y barra propia.

**Regla que se lleva la siguiente serie:** si dos grupos de una colección se
compran por separado y **no** comparten línea, son colecciones distintas. La
familia solo sirve para ordenar dentro de una misma línea.

**GP wave 2 lleva Lonelynu, no Darui.** El pie de foto de la wiki frente a su
propio texto, que repetía la línea de la wave 1.

**El CG está en julio por deducción**, no por dato: trae un Superdimensional
«Gavan THE MOVIE» y la película es del 2026/07/24.

**El Eternity lleva `DX`**, como su banner: `DXギャバリオンブレード（エタニティver.）`.

**Los productos multi-caja se parten por lo que componen.** El yu-dō son cuatro
personajes a dos cajas cada uno; el GP Narikiri, cuatro cápsulas. **Si la ficha
dice cuántas cajas componen algo, ese número es el número de productos.**

**Las Special ver. son versiones, no piezas.** Gekido, Hisoo, Yakkamin y Kigu
salieron reeditadas por otro canal —la figura TAF, el libro *Let's Play*, un
furoku de Terebikun y otro de TV Magazine—. Estaban como cuatro entradas
propias, así que competían en el contador con su original: inflaban el
denominador y dejaban la línea DX clavada para siempre por cuatro
promocionales que no se compran. Pasan a `variants` de su pieza base, con la
regla del `@` de §8.

**Emolgear DX: 98 → 94 piezas.** Los cuatro productos no cambian: siguen siendo
productos propios con su ficha, su foto y su casilla. Solo cambia a qué
apuntan.

## 16. Lo que sigue abierto

| Qué | Estado |
|---|---|
| El `SG RANDOM BOX 01` en rigor son **ocho productos** | el número va impreso fuera de la caja, así que no es azar; se dejó como uno |
| Cuatro promocionales llevan **febrero puesto a mano** | marcados `dateExact:false` |
| El `CG EMOLGEAR 01` está en julio **por deducción** | ver §15 |
| **`eg-limited-special-color` podría ser variante de otra pieza** | la wiki lo llama *Limited Special Color Emorgear (Gavan Infinity)*, lo que apunta a un recoloreado de `eg-cj-gavan-infinity`; sin confirmar. Hoy está en la familia `emolgear`; si se confirma, deja de ser pieza y pasa a `variants` de esa |
| **La Special ver. de Gekido viene con una figura TAF** | §8 excluye de la checklist los accesorios a escala de una figura; aquí se contó como pieza de verdad, conviene confirmarlo |

---

# Parte V · Lo aprendido

## 17. Errores que costaron caro

**Di por buenas fotos de otra serie.** Diez imágenes de Omegahorn entraron
fiándome de un número de modelo que daba una tienda. El CDN devolvió 200 y la
descarga «funcionó». → **Abre una imagen y mírala.**

**Metí un banner en `FICHA/`.** `FICHA/` es solo capturas del usuario. Los
banners van en la carpeta del producto, como una foto más. → **`FICHA/` no se
toca, ni para añadir.**

**Me inventé nombres de categoría.** `SG EMOLGEAR` cuando el patrón era
`<LÍNEA> RANDOM BOX <NN>`; `PLADELA NEO` cuando se romaniza **PLA DELUXE**. →
**Mira cómo se llaman las equivalentes en las series anteriores.**

**Dos veces no partí un producto multi-caja hasta que me lo pidieron**, teniendo
la respuesta en la ficha.

**Encadené `mv` sobre nombres existentes y borré una imagen.** → Escribe a
nombres temporales o reconstruye la carpeta.

**Borré un original antes de tener cerrado el derivado**, y al rebajarlo el
orden de la galería había cambiado. Se identificó **por estructura**: la única
imagen con separadores en x = 303, 599 y 895. → **No borres el original hasta
que el derivado esté cerrado, e identifica por contenido, no por posición.**

**Canalicé la verificación y perdí el código de salida.** Un fallo pasó por
bueno. Era un 503 transitorio, pero si llega a ser un 404 real…

**Los heredoc largos se rompen.** Para documentos de más de ~100 líneas,
escritura directa. Y ojo con el escapado: una expresión regular dentro de un
heredoc pasa por dos capas de escapes y es más fácil sustituir la línea entera
que parchear un trozo.

**Las transiciones CSS no avanzan en una pestaña en segundo plano.** Un
acordeón parecía no abrirse: `data-open` era `true`, la regla existía y el
selector encajaba, pero `getComputedStyle` devolvía el valor de partida. No era
un fallo de la página, era el navegador sin componer fotogramas. Se confirma
anulando la transición y volviendo a medir.

## 18. Lo que sí funcionó

**Generar, no teclear.** Los arrays salieron de scripts que leen el disco. Las
492 rutas, de listar carpetas. **Cero erratas en las 145 piezas y los 82 productos.**

**Traducir antes de comparar.** Para auditar contra la wiki se escribió un
comparador que convierte su grafía a los ids del catálogo. Sin eso, las 68
piezas de las cajas sorpresa habrían dado falso positivo solo porque la wiki
escribe «Keeg» donde la caja pone Kigu. **68 de 68 correctas.**

**Ejecutar la lógica, no leerla.** La cobertura se comprobó marcando un set en
el navegador **y recargando**. El `SET 02` **no** se cubre, que es lo correcto.
Eso no se ve leyendo el código.

**Verificar contra el servidor.** Las 492 rutas pedidas a Pages. Es la única
prueba que detecta una mayúscula mal puesta.

**La auditoría 4b se ganó su sitio.** Dedujo comparando contenidos que el
Narikiri Set absorbe también el `SET 01` y el `SET 04`, cosa que yo había
declarado mal. Es el fallo que en Myth se coló dos veces.

**Comprobar lo que viene hecho, aunque venga bien argumentado.** Llegó un
documento con un plan de trabajo y un arreglo de `audit.py` ya escrito, y decía
estar verificado. Sus datos eran correctos uno por uno —las piezas, los
productos, lo que soporta el motor—, pero **el arreglo estaba mal**: metía
`name:` dentro del propio patrón, así que el cuerpo capturado ya no lo contenía
y la auditoría reventaba con el archivo tal cual estaba, antes de tocar nada. Su
verificación había comparado los ids, que salían bien, y no el parseo. Es la
misma lección que las fotos de la serie equivocada: **200 no es «correcto», y
«verificado» no dice qué se verificó.**

**Cuando algo no cuadre, decirlo antes de construir encima.**

## 19. Lo que se probó y no funcionó

Heredado de Myth y Omegahorn, y sigue vigente:

- **Checklists apiladas en un panel.** Quien colecciona una sola línea no
  debería recorrer las demás para llegar a la suya.
- **Una rama especial para el gimmick y otra para las categorías.** Se rompió en
  cuanto hubo varias colecciones repartidas.
- **Atenuar las secundarias con `opacity`.** Se leen como deshabilitadas.
- **Una caja por fila en el panel.** Con 25 piezas en pantalla es un muro.
- **Inventarse un día cuando solo se conoce el mes.** Para eso está `dateExact`.
- **Desplegable de galería en la tarjeta.** Una fila de ruido en todas.
- **Una página por producto.** Es una checklist, no una tienda.
- **Entradas separadas enlazadas con un campo `related`.**
- **Etiqueta «Estimado»** para datos sin confirmar.
- **Enlaces de Drive** como origen de las imágenes.
- **Fiarse de una hoja de cálculo de apoyo para los nombres.**
- **Exigir que cada ficha se llamara igual que un producto.**
- **Deducir a ojo qué set absorbe a cuál.**

## 20. Arrancar la siguiente serie

1. **`git init` y primer commit antes de nada.**
2. Copiar de aquí: `index.html`, `tools/` —las cuatro—, `.gitignore` y **este
   documento**, que se renombra a la serie nueva y se adapta.
3. **Responder antes de tocar código:**
   1. ¿Cuáles son los coleccionables y cuál es el principal?
   2. ¿Cada uno está repartido entre productos, o cada producto es una pieza?
   3. ¿Qué familias tiene cada colección, y bajo qué criterio?
   4. **¿Cuántas líneas hay?** Con seis la cabecera está al límite (§10).
   5. ¿Qué categorías, y en qué orden dentro del mes?
   6. ¿Cuáles son caja sorpresa **de verdad**? Si el número va impreso fuera,
      no lo es.
   7. ¿Hay sets que traigan dentro otros productos?
   8. ¿Qué colores?
   9. Clave de `localStorage`.
4. **Cerrar las clasificaciones dudosas antes de escribir el catálogo.** Si una
   pieza puede ir en dos colecciones, decidirlo ahora cuesta una línea; al final
   cuesta rehacer los `.webp`.
5. Fijar la nomenclatura **mirando cajas**, y escribir cada decisión con su
   porqué.
6. Cargar los datos, y solo entonces escribir los arrays.
7. `audit.py` → `plan.py` → `build_all.py` → `audit.py` → `check_urls.py`.
8. Repositorio público, Pages desde `main` / root, y **verificar las rutas
   contra el servidor**. Un 404 recién subido no es un fallo: Pages tarda uno o
   dos minutos.

**Renombrar el repositorio rompe la URL de Pages.** GitHub redirige
`github.com/...` pero **no** `usuario.github.io/repo/`. Decide el nombre antes de
compartirla.

**Y una que no es técnica: abre las imágenes que descargas.** Los dos errores
más caros de esta serie se habrían visto mirando un archivo.
