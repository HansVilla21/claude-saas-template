# Skill: Cuánto cuesta de verdad cada cliente (IA, mensajes y servidores)

> Capturada 2026-12-10, del panel «Gastos del mes» de un CRM multi-cliente.

## Cuándo usar esta skill

- Te preguntan cuánto te cuesta un cliente y la respuesta es una estimación a mano.
- El modelo de cobro es mensualidad fija y los costos son variables (IA por token, mensajes por unidad).
- La pantalla de costos tarda segundos porque suma logs crudos.

## Proceso

### 1. Anotar el uso donde se hace cada llamada
Una tabla de usos (`proveedor, modelo, tipo, negocio, tokens o segundos, costo`) escrita en cada punto que llama a la IA: chatbot, analista, audios (pedir `verbose_json` para tener los **segundos**), fotos, PDF, redacciones, sugerencias. Lo que no está anotado se sigue estimando y la pantalla dice **«estimado»** o «en parte estimado»; cada tipo deja de estimarse con su primera fila real.

### 2. Los mensajes, con un trigger y no sumando el crudo
- Un trigger sobre el evento del proveedor deja **una fila por mensaje** (dedupe por el id del mensaje).
- Solo eventos con **firma válida**: la URL del webhook es pública.
- Si el trigger falla, avisa en el log y el evento se guarda igual.
- Medido: de 4,6 s (hasta 15 s en frío) a 0,8 s, y una limpieza de 30 días dejó de borrar historia.

### 3. Qué se cobra de verdad (WhatsApp)
- El precio sale del aviso de **entregado** o **leído**, no del de «enviado» (un `sent` gratis traía precio y el `delivered` venía en 0).
- Solo `pricingType = regular`; la ventana gratis de anuncios dura hasta 7 días, no 72 h.
- Meta cobra los mensajes de servicio desde el 2026-10-01 después de 1.000 gratis por número y mes.

### 4. Fijos y créditos
- Los servidores se reparten por la parte de conversaciones del mes de cada negocio.
- Un crédito mensual de un proveedor se descuenta solo de lo suyo, repartido según su gasto y nunca en negativo.
- Mostrar **bruto, crédito y neto**.

### 5. Verificar contra otro camino
Cada total de la pantalla se compara con una suma hecha aparte, con la misma hora de corte. Un cierre de mes viejo tiene que dar igual antes y después.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| El redondeo del reparto no cerraba | Repartir y asignar el residuo |
| La proyección a principios de mes exageraba | Calcular el ritmo con pocos días con cuidado, y decirlo |
| Se sumaba el eco repetido dos veces | Dedupe por id del mensaje |

## Output esperado

- La tabla de usos, el trigger de cobros, la pantalla con total de hoy y proyección, por tipo y por negocio, y la marca de lo estimado.

## Ejemplo

**Input:** «¿Cuánto nos cuesta el cliente grande?».

**Output:** US$X de IA (dato), US$Y de mensajes (lo cobrado), parte de servidores y crédito, con neto y proyección, y el margen contra su mensualidad.
