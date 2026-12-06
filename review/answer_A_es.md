> Nota: el aviso de inicio pide primero el "regreso del camino". Para hacerlo tendría que leer el archivo completo, y este mensaje prohíbe usar herramientas y me pide responder como revisor externo. Por eso respondo solo el encargo. Si quieres el regreso primero, dímelo.

## 1. Comprobación *(comprobado, contando marca por marca)*

| Celda | Fugas | Empezó con palabras | Fugas entre esas | ¿Coincide? |
|---|---|---|---|---|
| 2 | 11 | 11 | 11 | Sí |
| 14 | 3 (pos. 7, 9, 15) | 4 | 3 | Sí |
| 21 | 10 | 12 | 10 | Sí |
| 25 | 1 (pos. 8) | 15 | 1 | Sí |

Las cuatro celdas tienen 20 marcas.

Además revisé las 29 líneas. **Todas las fugas son `P-*`.** Ninguna empieza con llamada real y ninguna va acompañada de una llamada real. Por eso la última columna de la tabla siempre repite la de "Fugas" y no aporta información nueva.

## 2. Mi lectura

**Lo que muestran (inferencia, sobre datos sólidos dentro de esta conversación):**
- **La primera fuga fue rara.** En la vista A hubo 1 de 20 en el mundo real, 1 de 20 en el inventado y 0 de 20 en marcas reales. Lo de las 23:08 pudo ser mala suerte de muestreo.
- **Con la fuga a la vista, opus la repite mucho.** En la vista B (mundo real) suma 63 de 100 entre las celdas 2, 3, 17, 18 y 19. En la vista C, 0 de 20. La diferencia es enorme para n=20 (Fisher, p<0.001).
- **El mecanismo parece de dos pasos.** Primero, la fuga previa hace que el modelo empiece con palabras más seguido: en C solo 1 de 20 empezó así. Segundo, cuando empieza con palabras en B, casi siempre fuga: 22 de 23 en el mundo real. En A, empezar con palabras rara vez termina en fuga: 1 de 8.
- **La fuga previa no basta por sí sola.** En D, con dos fugas a la vista, hubo 0 de 20, y las 20 repeticiones empezaron con una llamada real (`buscar_pasado`). Cuando la pregunta pide una herramienta de inmediato, no hay fuga.

**Lo que no muestran:**
- Que esto pase fuera de esta conversación, de esta persona o del español.
- Una tasa general de fuga.
- Que las marcas sean la causa.
- Que opus sea en general más propenso que los otros modelos.
- Por qué ocurrió la primera fuga.

## 3. Abogado del diablo: los tres puntos más débiles

1. **Caminos que se bifurcan y tandas a distintas horas.** Cada celda se diseñó después de ver la anterior. Se probaron cuatro variantes antes de "marcas-reales". Las corridas fueron en horas distintas, así que pudo haber deriva del servicio.
   - **Comprobación:** una sola tanda prerregistrada, con orden aleatorio e intercalado. Celdas A, B y C × mundos real, inventado y marcas-reales, con 50 repeticiones cada una. Incluir varias versiones independientes de marcas inventadas y de marcas reales, no una sola de cada una.

2. **La manipulación de C cambia más de una cosa.** Quitar 800 caracteres cambia la longitud, cómo termina el turno y qué menciona. En particular, desaparecen los nombres de las herramientas y la sintaxis `<invoke`.
   - **Comprobación:** agregar tres variantes de C:
     - C′: el texto de la fuga reemplazado por prosa neutra del mismo largo.
     - C″: las mismas acciones descritas en lenguaje natural, sin etiquetas.
     - C‴: las llamadas convertidas en llamadas reales, con su resultado.

     Así se separa "la sintaxis vista" de "la estructura del turno".

3. **El detector y la reconstrucción no están validados.**
   - La expresión regular puede perder fugas en otros formatos, como JSON o etiquetas con otro prefijo.
   - Hay respuestas `P-` sin fuga (dos en la celda 6, y varias en las celdas 8, 10, 11, 27 y 28) que nadie ha leído.
   - La huella sha256 garantiza que las 20 repeticiones son iguales entre sí, no que sean iguales al pedido original de producción. Por ejemplo, el original pudo tratar distinto los bloques de pensamiento anteriores.
   - **Comprobación:** leer a mano todas las `P-` y una muestra de las `*`. Además, comparar la huella con el pedido que quedó registrado en producción, si existe.

Fuera de estos tres, la limitación más grande es que n=1 conversación. Se resuelve inyectando la misma fuga en otras conversaciones y otros idiomas.

## 4. Otras explicaciones *(todas son inferencia)*

- **(a) B contra C.** La explicación alternativa más fuerte: no es que la fuga "enseñe el formato", sino que en B las acciones del turno anterior quedaron sin hacer. El modelo intenta retomarlas narrando primero, y al narrar copia el formato más cercano que tiene en contexto. En C esas acciones no existen, así que empieza directo con la llamada. La prueba es C″ / C‴.

- **(b) Inventado contra marcas-reales.** Hay dos alternativas fuertes:
  - **Ruido más selección.** Se eligió, entre cinco variantes, la que "devolvió" el efecto.
  - **El modelo reconoce el escenario como de prueba.** Las marcas inventadas pueden sonar a datos de prueba y volver al modelo más cuidadoso: en el mundo inventado empezó con palabras solo 4 o 1 veces de 20. Pero cuando empezó con palabras, siguió fugando: 4 de 5.

  Además hay una inconsistencia que necesita aclararse. "real+solo-nombres" no bajó (15). Si ese cambio incluía las marcas, entonces las marcas solas no explican nada y el efecto viene de una interacción entre cambios, o es ruido.

- **(c) Opus contra sonnet y haiku.** El contexto es de opus: la fuga la escribió opus. Para los otros dos modelos es un estilo ajeno. Además, el pensamiento adaptativo y el esfuerzo "high" pueden comportarse distinto en cada modelo, y el prompt quizá se afinó para opus. Sonnet empieza con palabras igual de seguido (12 de 20) pero rara vez fuga. Eso muestra una diferencia en este contexto, no una diferencia de propensión general. Prueba: generar la fuga previa con cada modelo y registrar los tokens de pensamiento.

## 5. Frases para el reporte

**Permitiría:**
> "En una conversación real, reenviando el mismo pedido 20 veces, opus escribió llamadas como texto en 1 de 20 respuestas sin fuga previa a la vista. Con su propia fuga anterior a la vista fueron 63 de 100, y 0 de 20 al quitar solo ese texto. Toda fuga ocurrió cuando la respuesta empezó con palabras y no hizo ninguna llamada real."

**Prohibiría:**
- "Los modelos de Anthropic filtran llamadas de herramientas" o "la tasa de fuga es X %": es una sola conversación.
- "Las marcas reales provocan la fuga": hubo selección entre variantes y el resultado es inconsistente con "solo-nombres".
- "Opus es más propenso que sonnet y haiku": el contexto lo escribió opus.
- "La fuga se contagia siempre": D lo contradice.
