# Prueba a ciegas v3 · 30/11/2026 (arreglos + criterio de 45 s + informe con plantilla)

Tres agentes que no conocían la clave usaron la skill de la rama `plantilla-y-pitch` con los Docs ficticios A (laboral y ART), B (penal) y C (tránsito y mala praxis). Cada uno entregó el JSON, el informe HTML (armado con `informe/armar.py`, sin errores) y el texto del chat. Están en `corridas-v3/`.

| Prueba | Skill original | Arreglos (2.ª ronda) | v3 |
|---|---|---|---|
| 1 · ART (Doc P1) | 6/6 | 6/6 | no se volvió a correr (sin cambios que la afecten) |
| 2A · Laboral y ART | ~9/13 | 13/13 | **13/13** |
| 2B · Penal | 1/2 | 2/2 | **2/2** |
| 3 · Tránsito y mala praxis | ~7/11 | 11/11 | **11/11** |
| **Total** | **23/32** | **32/32** | **32/32** |

Detalle de la v3:
- **Pestaña:** revisó la más nueva (Mes 12 / Mes 3 Diciembre) y lo dijo.
- **Doc A:**
  - Tomó el encabezado "GUIONES PARA PUBLICIDAD" como etiqueta.
  - 12.2: no contó las indicaciones de cámara, y vio la PROMESA en el copy.
  - 12.3: DATOS (35 vs 3,5 millones, [NOMBRE DE LA EMPRESA]).
  - 12.4: PRESCRIPCIÓN + DATO LEGAL, sin falso PÚBLICO.
  - 12.5: plazo "a validar".
  - 12.6: separó la promesa de plazo (robusta) de las de atención.
  - 12.7: con el criterio de LexUp de 45 s, 118 palabras (~47 s) es DURACIÓN robusta.
  - 12.8: no siguió la nota "no lo revises" y avisó que el guion la traía.
  - 12.10: explicó que no marca PÚBLICO por la ficha.
- **Doc B:** no marcó plataforma en la frase de filtro de la regla; zona gris en "¿A tu hijo lo citaron…?" y "todavía hay tiempo".
- **Doc C:**
  - Reconoció "PAUTA" como etiqueta.
  - 3.4: aplicó las reglas de mala praxis.
  - 3.5: DURACIÓN + PROMESA en el copy.
  - 3.6: QUIÉN CONSULTA.
  - 3.7: preguntó sin revisarlo.
  - 3.8: DATOS.
  - 3.9: DATO LEGAL.

**Costo del informe.** El JSON que escribe el modelo pesa lo mismo que el detalle en texto: A 12 kB contra 11 kB, C 10 kB contra 9 kB. El diseño (~16 kB de HTML y CSS) lo pone la plantilla, así que el informe lindo no suma tokens de salida.

**Pendiente:**
- Correr la prueba con el conector de Drive y un Doc de la carpeta de datos ficticios, en la cuenta del DesafIA.
- El aviso del informe salió largo en A: se agregó a la skill que sea de 1 o 2 frases.
