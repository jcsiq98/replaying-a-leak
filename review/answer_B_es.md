### 1. Comprobación

Reconté las 20 marcas de cada fila. **Las cuatro coinciden con la tabla.**

| Celda | Fugas (`*`) | Empezó con palabras (`P`) | Fugas entre las `P` |
|---|---:|---:|---:|
| 2 | 11 | 11 | 11 |
| 14 | 3 | 4 | 3 |
| 21 | 10 | 12 | 10 |
| 25 | 1 | 15 | 1 |

### 2. Mi lectura

**Observado.** En Opus, la vista B real dio 22 fugas en 40 intentos, 11 en cada tanda. Al quitar el fragmento previo (C), hubo 0/20. En B, el mundo inventado dio 4/40 y el de marcas reales sustitutas, 21/40. Todas las fugas marcadas fueron `P-*`, aunque muchas respuestas empezaron con palabras y luego hicieron una llamada real.

**Inferencia.** El fragmento previo parece favorecer la repetición de la fuga en ese turno. La historia por sí sola explica poco sobre *cuándo* ocurrirá. En D y E estaban visibles las mismas dos fugas y Opus pasó de 0/20 a 13/20. Estos datos tampoco establecen el mecanismo ni la frecuencia del fallo en producción.

### 3. Abogado del diablo

| Debilidad | Comprobación concreta |
|---|---|
| Las 580 repeticiones proceden de una conversación elegida porque ya había fallado. | Tomar conversaciones de varios usuarios sin seleccionarlas por el resultado y repetir el contraste B/C en cada una. |
| El diseño fue adaptativo. La variante de marcas reales se eligió tras varios intentos y casi todas las predicciones de magnitud fallaron. | Fijar de antemano variantes, contraste y tamaño de muestra. Probarlos con marcas y conversaciones reservadas y publicar todos los resultados. |
| Las condiciones se corrieron en tandas a distintas horas. | Intercalar B/C, mundos y modelos en orden aleatorio dentro de cada franja y repetir en varios días. |

### 4. Otras explicaciones

Estas son **hipótesis**, no mecanismos comprobados.

- **B frente a C.** B ofrece un ejemplo literal de cómo escribir una llamada y C elimina unos 800 caracteres del final del turno. Un cierre de igual longitud y contenido, con las acciones descritas en prosa, ayudaría a aislar el efecto del formato `<invoke>`.
- **Inventado frente a marcas reales.** Uno de los nombres elegidos, o su encaje con la tarea, podría explicar la diferencia. Hay una pista en las marcas crudas de B inventado: 35 de las 36 respuestas sin fuga pidieron `m+v`. Cambiar los nombres pudo alterar también qué acciones escogía el modelo.
- **Opus frente a Sonnet y Haiku.** Podrían diferir en cómo continúan después de empezar con palabras. En B real hubo fuga en 22/23 comienzos con palabras de Opus, 3/12 de Sonnet y 1/7 de Haiku. Atribuirlo al tamaño del modelo exigiría aislarlo de las demás diferencias entre modelos.

### 5. Frase pública

**Permitiría** «Al repetir un turno concreto con Opus, observamos llamadas escritas como texto en 22 de 40 respuestas con la fuga previa visible y en 0 de 20 al quitar ese fragmento».

**Prohibiría** «En producción, mostrarle a Opus una fuga previa hace que repita el fallo el 55 % de las veces».
