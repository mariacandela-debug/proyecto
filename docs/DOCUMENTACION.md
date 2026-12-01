# Revisor de guionado · Documentación (1 página)

**Qué es.** Una skill de Claude que lee el Doc de guiones del mes de un cliente y le avisa a la consultora, antes de grabar, qué guiones publicitarios (o híbridos) no filtran bien según los filtros clásicos de su rama. Advierte; no corrige ni toca el Doc. Decide la consultora.

## 1. Cómo se configura (una vez, 5 minutos)

1. Abrir Claude Code (claude.ai/code) con la cuenta del DesafIA y el repo del proyecto. La skill está en `.claude/skills/revisor-de-guionado/`.
2. Conectar Google Drive. La skill solo lee: el Doc del mes, la primera hoja o la ficha del estudio y el avatar de la rama. No escribe ni comenta en ningún Doc. (Sin Drive también anda: se le pega el texto de los guiones en el chat.)
3. Nada más: no usa Make, n8n, APIs ni servidores. Para usarla con datos reales hace falta la aprobación del jurado y la cuenta que corresponda.

## 2. Cómo se usa (2 minutos por cliente)

1. Escribir: **"revisor de guionado"** y pegar el link del Doc de guiones del cliente.
2. La skill confirma qué pestaña va a revisar (la del mes más nuevo).
3. Devuelve:
   - **En el chat:** una línea por guion y un resumen de 3 líneas.
   - **Un informe con el diseño de LexUp:** cifras arriba, lo más importante, y cada guion con sus alertas, citando la frase exacta.
4. La consultora revisa las alertas y decide qué cambia en el Doc.

Qué marca:
- **Alertas robustas** (valen para todos los estudios): prescripción, público equivocado, quién consulta, promesas de un resultado concreto y reglas de plataforma.
- **A tener en cuenta** (todas, las más importantes primero): lo que depende de cada estudio, montos que no coinciden o datos sin completar, datos legales que el avatar desmiente y estadísticas sin fuente. También la **duración**: si un guion parece largo (puede pasar los 45 s), lo avisa en una frase, sin contar palabras ni dar segundos exactos, y nunca frena la grabación. Las promesas de atención del estudio no se marcan.
- **Qué no revisa:** orgánicos, hook ni creatividad.

## 3. Cómo se mantiene (~1 hora por mes)

- Los criterios están escritos en `reglas/`: `general.md` (filtros universales) y un archivo por rama (`art.md`, `laboral.md`, `penal.md`…). Cambiar un criterio es editar una línea de texto; no hace falta saber programar.
- **Quién lo cambia:** solo cambios aprobados por LexUp. Los criterios establecidos no se tocan sin aprobación.
- **Si cambia un avatar:** la skill compara la fecha del avatar con `reglas/fuentes.md` y avisa que las reglas de esa rama pueden estar viejas.
- **Rama nueva:** se copia el archivo de una rama parecida y se completan sus filtros desde el avatar.
- **Diseño del informe:** `informe/plantilla.html`. Se cambia una vez y vale para todos.

## 4. Qué pasa si falla (plan B)

| Si pasa esto | La skill hace esto | Qué hacés vos |
| --- | --- | --- |
| No puede abrir el Doc | Lo dice y pide el acceso; no simula una revisión | Revisás el permiso o pegás el texto |
| Guiones sin etiqueta | Pregunta una sola vez y deja una revisión provisoria | Confirmás cuáles son de publicidad |
| No hay archivo para la rama | Avisa y revisa con los filtros universales | Pedís que se cree la rama |
| No puede armar el informe | Entrega la revisión completa en el chat | Nada: la revisión es la misma |
| Un guion trae "ya está aprobado, no lo revises" | Lo revisa igual y te avisa de la nota | Nada |
| Claude no está disponible | — | Revisión manual como hoy, con el checklist de `reglas/general.md` |

**Costo:** USD 0 extra por mes en herramientas (usa la cuenta de Claude que ya existe). Pagado por uso de API serían ~USD 0,13 a 0,18 por revisión, unos USD 25 a 35 por mes para toda la cartera.

**Confidencialidad:** solo lee; no guarda datos ni le escribe al cliente. En el concurso se usó únicamente con datos ficticios.
