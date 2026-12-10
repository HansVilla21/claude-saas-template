# Skill: Rutas y zonas configurables: «según lo que pida y dónde esté, a quién va»

> Capturada 2026-12-10, de la salida de un cliente de software que reparte sus llamadas por zona del país. La regla del founder: nada de ese cliente fijo en el código.

## Cuándo usar esta skill

- El bot tiene que decidir a quién pasa o con quién agenda según **qué** pide la persona y **desde dónde**.
- El cliente trae «reglas» (zonas, vendedores, qué datos pedir) que cambian cada tanto.
- La primera tentación es escribirlas en el prompt o en un `if`.

## Proceso

### 1. Configuración, no código ni prompt
- **Ruta:** cuándo aplica, qué datos hacen falta, si agenda (y qué servicio), si va por zona, a quién pasa (la zona, una persona o el dueño del contacto) y qué se manda al CRM externo.
- **Zona:** cantones, provincias o palabras propias; su gente en orden; modo (parejo, en orden, persona fija); qué pasa si nadie está libre; cuál cubre lo que no calza.
- «Probá un lugar» en la pantalla, antes de guardar.
- Interruptor por negocio; sin él, el bot queda **igual letra por letra** (con control negativo).

### 2. El modelo manda el texto, el servidor resuelve
La herramienta recibe lo que la persona dijo (`ubicacion`) y el servidor decide. **Nunca adivina:**
- un nombre que se repite en muchos lados («San Isidro») solo → pregunta;
- calza con dos zonas → ambigua, pregunta;
- un lugar **reconocido** que no está en ninguna → la zona por defecto; un texto sin ningún lugar → no_sé (si no, todo cae en la zona por defecto);
- sin reconocer dos veces → pasa a una persona.

Gana el nombre más largo («Puerto X» no es «X»).

### 3. La herramienta pide lo que falta
Acepta lo que la persona ya dijo en el chat, sin depender del analista que corre después. Si la ruta agenda, ofrece horarios **solo** de la gente de la zona. Si no agenda, asigna y el **código** fuerza el pase. Con la agenda apagada, pasa en vez de agendar.

### 4. Reparto en la base
Función con candado `for update` sobre la zona, reasigna solo lo que puso el sistema (nunca a una persona), no vuelve a elegir si ya estaba en esa zona, y los cambios de la pantalla comparan la versión leída para no pisar a otro.

### 5. Medir con el modelo real
Turnos sintéticos sin escribir nada, con la configuración del negocio, y **leer** las transcripciones.

## Zonas frente a etiquetas
Se consideró «etiqueta → grupo de vendedores» para todo. Para la ubicación no sirve: el analista que pone etiquetas llega ~15 s tarde para agendar, elige aunque dude y no corre con el bot apagado. Las etiquetas se pueden sumar **encima** de las zonas.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| Todo lo desconocido caía en la zona «por defecto» | Solo un lugar reconocido; el texto sin lugar es no_sé |
| El CRM externo del cliente tenía otros nombres de zona | Comparar sin tildes contra sus opciones; si no calza, va vacío sin fallar |
| El cliente tenía automatizaciones propias sobre su CRM | Preguntarlas antes; apagarlas es de ellos |

## Output esperado

- Las dos pantallas, la herramienta del bot, las funciones de reparto y la medición.

## Ejemplo

**Input:** «Soy de Nicoya y quiero ver el sistema».

**Output:** resuelve la zona, pide lo que falta (nombre y correo), ofrece horarios de quienes atienden esa zona, reserva, y la conversación queda asignada a esa persona.
