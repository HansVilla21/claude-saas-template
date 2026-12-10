# Skill: Probar un bot con escenarios

> Capturada 2026-09-26 en el CRM, subida al template 2026-12-10. Trae el revisor automático `revisar-transcripcion.py`.

## Cuándo usar esta skill

- «Hacé pruebas», «probá el bot de X», «¿cómo está funcionando el chatbot?».
- Después de cargar un prompt, o de cambiar la configuración o el modelo.
- Antes de decir que un bot «funciona».

Una prueba de bot miente de tres formas, y las tres pasaron en la primera ronda:

1. **Leer una muestra en vez de todo.** Una frase repetida en la misma charla se le pasó a la revisión a mano y la agarró el revisor automático.
2. **Un chequeo que no discrimina.** Buscar la jerga «che» como subcadena marcaba «noche». Y un chequeo roto que da cero siempre se lee como «todo bien».
3. **Una expectativa mal puesta, o un diseño leído como bug.** Escenarios que decían «acá no debe pasar» y el bot pasó bien porque el lead había aceptado la reunión; burbujas largas que no eran bug sino el tope juntando vecinas.

## Proceso

Todo corre con el **motor real** y turnos sintéticos: no se le manda nada a nadie.

### 1. Sacar las reglas duras del prompt VIVO
Se lee la configuración desde la base, no un archivo local. Anotar **con las palabras del prompt**: precios y cuándo se dicen, trato (voseo, tuteo, usted), jerga y frases prohibidas, cuándo pasa a una persona y con qué motivo, cómo cierra, qué hace con foto, audio o PDF, y lo que nunca puede prometer.

### 2. Una persona inventada por regla dura
No se arman escenarios por tema de charla.

```ts
{ id: 'precio-tres-veces', primero: 'Hola, cuánto cuesta?', esperaPase: 'no',
  perfil: 'Te llamás Silvia, tenés una florería. Pedís el precio TRES veces...' }
```

`esperaPase`: `'si'`, `'no'` o `'al-final'`. Perfiles **inventados**. El lead lo hace siempre el mismo modelo, para que no cambien dos cosas a la vez. Los que no pueden faltar: camino feliz, precio tres veces, información y precio juntos, pide una persona, pregunta si es un bot, manda foto, pide PDF, dos rechazos y una despedida, «ya hablé con ustedes», busca algo que no se vende, quiere agendar desde el primer mensaje, decide con un socio.

### 3. Las reglas del revisor y su control ANTES de mirar resultados

```json
{ "montos_permitidos": ["499", "150"], "trato": "voseo", "jerga": ["mae", "diay", "che"] }
```

```bash
python revisar-transcripcion.py --control --reglas reglas.json
```

El control siembra una burbuja que viola cada regla y exige que su chequeo la agarre, y una limpia que ninguno puede marcar. Si algo sale `MAL`, el chequeo está roto y sus ceros no valen.

### 4. Avisar el costo y calibrar chico
Medido: ~12 personas ≈ 89 respuestas ≈ US$0,90 con un modelo grande. Se dice antes. Primero 2 o 3 personas, después la ronda completa, con tope en dólares.

### 5. Correr y revisar TODO

```bash
python revisar-transcripcion.py <transcripcion.txt> --reglas reglas.json
```

Cuenta violaciones en todas las burbujas con ejemplos, repetidas, en qué pedida salió el primer número, pase esperado contra real con motivo y turnos sin respuesta. Sale con 2 si encontró algo. Después **se leen las transcripciones enteras**: ningún regex ve si suena a vendedor o si contesta lo preguntado.

### 6. Clasificar cada hallazgo ANTES de arreglar

| Es... | Se reconoce porque |
|---|---|
| Bug del bot | Contradice una regla escrita |
| Config | La regla existe pero el modelo no la pesa |
| Diseño del motor | El código lo hace a propósito |
| Expectativa mal puesta | El bot hizo lo correcto |
| Chequeo roto | Marca algo que el prompt permite |

Antes de decir «esto no le llega al modelo», se lee el motor.

### 7. Arreglar en escalera
1. **Configuración** (las reglas finales se leen últimas y pesan más).
2. **Prompt.** Si es de un cliente o de un autor externo, solo con su acuerdo.
3. **Código,** con prueba, control negativo e interruptor si cambia a otros negocios.

Antes de escribir configuración: respaldo; después, releer y comparar las llaves que **no** se tocaban. **Tres intentos sin mover la aguja → parar** y presentar salidas con su costo.

### 8. Volver a correr
Las personas afectadas **más una que andaba bien**, más de una vez: un caso que pasa 1 de 3 no está resuelto.

### 9. Verificar en producción
Turno sintético contra la API desplegada (`sintetico: true`), con un teléfono inventado, y al final **borrar la memoria de prueba** del bot.

### 10. El documento de revisión
Una página privada con: veredicto con números, qué cambió, la tabla del revisor sobre todas las respuestas, índice de casos con veredicto, cada conversación completa y lo que hay que arreglar en orden. Lo pendiente va al backlog.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| Pasar `--config` **reemplaza** la configuración entera | El script avisa si faltan llaves |
| Una palabra prohibida tiene doble sentido («vale» / «cuánto vale») | No va al revisor: se mira a mano |
| El saludo depende de la hora en que corre la simulación | De madrugada sale «Buenas noches»; no es un error |
| Una tanda de US$5 sin aviso | Avisar el costo y poner tope |

## Output esperado

- Reglas duras, personas, reglas del revisor con `--control` en verde, transcripciones leídas, hallazgos clasificados, arreglos verificados en producción y documento de revisión.

## Ejemplo

**Input:** se cargó un prompt nuevo y hay que saber si el bot respeta el precio y el pase.

**Output:** 12 escenarios, 89 respuestas, US$0,90, tres hallazgos; uno terminó en código (el bot pasaba la charla cuando el lead solo se despedía después de un cierre).
