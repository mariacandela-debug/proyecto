# Pitch · Revisor de guionado

Se presenta con la web **`propuesta-revisor.html`**, en una sola versión de 17 hojas. Cada hoja entra entera en la pantalla y, si no entra, se achica sola: nunca hay que scrollear. Cada toque del control (flecha, Avanzar página o espacio) pasa al paso siguiente. En "Atraer y filtrar", "Cómo revisa" y "Probalo", el mismo toque avanza la animación.

Teclas:
- **P o F5:** presentar
- **N:** notas
- **I:** índice (para saltar a una hoja)
- **B:** pantalla negra

**El tiempo:** con 17 hojas, 10 minutos dan unos 35 segundos por hoja. Las hojas de contexto (Por qué pasa, Las ramas, Qué no hace, Qué cambia) se pasan en una frase, y el tiempo va a la demo, la prueba y el impacto.

| # | Hoja | Qué decir |
|---|---|---|
| 1 | Portada | "Soy Cande, consultora. Armé un revisor que lee los guiones publicitarios del mes y me avisa qué no filtra, antes de grabar." |
| 2 | Atraer y filtrar | Sin filtro llegan mezcladas; con filtro, las que no califican quedan afuera. |
| 3 | El costo | Lo caro no es el video, es el mes: un mes de pauta con consultas que el estudio no puede tomar, un cliente que no ve resultados y una renovación en riesgo. |
| 4 | Números | 8 consultoras, 100 estudios, USD 300 mínimo: USD 30.000 por mes dependen del filtro. |
| 5 | Por qué pasa | Los filtros están en la cabeza de cada una. |
| 6 | La propuesta | Lee el Doc del mes, carga los filtros de la rama y advierte. Decide la consultora. |
| 7 | Cómo revisa | Los pasos, de a uno. |
| 8 | Probalo | Un guion por toque. |
| 9 | El informe | Arriba qué cambiar; cada guion dice si se puede grabar. |
| 10 | Qué marca | 6 alertas que no pueden fallar; lo demás, a tener en cuenta. |
| 11 | Las ramas | 11 ramas con sus filtros escritos. |
| 12 | Qué no hace | No corrige, no toca el Doc, no revisa orgánicos. |
| 13 | La prueba | Tres Docs con trampas: antes 23 de 32, ahora 32 de 32. |
| 14 | Qué cambia | "Un criterio escrito que no depende de la memoria de nadie." |
| 15 | Impacto | 16,7 h y USD 30.000 por mes en juego. Si 10 de los 100 estudios pierden un mes: USD 3.000 de pauta sin consultas útiles y 10 clientes sin resultados en la renovación. **Mantenerla: USD 0 extra** (por uso ~USD 30) y 1 h por mes. |
| 16 | Hoja de ruta | Hoy → piloto de 3 meses → las 8. Qué medimos. |
| 17 | Cierre | La cita de Bezos: "Las buenas intenciones no funcionan. Los mecanismos sí." No alcanza con que cada consultora quiera hacerlo bien: hace falta un mecanismo, y eso es el revisor. Después el pedido del piloto. |

**Si preguntan cuánto tiempo ahorra:** se mide en el piloto de 3 meses con 1 o 2 consultoras. De palabra no se puede saber. Y aunque la revisión tome unos minutos, es mucho menos que un mes de campaña con un guion que no filtra.

## Demo en vivo (si hay tiempo o la piden)

1. **Antes del turno:** abrí Claude Code con la cuenta del DesafIA, el repo y Drive conectado. Dejá un Doc de la carpeta de datos ficticios abierto y la conversación nueva.
2. **En vivo:** escribí `revisor de guionado` y pegá el link del Doc. Confirmá la pestaña. Mostrá el resumen en el chat y abrí el informe.
3. **Plan B:** si Claude tarda o falla, mostrá la hoja "El informe" (es real, generado por la skill con un Doc ficticio) y el informe de ejemplo `informe/ejemplo-datos.json` armado.

## Grill me · preguntas del jurado para ensayar

1. **¿Cuánto cuesta por mes?** USD 0 extra; por uso, ~USD 0,15 por revisión, ~USD 30 por mes para toda la cartera; ~1 h por mes de mantenimiento.
2. **¿De dónde salen las 16,7 horas?** 100 clientes × 10 minutos por mes ÷ 60. Es el piso: el piloto mide los minutos reales.
3. **¿Y los USD 3.000?** Es un escenario: 10 de los 100 estudios (1 de cada 10) con un guion que no filtra durante un mes × USD 300. El porcentaje real se mide en el piloto.
4. **¿Qué pasa si se equivoca?** Cada alerta trae la frase y el porqué: un error se ve en segundos. Si se le pasa algo, es el mismo riesgo que hoy, pero con un segundo par de ojos.
5. **¿Por qué no una automatización?** Porque el criterio final es de la consultora y no se le manda nada al cliente. Una automatización que manda comunicaciones necesita aprobación y saca a la consultora del medio.
6. **¿Lo puede usar otra consultora mañana?** Sí: se escribe "revisor de guionado" y el link del Doc. No hace falta capacitación.
7. **¿Cómo se actualizan los criterios?** Están escritos en archivos de texto, uno por rama. Los criterios de LexUp se cambian solo con aprobación, y cada cambio se vuelve a probar con la clave de las pruebas.
8. **¿Y si el Doc está desordenado (sin etiquetas, dos ramas, otra pestaña)?** Lo probamos: confirma la pestaña, decide la rama de cada guion y pregunta una sola vez por los que no tienen etiqueta.
9. **¿Datos sensibles?** Solo lee; no guarda nada ni le escribe al cliente. En el concurso usamos solo datos ficticios.
10. **¿Por qué no revisa el hook o la creatividad?** Porque es subjetivo. Revisa lo que no puede fallar: plazos, público, promesas, duración, plataforma y datos.
11. **¿Qué gana el estudio?** Consultas que se pueden cerrar, menos pauta tirada.
12. **¿Qué falta?** Medir en el piloto, las ramas sin avatar (marcas, amparos de salud) y dejar las alertas como comentarios en el Doc.
13. **¿Lo hiciste vos?** "Lo diseñé yo: las reglas salen de cómo revisamos y de los avatares. Lo construí y lo probé con Claude Code."
14. **¿Cuánto tarda?** Un par de minutos por Doc, contra revisar desde cero.
15. **¿Y si Claude no está disponible?** Se revisa a mano como hoy, con el mismo checklist escrito en `reglas/general.md`.
