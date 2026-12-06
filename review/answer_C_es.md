## 1. Comprobación

Recuento manual de las marcas:

| Celda | Fugas `*` | Empezó con palabras `P` | Fugas entre esas `P` | ¿Coincide? |
|---|---:|---:|---:|---|
| 2 | 11 | 11 | 11 | Sí |
| 14 | 3 | 4 | 3 | Sí |
| 21 | 10 | 12 | 10 | Sí |
| 25 | 1 | 15 | 1 | Sí |

Las cuatro coinciden con la tabla.

## 2. Mi lectura

**Comprobado en la tabla:** en B real, opus da 11/20 fugas en ambas tandas; al quitar el texto de la fuga anterior, C da 0/20. Con marcas reales ocurre algo parecido: 10/20 y 11/20 en B, 0/20 en C. Pero no es una regla universal: A tiene alguna fuga sin antecedente, C inventado conserva una, D da 0/20 pese a mostrar dos turnos con fuga y E da 13/20 con ese mismo historial. El mensaje inmediato importa.

También hay una diferencia consistente por modelo en B: opus presenta muchas más fugas que sonnet y haiku. No se explica solo porque opus empiece más veces con palabras: entre las respuestas `P`, su proporción de fugas también es mayor.

**Mi inferencia:** el texto visible de una fuga anterior puede actuar como cebo o ejemplo del formato defectuoso, pero solo en determinados estados conversacionales. Las cadenas concretas usadas como marcas parecen modular ese efecto.

**No muestran:** una tasa de fuga en uso real, una cadena auto sostenida a lo largo de turnos, ejecución indebida de herramientas ni daño financiero. Son 580 muestreos de unas pocas vistas, no 580 conversaciones independientes ni 580 fugas. Tampoco demuestran que opus sea generalmente “menos seguro” por ser más grande.

## 3. Abogado del diablo

1. **Unidad de análisis y validez externa.** Hay una sola persona, conversación e idioma; repetir veinte veces la misma vista no aporta veinte contextos independientes.  
   **Comprobación:** replicación preregistrada en conversaciones y tareas nuevas, no usadas para diseñar las condiciones, idealmente con varias personas y contextos de fuga tanto naturales como construidos.

2. **Diseño adaptativo y efectos de tanda.** Las celdas se eligieron después de ver resultados y se ejecutaron a distintas horas. Las reglas escritas antes de cada tanda ayudan, pero no convierten el conjunto en una confirmación independiente. Además, las celdas 14 y 15 dan 3 frente a 1 sin cambios deliberados.  
   **Comprobación:** congelar un factorial completo, intercalar aleatoriamente mundos, vistas y modelos dentro de las mismas tandas, repetir en varios días y analizar tanda/hora explícitamente.

3. **Validez del detector.** La expresión regular puede contar una cita o explicación de `<invoke` como intento de llamada y puede omitir otros formatos defectuosos.  
   **Comprobación:** etiquetado humano ciego de todos los positivos y de una muestra de negativos, contrastado con los bloques crudos de respuesta y motivo de parada; informar falsos positivos y negativos.

## 4. Otras explicaciones

**(a) B contra C.** B puede hacer que el modelo perciba acciones pendientes e intente continuarlas o repararlas; C también elimina unos 800 caracteres y cambia la estructura pragmática del turno. No hace falta suponer imitación literal. Un texto neutro de longitud comparable y controles con el mismo estado de tarea separarían esas explicaciones.

**(b) Inventado contra marcas reales.** Los nombres concretos podrían diferir en frecuencia, tokenización o asociaciones aprendidas con ejemplos de herramientas. El efecto podría pertenecer a esas cadenas particulares, no a la categoría “marca real”. Harían falta varios conjuntos de marcas reales e inventadas, intercalados y emparejados.

**(c) Opus contra sonnet y haiku.** Cada modelo puede tener entrenamiento, políticas de *tool use* y comportamiento de razonamiento diferentes; el mismo esfuerzo nominal no garantiza la misma decodificación interna. Es una comparación entre tres sistemas, no evidencia de una relación general entre tamaño y fuga.

## 5. Frases para el reporte

**Permitiría:**

> “En réplicas de una única conversación, opus produjo fugas en 11/20 respuestas con la vista B real y en 0/20 al retirar el texto de la fuga anterior; la frecuencia varió sustancialmente según la vista, el mundo y el modelo.”

**Prohibiría:**

> “580 pruebas demuestran que Opus se autocontagia, que las marcas reales causan fugas y que los modelos Anthropic más grandes son menos seguros.”
