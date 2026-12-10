# Skill: Que el chatbot ofrezca horarios y reserve dentro del chat

> Capturada 2026-12-10, de la fase 5 de la agenda propia de un CRM. Se construyó y se subió **apagada**: «se puede desarrollar pero no se puede activar».

## Cuándo usar esta skill

- Ya hay agenda con página pública y motor de horarios ([`motor-de-horarios-libres`], [`reservar-sin-pisarse-pagina-publica`]).
- Piden que el cliente agende sin salir de WhatsApp.

## Proceso

### 1. Tres herramientas, sin lógica nueva de horarios
- **Ver horarios:** la **misma** lectura que la página pública (motor + ocupado en la agenda y en Google).
- **Reservar:** valida con la **misma** función de «está libre» y reserva por una RPC con los **mismos candados** de la página.
- **Link para cambiar o cancelar** una cita que ya tiene. En la primera versión no mueve ni cancela desde el chat.

### 2. Límites que evitan el desorden
Una reserva por turno; nunca una segunda cita del mismo servicio; tope de citas futuras. Si la hora se ocupó entre ofrecer y elegir, responde con alternativas y **no confirma**. Las horas, en la zona del negocio. Pide las preguntas obligatorias del servicio antes de reservar. No pide correo.

### 3. El link lo manda el sistema
Va en su propio mensaje después del del bot. Si el turno no sale (lo tomó una persona, llegó otro mensaje, falló el modelo), la confirmación va por **plantilla**.

### 4. Dos modos
«Reserva sola» o «Pide aprobación»: en el segundo la cita nace **«Por aprobar»** (ocupa la hora, no avisa al cliente, sin recordatorios). Aprobar manda la confirmación; rechazar cancela sin avisarle.

### 5. Interruptores y salida
- Uno por negocio y uno por servicio, apagados; visibles solo para el dueño de la plataforma mientras no se active.
- Subir **sin** Novedad ni Ayuda y dejar sus textos guardados para el día que se prenda.
- Anotar qué probar y el choque con el prompt del autor (si el prompt hace pasar a un compañero o manda un formulario, compite con agendar).

### 6. Medir con el modelo real
Guion fijo con turnos sintéticos y leer la transcripción (medido: 11 de 11, US$0,48).

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| El plan se aprobó y la migración se aplicó antes de sumar «Por aprobar» | El OK es sobre la versión que se ensayó; si cambia, se vuelve a pedir |
| La agenda estaba apagada y una ruta quería agendar | Pasa a una persona |

## Output esperado

- Las tres herramientas, la RPC, los dos interruptores, el aviso al equipo y la guía para activar.

## Ejemplo

**Input:** «¿Tenés campo el jueves en la tarde?».

**Output:** «Sí, a las 2:00 o a las 3:30». «La de las 3:30». Reserva, el bot confirma y el sistema manda el link para cambiar o cancelar.
