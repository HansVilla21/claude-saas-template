# Skill: Cambiar un flujo de seguimientos prendido sin escribirle a quien ya quedó atrás

> Capturada 2026-12-10, del motor de seguimientos de un CRM (cron cada minuto en Postgres). Medido en un flujo vivo: dos cambios de configuración habrían mandado 71 mensajes en el acto.

## Cuándo usar esta skill

- Hay una secuencia automática (mensajes, correos, recordatorios) que el usuario edita **mientras está corriendo**.
- El generador decide a quién le toca comparando «último evento + retraso ≤ ahora».
- Piden excluir gente de un flujo sin apagarlo.

## Proceso

### 1. Buscar los dos cambios que mandan para atrás
Probar cada perilla de la pantalla contra el estado de hoy, **sin escribir** (el generador dentro de un bloque que siempre aborta), y contar cuántas filas nuevas generaría:

- **Apagar «volver a empezar si contesta».** La marca de «ya salió» solo miraba la tanda sin reinicio y no veía las tandas anteriores: volvía a mandar.
- **Alargar el retraso de un paso.** La ventana es `[retraso, 2·retraso]`: al alargarlo, la ventana se corre sobre gente que ya había pasado.

### 2. El arreglo
- Sin reinicio, cada paso sale **una sola vez por contacto**, mirando las filas de **cualquier** tanda.
- Un trigger anota `retraso_previo` y `retraso_cambiado_at`. El generador saltea a quien **ya le tocaba** antes del cambio, con el retraso de antes y con el nuevo.
- Acortar el retraso solo adelanta a los que les faltaba: nadie se pierde.

### 3. Que la pantalla avise
`ConfirmDialog` al tocar el reinicio o el tiempo de un paso en un flujo prendido, diciendo qué va a pasar. Si se abre sobre un modal, necesita su z-index.

### 4. Excluir sin apagar
Cada flujo con su «No mandar a quien tenga» (etiquetas o estados):
- con uno alcanza, y gana sobre el «cuándo sí»;
- lo programado se cancela en la pasada siguiente, con motivo propio, **y se vuelve a mirar justo antes de enviar**;
- un flujo que excluye no «gana»: otro que sí corresponda puede escribirle;
- al contacto no se le cambia nada; al quitar la etiqueta sale como mucho el mensaje que toca ahora, lo cancelado no vuelve;
- no se puede borrar una etiqueta ni un estado que un flujo excluye (y conviene lo mismo con los del «cuándo sí»);
- la misma regla desde la pantalla y desde cualquier otra puerta (API, conector).

Decidir qué queda afuera (secuencias manuales, recordatorios de formulario) y decirlo.

### 5. El ensayo
Una tabla de casos en el bloque que siempre aborta, con **control negativo**: el mismo ensayo sin la migración tiene que fallar.

| Caso | Antes | Después |
|---|---|---|
| Apagar el reinicio | 71 | 0 |
| Apagar y prender | 71 | 0 |
| 48 → 96 h | 19 | 0 |
| Tanda nueva con reinicio (control) | — | 72 salen |
| Acortar 120 → 60 h (control) | 5 | 5 |

Y el md5 de la función en producción igual antes y después.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| El generador tiene límite de tiempo (PostgREST corta a los 8 s) | Medir en el negocio más grande y con la exclusión llena |
| Agregar un paso o prender un flujo **sí** le escribe a quien está en la ventana | Es lo esperado; se dice en la Ayuda |
| Se anota «ya salió» y el reinicio la vuelve a mirar | La marca es por paso y contacto, no por tanda |

## Output esperado

- El generador con las guardas, el trigger, el aviso en pantalla, la exclusión por flujo y la prueba que exige las guardas en la última definición de la función.

## Ejemplo

**Input:** «Quiero que el segundo mensaje salga a las 96 horas en vez de 48».

**Output:** el diálogo avisa que quienes ya pasaron las 48 h no lo van a recibir otra vez; los que todavía no llegaban lo reciben a las 96.
