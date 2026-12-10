# Skill: Que lo que la persona mandó no quede en «Enviando» para siempre

> Capturada 2026-12-10, de un CRM con chat de WhatsApp en Next.js + Vercel. 135 mensajes habían quedado en cola desde julio, en 7 negocios, sin un solo error visible.

## Cuándo usar esta skill

- Una acción del usuario se guarda desde el navegador y **después** un paso del servidor la entrega (mensaje, correo, webhook, pago).
- «Lo mandé y quedó con el reloj», sobre todo después de un día con varios deploys.
- Los logs muestran `Failed to find Server Action`.

## Proceso

### 1. La causa
Cada deploy cambia el id de las **server actions**. Una pestaña abierta desde antes llama a una acción que ya no existe, el navegador se traga el rechazo y la fila queda `queued`.

Se mide con un `count` de filas en cola más viejas que unos minutos, agrupado por día y por negocio, y comparado con las horas de deploy.

### 2. El pedido va por una ruta estable
`POST /api/inbox/enviar` (misma lógica y mismo gate de permisos que la acción). Una ruta no cambia de nombre entre deploys. Sin respuesta, la burbuja sigue con el reloj y avisa: no dice «enviado».

### 3. Reclamo atómico antes de entregar
`update ... set estado = 'entregando' where id = ? and estado = 'queued'` contando filas. Sin él, el navegador y el barrido mandan **dos veces**. El control negativo (sin reclamo, la misma carrera manda dos) va en las pruebas.

### 4. Un barrido que rescata
Cron cada minuto:
- de 90 s a 10 min de antigüedad: reintenta;
- más viejo: queda «no enviado» con el motivo (`no_salio_del_sistema`);
- un reclamo de más de 5 min: `envio_interrumpido`, **sin reintentar**, porque pudo haber salido.

Índice parcial `where estado = 'queued'` (se midió 99 ms → 0,2 ms). La primera corrida solo **marca** lo viejo: nunca reenvía historia.

### 5. «Reintentar» y «hay una versión nueva»
- El botón vuelve la fila a `queued` con un `update` condicional (`estado='failed'`, escrita por una persona, nunca la interrumpida) y sigue el camino normal.
- La ruta devuelve el id del deploy (`VERCEL_DEPLOYMENT_ID`). Si no coincide con el `data-dpl-id` del `<html>` de la pestaña, aparece «Hay una versión nueva, recargá la página».

### 6. Las demás acciones
La ruta estable arregla el envío, no el resto (marcar leído, reaccionar, tomar el chat). Para eso, **Skew Protection** de Vercel (12 h). Se prende por la CLI o el panel.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| La segunda mitad del arreglo se pusheó después del merge y no llegó a `main` | Confirmar que el commit está en `origin/main` antes de dar por hecho |
| Una Novedad ya publicada no se vuelve a anunciar | La segunda parte lleva entrada nueva |

## Output esperado

- Ruta estable, reclamo atómico, barrido, botón de reintento, aviso de versión nueva y Skew Protection.

## Ejemplo

**Input:** «El cliente dice que le contestó y la lead dice que nunca le llegó nada».

**Output:** la consulta muestra la fila `queued` creada a los 3 minutos de un deploy. Con el arreglo, esa fila se reintenta sola a los 90 s, y las viejas quedan marcadas con motivo para que alguien decida.
