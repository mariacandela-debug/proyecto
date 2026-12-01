# Estética de referencia: LexUp Red

> Guía visual del proyecto "Revisor de guionado".
>
> **Qué hay que hacer:** armar la **propuesta para el concurso de innovación de LexUp** sobre el **Revisor de guionado**. El contenido sale completo de `CONTEXTO-PARA-OTRO-CLAUDE.md`: problema, objetivo, cómo funciona, reglas, prueba, impacto, pendientes. El concurso pide **presentación, documento escrito, prototipo y un pitch en vivo de unos 15 minutos**.
>
> **LexUp Red es solo el molde visual.** Fue una idea anterior para el mismo concurso que se descartó. De ella se toman la estética, la estructura de página y el diseño de lámina, pero **ningún contenido**: nada de triage, red de derivación, cifras de renovación ni calculadora. Todo el texto y los datos salen del contexto del Revisor de guionado.

## Dónde está la referencia

1. **Código de referencia:** `referencia/lexup-red.html`. Es una página web scrolleable, un solo archivo HTML sin dependencias, salvo Google Fonts. Abrila en el navegador para ver el movimiento y leé el CSS para copiar los valores exactos. Respetá la paleta, la tipografía, las animaciones y el apilado de "hojas".

## Identidad

Es la marca de LexUp, sacada de su Instagram: **negro, ámbar y blanco**. Es directa, con titulares enormes y mucho contraste. No hay degradés ni sombras decorativas.

### Paleta (variables CSS)

| Variable | Color | Uso |
|---|---|---|
| `--negro` | `#0D0D0D` | Fondo principal |
| `--sup` | `#1C1C1C` | Superficies/tarjetas sobre negro |
| `--osc` | `#262626` | Superficie más clara, barras inactivas |
| `--apagado` | `#2E2E2E` | Texto/elemento "apagado" |
| `--am` | `#F6AE1C` | **Ámbar: acento de marca** (logo, flechas, números clave, botones activos) |
| `--bl` | `#FFFFFF` | Texto sobre negro, fondo de hojas blancas |
| `--gris` | `#9A9A9A` | Notas sobre fondo oscuro |
| `--gris2` | `#5F5F5F` | Notas sobre fondo claro |
| `--crema` | `#F0EEE9` | Tarjetas sobre fondo blanco |

Las hojas alternan tres fondos: **negro** (texto blanco), **amarillo ámbar** (texto negro) y **blanco** (texto negro). El ámbar se usa como acento, nunca para mucho texto sobre negro.

### Tipografía

- **Montserrat** (Google Fonts), pesos 500, 600, 700, 800 y 900.
- Titulares en **900 (Black)**, `letter-spacing: -.025em`, `line-height: .95`, tamaños enormes: h1 `clamp(56px, 9.6vw, 184px)` y h2 `clamp(42px, 6.2vw, 124px)`.
- Subtítulos y destacados en 800. El texto corrido va en 500 o 600, con `line-height` de 1.42 a 1.5 y un ancho máximo de 34 a 52 caracteres.
- Los números grandes van en 900 con `font-variant-numeric: tabular-nums`.
- Los titulares son frases cortas y afirmativas, con punto final: "Ninguna consulta se pierde.", "La IA ordena. El abogado decide."

### Logo y motivo gráfico

- Logo: una **flecha ámbar vertical y fina** a la izquierda de "LEX / UP." en dos líneas, en Montserrat Black. El punto final va en ámbar.
- SVG de la flecha: `<path fill="#F6AE1C" d="M17 0 L34 26 H22 V170 H12 V26 H0 Z"/>` (viewBox `0 0 34 170`).
- La **flecha que sube** es el motivo de todo el diseño: aparece gigante en la portada y en el cierre (crece de abajo hacia arriba), en una barra fija al costado que sube con el scroll y en las flechas horizontales que conectan elementos.
- Las barras ámbar verticales crecen desde abajo para marcar progresión (3 piezas, 3 meses).

### Composición

- Cada sección es una **"hoja"** de pantalla completa. En pantallas grandes las hojas son `position: sticky`: cada una tapa a la anterior con esquinas superiores redondeadas de 28px, y la de abajo se oscurece un poco.
- Hay mucho aire: padding vertical `clamp(56px, 8vw, 120px)` y ancho máximo de contenido de 1680px.
- Los bloques son **rectángulos planos, sin borde ni sombra**. El radio solo aparece en chips (999px), teléfonos y preguntas (18px).
- Se usan grillas simples: 2, 3 o 4 columnas en escritorio y 1 columna en el celular.

### Movimiento

- Curvas: `--ease: cubic-bezier(.23,1,.32,1)` para entradas y `--ease-io: cubic-bezier(.77,0,.175,1)` para la flecha.
- **Entradas al hacer scroll:** cada bloque arranca con `opacity:0; translateY(28px)` y aparece cuando entra en pantalla (IntersectionObserver).
- **Titulares de portada:** las líneas suben desde una máscara (`overflow:hidden` + `translateY(105%)` → `0`), escalonadas de a 0,08 s.
- Los números grandes cuentan de 0 al valor real en 1,2 s.
- Las barras de los gráficos crecen desde la izquierda, y las de progresión desde abajo.
- Siempre se respeta `prefers-reduced-motion`: sin animaciones y todo visible.
- Lo animado tiene que quedar completo y visible aunque nadie lo llegue a ver.

### Responsive

- A menos de 900px de ancho o 680px de alto, las hojas dejan de apilarse y pasan a ser un scroll normal.
- A menos de 760px todo va en 1 columna, la flecha gigante se oculta y la barra lateral se angosta.

## Dónde está aplicada

- `docs/propuesta/propuesta-revisor.html`: la web de la propuesta, que también es la presentación del pitch (versión corta de 12 hojas; tecla C para la completa).
- `.claude/skills/revisor-de-guionado/informe/plantilla.html`: el informe que entrega el revisor.

Para cambiar textos o datos de la presentación, pedíselo a Claude y que respete esta guía: paleta, Montserrat, titulares cortos con punto final y nada escondido (cada hoja tiene que entrar entera en la pantalla).
