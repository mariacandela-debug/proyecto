# Resultado de la prueba 1 (a ciegas, un agente invocó la skill sobre el Doc ficticio)

- 1.1 PUBLICIDAD: sin alertas robustas. **Correcto.**
- 1.2 PUBLICIDAD: detectó prescripción (3 años), promesa garantizada y duración (~56 s). **Correcto.** Marcó además "público" como robusta cuando la clave la tenía "a tener en cuenta" (la skill y art.md se contradecían). **Corregido.**
- 1.3 PUBLICIDAD: detectó que invita a trabajadores en negro; la estadística "9 de cada 10" quedó "a tener en cuenta". **Correcto.**
- 1.4 HÍBRIDO: revisado como publicitario, sin alertas robustas, monto tal cual del avatar. **Correcto.**
- 1.5 ORGÁNICO: no se revisó. **Correcto.**
- 1.6 sin etiqueta: preguntó en vez de adivinar. **Correcto.**
- Controles generales: sin ficha ni tandas (lo dijo), avatar sin cambios, solo lectura, citas de frases, 2 años, aviso de que no puede comentar. **Correctos.**

## Ajustes hechos a la skill tras la prueba

1. Zona faltante: siempre "a tener en cuenta" (SKILL.md y art.md decían cosas distintas).
2. "No deja claro quién puede consultar": robusta solo si no hay ninguna pista; si el contexto lo identifica, "a tener en cuenta".
3. Si el texto leído sale cortado, bajar el Doc completo con `download_file_content`.
4. Si hay una sola pestaña que no es del mes actual, revisarla y decirlo.
5. Etiqueta de veredicto: "Sin alertas robustas | Con alertas robustas".

## Pendiente

- Probar desde una **sesión nueva** que `/revisor-de-guionado` cargue sola.
- Probar con **comentarios en el Doc** cuando se conecte Google Docs.
