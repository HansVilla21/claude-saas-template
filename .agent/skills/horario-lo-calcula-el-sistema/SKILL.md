# Skill: Si está abierto lo calcula el sistema, no el modelo

> Capturada 2026-12-10, de bots de WhatsApp de varios negocios. Medido: clínica cerrada, 12 de 79 pases prometían «en unos minutos».

## Cuándo usar esta skill

- El bot dice «ya te escriben» de noche, o «estamos fuera de horario» en pleno día.
- El prompt le pide al modelo calcular, con el día y la hora, si el negocio está abierto.
- Cualquier dato que sale de una regla fija y una fecha (aperturas, plazos, feriados).

## Proceso

### 1. El horario es un dato, con lectura estricta
Un día por llave (`"07:00-18:00"`, varias franjas, `"cerrado"`; un día que falta es cerrado), días especiales por fecha y feriados. Gana especial, después feriado, después semana. Las franjas que cruzan la medianoche pertenecen al día en que empiezan.

Con **un** error de escritura no se usa nada: las variables valen «sin dato» y el turno anota qué estaba mal. Nunca se rompe el turno.

### 2. El motor da las dos respuestas hechas
`{{ABIERTO_AHORA}}` (sí/no) y `{{PROXIMA_APERTURA}}` («mañana desde las 9 de la mañana»). Van después del corte de la caché, no en el prompt principal. Sin la llave, el prompt queda idéntico.

### 3. El modelo copia lo que no debe
Medido en el motor real:
- Con el negocio **abierto**, no le des la próxima apertura (valor «no aplica, ahora está abierto»): la copiaba tal cual en el mensaje. Solo en el turno en que preguntan a qué hora abren.
- Con el negocio **cerrado**, un dato corto al final del turno, aparte, funciona mejor que una nota larga (la nota larga bajaba los pases de 9/10 a 3/10).
- La frase importa: «El WhatsApp de X {{ABIERTO_AHORA}} está abierto» dio 32/32; «está abierto en este momento, {{…}}» fallaba 3 de 16.

### 4. Revisión antes de mandar
Si la burbuja del aviso contradice el horario, **solo esa burbuja** vuelve **una vez** al mismo modelo. La versión nueva sale solo si no pierde montos, links, adjuntos, horas ni el trato; si no, sale la original. Sin bucles y nunca mudo. El acortador y las frases prohibidas no pueden volver a meter la contradicción.

### 5. Medir abierto **y** cerrado, con el reloj fijo
Un turno sintético puede fijar la hora; uno real, nunca. Reproducir los casos que salieron mal con su hora real y su hilo, más controles que salieron bien, y leer las transcripciones.

Medido: 6 de 13 fallando con el código viejo, 0 de 26 con el nuevo, controles sin cambios.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| El único ejemplo literal del autor era el del horario abierto, y se copiaba de noche | Se reporta al autor; su texto no se toca |
| Arreglar «abierto» rompió «gracias + nombre» | Re-medir los casos que no tienen nada que ver con el horario |
| Un dato de prueba con la hora en JSON se coló como reloj | Un texto que llega por el cliente no puede fijar la hora |

## Output esperado

- El horario como configuración, las dos variables, la revisión de la burbuja y la medición abierto/cerrado.

## Ejemplo

**Input:** sábado 23:00, el cliente pide hablar con alguien.

**Output:** «Nuestro equipo te escribe el lunes desde las 9 de la mañana», aunque el único ejemplo del prompt diga «en unos minutos».
