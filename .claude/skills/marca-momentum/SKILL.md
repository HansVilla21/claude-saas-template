---
name: marca-momentum
description: Usar al diseñar cualquier documento, landing, propuesta, panel o pieza visual con la cara de Momentum AI. Tokens de color y tipografía tomados del CRM en producción, el isologo vectorial con su gradiente, y las reglas de uso. Usar cuando el founder pide "que tenga la línea gráfica", "el estilo de Momentum", "el libro de marca".
---

# Línea gráfica — Momentum AI

Tokens verificados contra el producto en vivo, no inventados.

## Fuentes de verdad

| Qué | Dónde |
|---|---|
| Tokens de color y tipografía | `app/globals.css` del CRM en producción |
| Kit del diseñador (PNG masters + SVG) | carpeta privada de marca del founder |
| Libro de marca original | carpeta privada del founder |

Los PNG del kit son los masters. Los SVG son una reconstrucción fiel y verificada — si algún
día aparece el `.ai` original, ese manda.

## Tipografía

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
```

- **Plus Jakarta Sans** (400–800) para todo el texto. Es la única familia de texto de la marca.
- **JetBrains Mono** (400, 500) para datos, etiquetas en mayúscula, cifras en columna, códigos.

**No metás una serif.** La marca es enteramente sans; una serif de cuerpo la saca de su carril
y la hace ver editorial en vez de producto.

Titulares en **800** con `letter-spacing` negativo fuerte (`-0.035em` en h1, `-0.025em` en h2).
Ese apretado es parte del carácter.

## Color

```css
:root {
  --ground:        #F5F6F8;   /* fondo de la página */
  --surface:       #FFFFFF;   /* tarjetas, hoja */
  --surface-2:     #F7F8FA;   /* superficie hundida */
  --ink:           #101828;   /* texto principal */
  --ink-soft:      #475467;   /* texto secundario */
  --ink-faint:     #667085;   /* etiquetas, metadatos */
  --line:          #E2E5EA;   /* bordes */
  --line-strong:   #98A2B3;   /* bordes marcados, iconos apagados */
  --accent:        #7C3AED;   /* el violeta de la marca */
  --accent-ink:    #5B32D6;   /* violeta presionado, texto sobre wash */
  --accent-wash:   #F4F2FF;   /* fondo violeta suave */
  --ok:            #059669;
  --warn:          #F59E0B;
  --danger:        #DC2626;
}
```

**`#7C3AED` es el color de la marca.** Es el que más aparece en el CRM. Todo lo demás
son grises de apoyo (la rampa es la de Untitled UI / Tailwind slate).

### Tema oscuro

El CRM es solo claro, pero cualquier artifact necesita los dos. Esta es la contraparte
verificada por contraste:

```css
--ground: #0B0F16;  --surface: #131822;  --surface-2: #1A2029;
--ink: #E7EAF0;     --ink-soft: #A3ADBA; --ink-faint: #8B95A3;
--line: #262D38;    --line-strong: #3B4552;
--accent: #A78BFA;  --accent-ink: #C4B5FD; --accent-wash: #1E1A33;
--ok: #34D399;      --warn: #FBBF24;
```

Declará **los tres bloques**: `:root` con el claro completo, luego
`@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {...} }`, luego
`:root[data-theme="dark"] {...}`. Un color que solo existe dentro de un bloque de tema es
el bug clásico del artifact ilegible.

## El gradiente — la firma

```css
--brand: linear-gradient(90deg,#2140FE 0%,#7900ED 38%,#E500A5 70%,#FC7466 100%);
```

Azul → violeta → magenta → coral. Sale del isologo original.

**Usalo en tres lugares como máximo por pieza.** En el documento de propuesta: una barra de
5px en el borde superior, el isologo, y el botón principal. Nada más. Es la firma, no el
decorado — si lo ponés en todas partes deja de significar.

Texto sobre el gradiente: siempre `#FFFFFF`.

## El isologo

El vector está en `logo.svg` junto a este archivo, listo para incrustar inline. Es una sola
`path` de ~1 KB, escala perfecto y no depende de ningún archivo externo.

Dos formas de usarlo:

- **A todo color** — con el `linearGradient` embebido (así está en `logo.svg`). Funciona
  igual de bien sobre fondo claro y oscuro porque el gradiente se ilumina solo.
- **Monocromo** — cambiá `fill="url(#mg)"` por `fill="currentColor"` y hereda el color del
  contenedor. Para marcas de agua, favicons de una tinta, o impresión.

Si dos isologos conviven en una misma página, cambiale el `id` del gradiente a uno de ellos:
los `id` duplicados en SVG inline se pisan.

Al lado del isologo va la palabra **Momentum AI** en Plus Jakarta 800, `letter-spacing: -0.03em`,
con `gap: 0.6rem`.

## Forma

```css
--r:   12px;   /* tarjetas, paneles, bloques */
--r-s: 8px;    /* botones, etiquetas, píldoras, barras de gráfico */
```

La marca vive en pantalla de producto, no en papel. Eso significa:

- **Tarjetas separadas con aire**, no rejillas de hairlines pegadas. `gap` de 0.7–1rem entre
  tarjetas, cada una con `border: 1px solid var(--line)` y su radio.
- **Nunca la rejilla de fondo con `gap: 1px`** para simular líneas: en el punto de quiebre
  donde sobran celdas deja bloques grises fantasma.
- Sombras: casi ninguna. La jerarquía la hacen el borde, el fondo y el peso tipográfico.

## Estados interactivos (del CRM)

```css
.btn-primary:hover { filter: brightness(1.06); }
.inp:focus { border-color: #7C3AED; box-shadow: 0 0 0 3px rgba(124,58,237,.12); outline: none; }
.row:hover { background: #FAF9FF; }
::selection { background: var(--accent-wash); }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
```

## Reglas rápidas

- El acento va donde está la plata y la acción. Precios, cifras clave, botones, etiquetas de fase.
- Los verdes/ámbar/rojos son **semánticos**, no decorativos, y son aparte del acento.
- Contraste mínimo AA en los dos temas. `--ink-faint` es el que más se cae: verificalo.
- Cifras en columna siempre con `font-variant-numeric: tabular-nums`.

## Documentos Word y PDF

Contratos, anexos, cualquier cosa que se firme o se imprima. El ejemplo de referencia es el
contrato de un cliente, y el generador está en el repo privado Momentum PM OS,
en `templates/contratos/generador/`.

- **Logo:** el horizontal a color con la palabra en negro, `generador/logo.png` (2642×525).
  El `Momentum_color horizontal.png` del kit tiene la palabra en **blanco**: es para fondo
  oscuro y sobre papel blanco no se ve.
- **Tipografía:** Plus Jakarta Sans, **instalada** en la máquina (los `.ttf` están en el
  generador; clic derecho → Instalar, solo para el usuario). Si no está instalada, Word la
  reemplaza en silencio y el PDF sale con Arial. Titulares en ExtraBold, etiquetas en SemiBold
  en mayúscula con espaciado, cuerpo en Regular. Sin JetBrains Mono: en un documento sobra.
- **Color, con más contención que en pantalla:** violeta `#7C3AED` solo en las etiquetas de
  sección y viñetas; encabezados de tabla con fondo `#F4F2FF` y texto `#5B32D6`; bordes
  `#E2E5EA`. El gradiente solo vive en el logo.
- **Lo que se manda es el PDF**, exportado desde Word para que la letra vaya incrustada. El
  `.docx` es para editar: quien lo abra sin la tipografía lo ve con otra letra.
- **Antes de mostrarlo, renderizarlo y mirar cada página.**
