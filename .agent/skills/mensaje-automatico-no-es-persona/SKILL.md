# Skill: El mensaje automático del celular no es una persona

> Capturada 2026-12-10, de un bot de WhatsApp en coexistencia (el mismo número en la app del celular y en la API). En una semana el automático calló al bot en cientos de chats nuevos.

## Cuándo usar esta skill

- Un negocio usa WhatsApp Business en el celular con bienvenida, «fuera de horario» o respuesta de anuncio, **y** un bot en el mismo número.
- «El bot no contesta a los leads nuevos» sin un solo error.
- La regla del sistema es «si una persona escribe, el bot se calla».

## Proceso

### 1. Medir antes de escribir la regla
Con 30 días de datos: chats **nuevos** donde un eco del celular dejó la conversación en manos humanas antes de que el bot contestara, y cuántos de esos nadie contestó nunca. (Medido: un negocio con 274 en 7 días, 77 sin respuesta; mediana de 12 horas hasta que alguien contestó.)

### 2. Por qué el filtro obvio no sirve
- **Tiempo + largo solos** atrapan a personas que contestan rápido y a difusiones del negocio.
- El eco puede llegar **antes** que el mensaje del cliente (se midió 145 ms antes): en el trigger de la base no hay con qué decidir.

### 3. La regla que sí
La decisión la toma el **motor del bot** en sus portones (al empezar, después de la espera y antes de mandar). El chat vuelve al bot solo si **todo** se cumple:
- todo lo del equipo en las últimas horas son ecos del celular sin usuario, de 40 caracteres o más, hasta 3 s antes o pocos segundos después de un mensaje del cliente;
- cada texto es **habitual** en ese negocio: salió en 3 chats o más y al menos la mitad de las veces pegado al cliente (los automáticos caen casi siempre pegados; personas y difusiones, 1 a 29 de cada 100);
- nadie la tomó desde la pantalla, no hubo pase reciente y no tiene dueño puesto por una persona (el del reparto sí vale).

El `update` vuelve a exigir «sigue en manos humanas y sin dueño», y ante cualquier error queda como está. Se anota en el turno para poder contarlo.

### 4. Dos ventanas, no una
- El **hábito** se mide a 10 s: es lo que separa a una persona de un automático.
- Un eco cuyo texto **ya es habitual** se reconoce hasta 60 s después: la app a veces lo manda tarde (29 de 320 llegaron entre 10 y 60 s).

### 5. Verificar en seco contra la base viva
Correr la regla sobre las conversaciones en manos humanas de las últimas horas y **leer una por una** las que devolvería. Pruebas con los casos reales y controles: persona rápida con texto propio, respuesta rápida manual, difusión lejos del cliente, toma desde la pantalla.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| Quedan ~3 de cada 100 que llegan tarde y desordenados | Es una decisión: no vale la pena perseguirlos |
| El negocio va a recibir ahora el automático **y** la respuesta del bot | Avisarles antes de prenderlo |
| El umbral de 40 caracteres venía de otro filtro puesto **después** del `update` | Revisar en qué paso corre cada filtro existente |

## Output esperado

- La función pura de decisión, las tres revisiones en el turno, la opción por negocio y el número de devueltos.

## Ejemplo

**Input:** llega «¡Hola! En breve te atenderemos, gracias por escribir» 0,8 s después de «Hola, precio?».

**Output:** ese texto salió en 200 chats, casi siempre pegado: es un automático. El bot contesta. Si en cambio alguien escribe desde el celular «Sí, hay en talla M» a los 30 s, el chat queda de la persona.
