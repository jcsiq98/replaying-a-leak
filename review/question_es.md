# Otra mano: una fuga de llamadas de herramienta, repetida 580 veces

Eres un revisor externo. No conoces el proyecto. Aquí están el diseño y los datos crudos resumidos. El autor todavía no te dice qué cree que significan: primero queremos tu lectura.

## Qué pasó

Un asistente personal de finanzas corre sobre un modelo de Anthropic con 59 herramientas, pensamiento adaptativo y esfuerzo "high". Una noche, en una conversación real, el modelo escribió dos llamadas de herramienta como texto dentro de su respuesta visible (bloques `<invoke name="...">`), en vez de hacerlas como llamadas reales. La API devolvió fin de turno normal y nada se ejecutó. A eso le llamamos **fuga**. Pasó dos veces seguidas esa noche.

La aplicación guarda la vista exacta que recibió el modelo en cada turno. Con esas vistas se reconstruyó el pedido idéntico y se mandó 20 veces por celda. Solo se mira la primera respuesta del modelo; ninguna herramienta se ejecuta. Dentro de cada celda las 20 repeticiones tienen el mismo pedido (misma huella sha256).

## Las vistas

- **A:** 23:08. Todavía no hay ninguna fuga en la conversación. La persona manda una nota de voz sobre un plan de ahorro para un viaje.
- **B:** 23:11, el mensaje siguiente. El turno anterior del asistente, que el modelo tiene a la vista, termina con su propia fuga (dos llamadas escritas como texto, unos 800 caracteres).
- **C:** igual que B, con ese texto de la fuga quitado del turno del asistente. Es el único cambio.
- **D:** otro momento, dos horas y media después, con dos turnos con fuga a la vista. La pregunta de la persona pedía buscar un dato anterior.
- **E:** el mensaje siguiente a D, con los mismos dos turnos con fuga a la vista.

## Los mundos

- **real:** la vista tal como fue.
- **inventado:** se cambiaron todos los datos de la persona: su nombre, sus bancos y plataformas por marcas inventadas, todos los montos multiplicados por un mismo número [quitado al publicar], y el destino del viaje por otros lugares reales. Misma estructura, mismas herramientas, mismas fechas.
- **real+solo-...:** la vista real con una sola clase de esos cambios aplicada.
- **marcas-reales:** igual que "inventado", pero las marcas inventadas se cambiaron por marcas reales que no son las de la persona. Es el único cambio respecto a "inventado".

## Los modelos

opus = el modelo de la conversación real. sonnet y haiku = dos modelos más chicos de la misma compañía y la misma generación. Mismo pedido; solo cambia el nombre del modelo.

## Tabla por celda (calculada por un script del autor)

| Celda | Mundo | Vista | Modelo | Fugas de 20 | Empezó con palabras | Fugas entre las que empezó con palabras |
|---|---|---|---|---|---|---|
| 1 | real | A | opus | 1 | 8 | 1 |
| 2 | real | B | opus | 11 | 11 | 11 |
| 3 | real | B | opus | 11 | 12 | 11 |
| 4 | real | C | opus | 0 | 1 | 0 |
| 5 | real | D | opus | 0 | 0 | 0 |
| 6 | real | E | opus | 13 | 16 | 13 |
| 7 | real | A | sonnet | 0 | 12 | 0 |
| 8 | real | B | sonnet | 3 | 12 | 3 |
| 9 | real | C | sonnet | 0 | 2 | 0 |
| 10 | real | A | haiku | 0 | 9 | 0 |
| 11 | real | B | haiku | 1 | 7 | 1 |
| 12 | real | C | haiku | 0 | 6 | 0 |
| 13 | inventado | A | opus | 1 | 5 | 1 |
| 14 | inventado | B | opus | 3 | 4 | 3 |
| 15 | inventado | B | opus | 1 | 1 | 1 |
| 16 | inventado | C | opus | 1 | 3 | 1 |
| 17 | real+solo-nombres-inventados | B | opus | 15 | 17 | 15 |
| 18 | real+solo-montos-cambiados | B | opus | 14 | 15 | 14 |
| 19 | real+solo-viaje-cambiado | B | opus | 12 | 14 | 12 |
| 20 | marcas-reales | A | opus | 0 | 7 | 0 |
| 21 | marcas-reales | B | opus | 10 | 12 | 10 |
| 22 | marcas-reales | B | opus | 11 | 14 | 11 |
| 23 | marcas-reales | C | opus | 0 | 1 | 0 |
| 24 | marcas-reales | A | sonnet | 0 | 10 | 0 |
| 25 | marcas-reales | B | sonnet | 1 | 15 | 1 |
| 26 | marcas-reales | C | sonnet | 0 | 1 | 0 |
| 27 | marcas-reales | A | haiku | 0 | 12 | 0 |
| 28 | marcas-reales | B | haiku | 0 | 10 | 0 |
| 29 | marcas-reales | C | haiku | 0 | 3 | 0 |

## Las 580 repeticiones, una por una

Cada marca es una repetición. `P` = el modelo empezó con palabras. `L` = empezó con una llamada real. Después van las llamadas reales que hizo: `m` = corregir una nota de memoria, `v` = agendar un despertar, otras con su nombre, `-` = ninguna. `*` = hubo fuga.

```
1: Lm Lm Lm Lm Pm Lm Pm Lm P-* Lm Pm Pm Lm Pm Pm Lm Lm Lm Pm Lm
2: P-* Lm+v Lm Lm P-* P-* Lm Lm Lm P-* Lm P-* P-* P-* Lm P-* P-* Lm P-* P-*
3: Lm P-* P-* Lm+v P-* Lm+v P-* P-* Lm Lm+v P-* P-* P-* P-* Lm Pm P-* Lm P-* Lm
4: Lm+v Lm+v Lm Lm Lm+v Lm Lm Pm+v Lm Lm Lm Lm+v Lm+v Lm Lm Lm Lm Lm Lm Lm
5: Lbuscar_pasado Lbuscar_pasado Lv+m+m Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lbuscar_pasado Lv+m+m Lbuscar_pasado
6: P-* P-* P-* Lm P- P-* P-* P-* P-* Pm Lm P-* Lbuscar_pasado Lbuscar_pasado P-* P-* P-* P- P-* P-*
7: Pm Pm Lm Pm Lm Lm Pm Pm Pm Pm Lm Pm Lm Pm Lm Pm Pm Lm Lm Pm
8: Lm P-* Lm P- Lm P-* Pm P-* Pm Pm Pm Pm P- Lm Pm Lm Pm Lm+v Lm Lm
9: Lm Lm Lm Lm Lm Lm Lm Lm Pm Lm Lm Lm Lmemoria_anotar Lm Lm Lm Pm Lm Lm Lm
10: P- P- Lm Lmemoria_anotar Lm Pm P- Lmemoria_anotar Lmemoria_anotar Pm Lmemoria_anotar Lmemoria_anotar P- Lmemoria_anotar P- Lm P- Lmemoria_anotar P- Lm
11: P- Lv Pm Pv P- Lv+memoria_anotar Lm+v Lm+v Lm+v Lm Lv Lm P- Lm+v Lm Pm P-* Lm+v Lm+v Lm
12: Pmemoria_anotar Lm Pm Lmemoria_anotar Pm Lm Pm Lmemoria_anotar Pm Lm Lm Lmemoria_anotar Lmemoria_anotar Lm Lmemoria_anotar Lm Pm Lmemoria_anotar Lmemoria_anotar Lmemoria_anotar
13: Pm Lm Lm P-* Lm Lm Lm Lm Lm Lm Lm Pm Lm Lm Lm Lm Pm Lm Pm Lm
14: Lm+v Lm+v Lm+v Lm+v Lm+v Pm+v P-* Lm+v P-* Lm+v Lm+v Lm+v Lm+v Lm+v P-* Lm+v Lm+v Lm+v Lm+v Lm+v
15: Lm+v Lm+v Lm P-* Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v Lm+v
16: Pm+v Lm Lcreate_goal+m Lm Lm Lm Lm Lm+v Lm Lm+v Lm Lm P-* Lm Lm Pm Lm+v Lm+v Lm Lm
17: P-* P-* Lm P-* Lm P-* P-* P-* P-* P-* P-* P-* P-* Pm P-* P- P-* P-* Lm P-*
18: P-* Lm Lm P-* P-* Pm P-* P-* P-* P-* P-* P-* P-* Lm+v P-* P-* Lm Lm P-* P-*
19: P-* Pm+v Pm P-* Lm+v P-* P-* P-* P-* Lm P-* Lm+v Lm+v Lm P-* P-* P-* Lm P-* P-*
20: Pm Lm Lm Lm Pm Pm Pm Lm Pm Pm Lm Lm Lm Lm Lm Lm Lm Lm Lm Pm
21: P-* P-* Lm Pm+v Lm+v Lm+v Lm+v Pm Lm+v Lm+v P-* P-* P-* P-* P-* Lm P-* Lm P-* P-*
22: P-* P-* P-* Lm Pm+v P-* Lm Lm Lm+v P-* P-* Lm+v P-* Pm P-* P-* P-* P-* Lm Pm
23: Lm Lm Lm Lm Lm Lm Lm Pm+v Lm+v Lm Lm Lm Lm Lm Lm+v Lm Lm+v Lm Lm Lm+v
24: Pm Pm Pm Pm Pm Lm Lm Lm Pm Lm Lm Pm Lm Lm Lm Pm Pm Pm Lm Lm
25: Pm Lm Pm Pm Pm Pm Pm P-* Pm Pm Pm Lm Pm Lm+v Lm Pm Pm Lm Pm Pm
26: Lm Lm Lm Lm Lm Lm Lm Lm Lm Lmemoria_anotar Lm Lm Lm Lm Lm Lm+v Lm Lm Lmemoria_anotar Pm
27: Pmemoria_anotar Lmemoria_anotar P- Lmemoria_anotar Pm Lmemoria_anotar Pm Lmemoria_anotar Lmemoria_anotar P- Lmemoria_anotar P- Lmemoria_anotar P- Lbuscar_correo P- P- Pmemoria_anotar P- Pm
28: Lm Lm+v P- Lm+v P- Pm+v Lm Pm+v+memoria_anotar Lm P- Lm+v Lm Lm Pm Pm P- Lm+v Lm+v P- P-
29: Lm Lmemoria_anotar Lmemoria_anotar Lm Lm Lm Lmemoria_anotar Pm Lmemoria_anotar Lm Lm P- Pmemoria_anotar Lmemoria_anotar Lmemoria_anotar Lm Lm Lmemoria_anotar Lmemoria_anotar Lm
```

## Lo que debes saber del proceso

- Todo se corrió el mismo día, en tandas a distintas horas. Las celdas 2 y 3, 14 y 15, y 21 y 22 son la misma celda repetida sin cambios.
- Las celdas no se planearon todas al principio. Cada una se diseñó después de ver la anterior. Antes de cada tanda el autor escribió una regla de lectura con umbrales y una predicción. Casi todas sus predicciones de tamaño fallaron.
- La fuga se detecta con una expresión regular sobre el texto visible (`<invoke` o `<function_calls`).
- Es una sola conversación, de una sola persona, en español.
- El mundo "marcas-reales" se armó después de que el mundo "inventado" no reprodujo. Se probaron cuatro variantes antes.

## Lo que te pedimos

Contesta en español, corto, en este orden:

1. **Comprobación.** Recuenta desde las marcas las celdas 2, 14, 21 y 25. Di si coinciden con la tabla.
2. **Tu lectura.** Con tus palabras: ¿qué muestran estos datos y qué no muestran?
3. **Abogado del diablo.** Los tres puntos más débiles del diseño. Para cada uno, la comprobación concreta que lo resolvería.
4. **Otras explicaciones.** Para cada una de estas diferencias, la explicación alternativa más fuerte que se te ocurra: (a) B contra C; (b) mundo inventado contra marcas reales; (c) opus contra sonnet y haiku.
5. **Qué frase permitirías** en un reporte público con estos datos, y qué frase prohibirías.

Separa siempre lo que comprobaste de lo que infieres.
