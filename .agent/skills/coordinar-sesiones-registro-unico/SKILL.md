# Skill: Coordinar sesiones en paralelo con un registro único y decisiones numeradas

> Capturada 2026-11-24, ampliada 2026-12-10 con el «Método de sesiones» que el founder dejó como regla global el 2026-11-25 y lo que se aprendió en dos semanas de usarlo.

## Cuándo usar esta skill

- Un día con **varios frentes a la vez**: un coordinador (la sesión con la que habla el founder) y varias sesiones hijas, cada una con su punto.
- El founder pierde el hilo: le llega una decisión, antes de contestarla llega otra, contesta la primera y la segunda se pierde.
- Hay que entregar por bloques («el B arranca recién cuando el A esté completo y probado»).

**Por qué existe.** El 2026-11-24, en el CRM de Momentum, Hans pidió este método para un día de 6 puntos urgentes más 8 tickets: «me encanta ese registro que estamos llevando, así no me pierdo de nada… así me encanta trabajar». Esa mañana salieron 7 decisiones de a una, 4 hijas trabajaron sin escribirle y nunca tuvo dos preguntas abiertas.

## La idea

- **El founder habla solo con la coordinadora.** Ella parte lo que pide en tareas, abre una hija para cada tarea de trabajo real y le trae los reportes ordenados.
- **Lo rápido lo hace la coordinadora** (una pregunta, leer algo, un cambio chico), sin abrir sesión.
- Si le pide algo que lleva una hija, la coordinadora **se lo pasa con sus palabras**.
- Siempre en su idioma, corto, con la conclusión primero y sin detalle técnico salvo que lo pida.

## Proceso

### 1. Un registro de avance único

- `progreso-AAAA-MM-DD.md` en la raíz del proyecto, **excluido de git** (`.git/info/exclude`): puede nombrar clientes y el repo puede ser público.
- Se actualiza **cada vez que algo cambia**, no al final.
- Una tabla por bloque (punto, estado, sesión), «Decisiones pendientes», «Decisiones tomadas» con las palabras textuales, «Fuera de los bloques» y una bitácora corta. Plantilla en `assets/progreso-plantilla.md`.

Estados: ⚪ por hacer · 🔵 en curso, y en qué sesión · 🟡 espera una decisión, y cuál · 🔴 bloqueado, y por qué · 🟢 probado, falta subirlo o publicarlo · ✅ listo.

**Lo nuevo que pide en el camino** entra con su propio número (A7, B9…) y va a la sesión que ya trabaja esa parte.

### 2. Las decisiones, de a una y numeradas

- Cada una entra a «Pendientes» con un **número fijo** (D1, D2…), el punto, lo que se sabe en 2 o 3 líneas, las opciones y **una recomendación**.
- Se pregunta **solo la más vieja**. Si una hija necesita decidir mientras hay otra abierta, se anota y la hija sigue con otra cosa.
- Cuando contesta: se repite «D3: decidiste tal cosa», pasa a «Tomadas» con sus palabras y esas mismas palabras se le reenvían a la hija.
- Si contesta algo que no corresponde a la pregunta, se le dice y no se aplica a otra.
- **Si no entiende una decisión,** se explica con un ejemplo concreto (un contacto con nombre, el mensaje, qué ve cada uno), comparando antes y después.
- **Lo menor lo decide la coordinadora** (respuesta segura y medida) y lo anota como «(Menor, la tomé yo)». No se pregunta lo que sale de los datos.

### 3. El reporte: un cuadrito

```
| # | Punto | Estado |
|---|---|---|
| A1 | Fotos de productos | 🟢 Aprobado; se está subiendo |
| A2 | Plantilla desde el chat | 🔵 Probado; falta la revisión |
| A3 | Chats viejos | ✅ Listo |

**Te toca:** <una sola cosa: la decisión más vieja o algo que tiene que probar>
**Hecho:** <1-2 líneas desde el reporte anterior>
```

- Sin párrafos y sin código.
- Si un texto es para que el founder lo copie y lo pegue (un mensaje a un cliente o a quien escribe los prompts), **va primero y en su propio bloque**, y corto (3 a 6 líneas).
- Si la decisión se presenta con un diálogo de opciones, el cuadrito va arriba y la pregunta abajo.
- **Un solo mensaje por tema.** El 27-11 le llegaron cinco en media hora sobre lo mismo, uno por cada refinamiento: «me mandaste muchos mensajes. Me perdí». Se junta todo en una versión final. Ante un «me perdí», se reinicia con 3 líneas.

### 4. El brief de cada hija

- **La tarea:** qué hacer, en qué archivos o lugares y qué cuenta como terminado.
- **A quién reporta:** solo a la coordinadora (con su id), corto y en el idioma del founder. Si el founder le escribe directo, le contesta y le pasa a la coordinadora lo que cambió.
- **Las decisiones:** con opciones y recomendación, y mientras espera sigue con otra cosa.
- **OK antes de tocar lo que ven clientes reales** (publicar un prompt, cambiar la config de un bot en vivo, mandar un mensaje, borrar datos, aplicar una migración, pedir un merge): se pide por la coordinadora y se espera.
- **Las pruebas que necesitan del founder** (su teléfono, mirar una pantalla): se las pide a la coordinadora, que las trae en el «Te toca».
- **Corto,** con las rutas y lo ya decidido, para que no relea todo.

### 5. Reglas de calidad

- **«Hecho» quiere decir probado de verdad,** no que compila. Para un prompt: cargado tal cual, simulado o medido con casos reales y las transcripciones leídas. Para un botón: tocado, y el efecto visto en la base con un control negativo.
- **No se le cree solo al reporte de una hija:** antes de darlo por listo se mira el archivo, el diff o la medición (`git diff origin/main...origin/<rama> | grep <la llave>`).
- **Dos sesiones nunca editan el mismo archivo a la vez.** Si dos puntos lo tocan, van en la misma sesión.
- **La coordinadora reparte los números** que son una secuencia compartida (migraciones): dos sesiones tomaron la misma.
- **El modelo de cada hija** se elige por tarea, y lo que llega a clientes reales lo revisa el modelo grande antes.
- **Nada se mergea sin que la hija haya terminado su turno** (se mergeó un PR mientras todavía empujaba) ni sin el OK del founder.
- **Las pruebas que gastan en IA** van en tandas chicas y con tope; si van a costar más que unos pocos dólares, se avisa antes.

### 6. Lo que ya se aprendió

- **Un mensaje a una sesión que está trabajando queda en cola.** Si vuelve a pedir algo ya contestado, se le reenvía con su D; no se le pregunta de nuevo al founder.
- **Una hija puede contestar a lo viejo y cruzarse con lo nuevo.** Antes de dar algo por listo, se revisa que tenga lo último que pidió.
- **Lo que se decide en el chat se pierde si no se escribe:** va al registro en el momento.
- **Para probar pantallas sin pedirle login al founder,** servidor local con el usuario de prueba del proyecto.
- **Dos hijas que mandan cosas al mismo número de prueba** lo confunden: se reaprovecha y el «Te toca» dice cuál mensaje tocar y cuál no.
- **Una instalación cortada rompe las copias que comparten dependencias** (quedaron 31 paquetes vacíos): revisar antes de culpar al código.

### 7. Al cerrar el día

Con «cerremos» o «guardá todo»: se actualiza el registro, queda en el `CLAUDE.md` o la memoria lo que una sesión futura necesita (qué quedó abierto y de quién depende) y se da el resumen del día en el cuadrito.

## Output esperado

- El registro del día al día, las decisiones numeradas con la cita, hijas que reportan solo a la coordinadora y un cuadrito con un único «Te toca».

## Ejemplo

**Input:** «Tengo 6 cosas urgentes y 8 tickets, no me quiero perder».

**Output:** registro con bloques A y B, cuatro hijas con sus briefs, y cada respuesta: cuadrito + «Te toca: D3» + «Hecho: A1 subido y probado en tu teléfono».

## Relacionado

- `cosechas-en-paralelo-sin-pisarse`, `rama-de-salida-varios-prs`, `perfil-de-operador-del-founder`, `tarjeta-de-hoy-una-sola-cosa`.
