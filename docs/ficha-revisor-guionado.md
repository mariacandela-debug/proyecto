# Ficha: Revisor de guionado

## 1. Problema (qué nos hace perder tiempo o genera errores)

- Los guiones de cada cliente se escriben unos ~15 días antes de su inicio de servicio (el 1 o el 15), así que **todas las semanas hay guiones en producción**.
- Son **11 consultoras con 12 a 15 clientes cada una** (unos 132 a 165 clientes). Cada guionado se revisa a mano, con los filtros de cada rama (ART, laboral, familia, tránsito, sucesiones, penal, marcas, amparos de salud, jubilaciones, etc.) que están **solo en la cabeza** de la gente.
- Consecuencias:
  - **Tiempo:** la revisión toma como mínimo ~10 minutos por cliente.
  - **Errores de filtro:** un anuncio que no deja claro quién puede consultar atrae consultas que no califican (ejemplo ART: no estaba en blanco, no tiene el alta, pasaron más de 2 años).
  - **Costo de un video que funciona mal:**
    - hay que volver a guionar, grabar y editar;
    - y **durante un mes**, hasta que están los videos nuevos, la campaña sigue trayendo consultas de mala calidad. Se invierte plata en pauta que no termina convirtiendo.
  - **Revisión desigual:** depende de quién revisa y de cuánto tiempo tiene esa semana.
  - **Riesgo de promesas indebidas** (montos, resultados garantizados) que llegan hasta el cliente.

## 2. Objetivo (qué mejora y para quién)

- **Consultora:** recibe cada guion ya revisado, con comentarios concretos en el Google Doc. Revisa menos desde cero y corrige más rápido.
- **Cliente (estudio jurídico):** recibe guiones que atraen y filtran, y le llegan más consultas que se pueden cerrar.
- **La agencia:** menos retrabajo de grabación y edición, menos pauta gastada en consultas malas, y un criterio de revisión unificado y escrito (deja de depender de la memoria de cada persona).
- Prioridad: los **3 guiones de publicidad** (suelen ser el 7, el 8 y el 9 del mes), porque son los que se usan en Meta Ads y terminan en clientes cerrados.

## 3. Solución paso a paso

1. **Escribir las reglas por rama.** Un archivo por rama en el repo (`reglas/art.md` ya tiene borrador, subido a `main`). Contiene: quién puede consultar, quién no califica, promesas prohibidas. La consultora las aprueba y las mantiene.
2. **La consultora lanza la revisión a mano** cuando termina de guionar a un cliente, indicándole a Claude el Doc de guiones del mes (a confirmar: link o nombre del cliente).
3. **Claude lee el Drive del cliente:** rama y datos particulares, y carga las reglas de esa rama.
4. **Claude revisa cada guion**, con foco en los 3 de publicidad (7, 8 y 9), contra los filtros de la rama y los criterios generales: tono, estructura, duración, ortografía.
5. **Claude deja comentarios directamente en el Google Doc:** veredicto (aprobado / ajustar), fallas (primero las de filtro por rama) y sugerencia concreta de corrección. Nunca escribe al cliente ni modifica el texto original.
6. **La consultora corrige y envía** los guiones al cliente.

Depende de: conectores de Google Drive y Google Docs conectados en claude.ai, y de probar con un Doc de prueba que se puedan dejar comentarios (no confirmado).

## 4. Impacto estimado

Cálculo con los datos que dieron (suponiendo una revisión por cliente por mes, mínimo 10 minutos):

| | Mínimo | Máximo |
|---|---|---|
| Clientes | 11 × 12 = 132 | 11 × 15 = 165 |
| Tiempo de revisión por mes (equipo) | 132 × 10 min = **22 h** | 165 × 10 min = **27,5 h** |
| Por consultora, por mes | 120 min = **2 h** | 150 min = **2,5 h** |

- Son **horas de revisión manual como piso**. Como los 10 minutos son un mínimo, el tiempo real es mayor.
- La consultora sigue leyendo los comentarios y corrigiendo, así que el ahorro es una parte de ese tiempo, no todo. Hay que medirlo en una prueba con 1 o 2 consultoras antes de dar un porcentaje.
- **El impacto más grande no es el tiempo:** es evitar el mes de pauta mal invertida y el retrabajo de grabación y edición cuando un video sale mal filtrado. Para ponerle número hace falta saber cuánto se invierte por cliente por mes y qué porcentaje de videos falla hoy (sin dato todavía).

## Pendientes abiertos

- Pregunta 12: qué le da la consultora al revisor (recomendado: link del Doc del mes).
- Confirmar que los 10 minutos son por cliente por mes.
- Conectores de Google: conectar y probar que dejen comentarios.
- Reglas del resto de las ramas (hoy solo ART tiene borrador; in itinere confirmado como que califica).
