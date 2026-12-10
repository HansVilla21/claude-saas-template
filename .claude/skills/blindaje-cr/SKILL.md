---
name: blindaje-cr
description: Usar al redactar propuestas o contratos de sistemas a medida para clientes en Costa Rica. Cláusulas listas para pegar sobre facturación electrónica, datos personales de empleados, IVA, definición de "entregado", tope de responsabilidad, propiedad del código y cliente ausente. Usar también cuando el founder pregunta qué riesgo legal tiene un trato.
---

# Blindaje legal — Costa Rica

Los huecos que dejan las propuestas de sistemas a medida, con la redacción que los cierra.
Salió de una auditoría legal sobre un ERP + bot de WhatsApp para una PYME tica, setiembre 2026.

> **Aviso:** esto no reemplaza a un abogado. Lo marcado como *a verificar* debe revisarlo un
> profesional costarricense antes de firmar. Una propuesta no es un contrato: mandá siempre
> un contrato de servicios aparte, firmado antes del primer pago.

---

## 1. Facturación electrónica — el más grave

**El riesgo.** Si el sistema tiene módulos de ventas, caja o cuentas por cobrar, el cliente
va a asumir que ahí registra sus ventas. La factura electrónica ante Hacienda es obligatoria
en CR. Excluirla solo en la lista de "qué no incluye" no alcanza: la exclusión tiene que
estar **en el cuerpo del módulo**, donde el cliente la lee mientras imagina su operación.

**El escenario.** Mes 3, el contador detecta que lo del sistema no cuadra con lo declarado.
El cliente exige que lo arregles gratis "porque el sistema es de ventas".

**La cláusula.**
> El Sistema NO emite, firma, transmite ni almacena comprobantes electrónicos ante el
> Ministerio de Hacienda. Los registros de venta del Sistema son de control interno y **no
> tienen valor tributario ni sustituyen la factura electrónica**. El Cliente declara que
> cuenta con su propio proveedor autorizado y es el único responsable del cumplimiento
> tributario. La integración con dicho proveedor es un servicio adicional no incluido,
> sujeto a cotización y factibilidad técnica.

*A verificar:* la versión de formato vigente y las reglas de notas de crédito y anulación.

## 2. Datos personales — sobre todo si hay módulo de personal

**El riesgo.** Asistencia, ausencias y horas de empleados son datos personales. Aplica la
**Ley 8968** y la autoridad es **PRODHAB**. Sin cláusula, la ambigüedad sobre quién responde
juega en contra del proveedor.

*A verificar con abogado:* si esa base concreta requiere inscripción ante PRODHAB —la
obligación se ha entendido dirigida a bases con fines de distribución o comercialización,
no a bases internas— y si hay reforma vigente.

**La cláusula.**
> El Cliente es el **Responsable** del tratamiento; el Proveedor actúa como **Encargado** y
> trata los datos únicamente bajo instrucción documentada del Cliente. Son obligación exclusiva
> del Cliente: (i) obtener el consentimiento informado de empleados, clientes y proveedores;
> (ii) informar la finalidad del registro de asistencia; (iii) inscribir la base ante PRODHAB
> si legalmente corresponde; (iv) atender los derechos de acceso, rectificación y supresión.
> El Proveedor aplicará medidas de seguridad razonables, notificará cualquier incidente dentro
> de 72 horas y, al terminar la relación, devolverá y luego eliminará los datos según instrucción.

**Además:** pedir el aviso y consentimiento firmado de los empleados como requisito para
encender el módulo. Ofrecé prepararlo vos; que lo firmen ellos.

### Si son datos de salud

Pacientes, expedientes, exámenes: en la Ley 8968 son **datos sensibles**, un régimen más
estricto que un CRM de ventas. Tres cosas cambian:

1. La cláusula de Responsable / Encargado nombra **expresamente** los datos de salud.
2. El NDA (Anexo A) los declara Información Confidencial de forma expresa, con confidencialidad
   **indefinida**, y aclara que **ninguna excepción de "información no confidencial" les aplica**.
3. **Consulta legal antes de firmar**, sobre dos puntos: si la base va inscrita ante PRODHAB, y
   si el consentimiento que ya firmaron los pacientes cubre que sus datos vivan en un sistema
   operado por un tercero. Si no lo cubre, lo resuelve el cliente antes de la migración.

## 3. "Entregado" — el que decide si te pagan

**El riesgo.** Si el 40% de cada fase depende de la palabra "entregado" sin definir, el cliente
puede sentarse sobre el pago indefinidamente diciendo "todavía le falta".

**La cláusula.**
> Se considera **Entregada** una fase cuando el Proveedor notifica por escrito que las
> funcionalidades listadas están operando en producción. El Cliente dispone de **cinco (5)
> días hábiles** para aprobar o rechazar por escrito, indicando desviaciones concretas
> respecto del alcance descrito. Vencido ese plazo sin respuesta, la fase se tiene por
> **aceptada tácitamente** y el saldo es exigible. Solo son causal de rechazo los defectos
> que impidan la función descrita; observaciones estéticas o funciones no listadas se tramitan
> como cambio de alcance. **Si la entrega depende de aprobaciones de terceros, el hito se
> cumple con la entrega técnica lista para conectar.**

Esa última frase es la que te salva cuando Meta, Hacienda o un banco se demoran.

## 4. Tope de responsabilidad y garantía

**El riesgo.** Sin techo, un descuadre de inventario o una pérdida de datos te expone a un
reclamo por lucro cesante sin límite.

**La cláusula.**
> Garantía de corrección de defectos por **30 días** naturales posteriores a cada entrega,
> sin costo. No cubre errores por datos mal cargados, cambios de terceros o uso indebido. El
> Sistema se entrega "tal cual" en cuanto a disponibilidad. **La responsabilidad total del
> Proveedor, por cualquier causa, no excederá el monto efectivamente pagado en los últimos
> tres (3) meses.** Se excluye toda responsabilidad por lucro cesante, ventas perdidas,
> sanciones tributarias o daño indirecto. El Cliente es responsable de validar sus propios respaldos.
> **Este límite no aplica a los daños causados con dolo o culpa grave, incluida la divulgación
> intencional de Información Confidencial en los términos del Anexo A.**

**Esa última frase no es opcional si el contrato lleva NDA.** El Anexo A estándar de Momentum
permite reclamar lucro cesante sin límite por divulgación; el tope lo excluye. Sin la excepción,
el contrato se contradice, y un abogado de la otra parte lo nota. Además, en Costa Rica la
responsabilidad por dolo no se puede excluir de todos modos. *(Detectado en un contrato real,
setiembre 2026.)*

## 5. Propiedad del código

**El riesgo.** Un cliente que pagó miles asume que compró el código. Vos reusás componentes
entre proyectos.

**La cláusula.**
> El Proveedor conserva la titularidad de sus componentes, librerías y arquitectura preexistentes
> o de uso general, y podrá reutilizarlos. Al pago total, el Cliente recibe una **licencia
> perpetua, no exclusiva e intransferible** de uso del Sistema para su operación interna, y la
> **propiedad exclusiva de sus datos**. La entrega del código fuente no está incluida; puede
> contratarse por separado. El Cliente no podrá revender, sublicenciar ni comercializar el Sistema.

## 6. Cuentas de terceros

**La cláusula.**
> Las cuentas de Meta/WhatsApp Business, dominio, correo y hosting se abren **a nombre del
> Cliente**, quien es titular y responsable ante los términos de esos proveedores. El Proveedor
> opera con acceso delegado. Suspensiones, cambios de política, aumentos de tarifa o cortes de
> dichos proveedores no son responsabilidad del Proveedor ni suspenden pagos.

**Bonus comercial:** si las cuentas son del cliente, podés escribir *"si algún día quieren
seguir solos, les dejo el sistema en sus cuentas y le pagan directo a los proveedores"*. Eso
convierte el miedo a quedar amarrado en argumento de venta.

## 7. IVA y moneda

**El riesgo.** Precios en dólares sin mencionar el IVA del 13% = discusión garantizada, y una
mensualidad que sube sin aviso.

**La cláusula.**
> Todos los montos son en dólares de EE.UU. y **no incluyen el IVA (13%)**, que se agregará
> en factura. Los pagos en colones se convierten al tipo de cambio de **venta del BCCR del
> día de pago**.

*A verificar con contador:* retención de renta según la figura con que facture cada parte.

## 8. Cliente ausente — la que protege el calendario

**El riesgo.** Paga el anticipo, desaparece tres semanas, el proyecto se congela y el calendario
queda bloqueado sin poder venderlo a otro.

**La cláusula.**
> El plazo de cada fase corre desde la recepción de los insumos, no desde la firma. Cada día
> de espera por una respuesta pendiente corre la fecha de entrega un día. Si transcurren **15
> días** sin respuesta del Cliente, el proyecto se pausa y la fecha se reasigna a la siguiente
> ventana disponible[, con un costo de reprogramación de **[monto]**].

**El costo de reprogramación es opcional.** Con un cliente que ya tiene historia con Momentum,
o si no estaba en la propuesta, se saca y se deja solo la pausa: la pausa sola ya protege el
calendario, que es lo que importa. *(Caso real: se quitó para un cliente antiguo.)*

**Va en el contrato, no en la propuesta.** Y nunca con un cartel del tipo *"una advertencia
justa, no una amenaza"*: negar la lectura que querés evitar es invocarla. El founder lo leyó así
en un contrato real y lo mandó a sacar porque sonaba muy feo. En la propuesta alcanza con el hecho neutro:
*"el tiempo corre desde que recibo los primeros insumos"*.

## 9. Salida

> Al terminar, el Cliente puede solicitar por escrito, dentro de 30 días, la exportación de
> sus datos en formato estándar (CSV/SQL). Transcurridos 60 días sin solicitud, el Proveedor
> podrá eliminarlos. El Proveedor puede terminar el servicio mensual con 60 días de aviso.
> La falta de pago por más de 15 días habilita la suspensión del servicio.

## 10. Faltantes menores que conviene incluir

- **Independencia:** un consultor único con mensualidad fija y SLA puede ser alegado como
  relación laboral encubierta. Declaración expresa de independencia, facturación propia y
  horario propio.
- **Confidencialidad mutua** y **no-solicitación de personal**.
- **Ley aplicable y resolución de disputas.**
- **SLA acotado:** "respuesta en menos de 4 horas" sin horario hábil ni alcance es una correa.
  Acotalo a L–V 8–17 y solo para "sistema caído".

---

## 11. Rondas de ajuste — la que concilia al cliente con el calendario

**El riesgo doble.** Sin tope de rondas, el proyecto no termina nunca. Con tope, el cliente
siente que le van a cobrar por arreglar lo que no funciona, y ese es justamente su miedo.

**La cláusula.**
> El Cliente dispone de **dos (2) rondas de ajuste** por fase. Una ronda es un conjunto de
> observaciones entregado en un solo acto, por escrito, por la persona designada para aprobar.
> **Corregir algo que no funciona conforme al Alcance no consume una ronda** y no tiene costo
> ni límite de cantidad, pues corresponde a la garantía. Las rondas aplican únicamente a
> **cambios de preferencia** sobre algo que ya cumple lo descrito.

Separar garantía de preferencia es lo que permite las dos cosas a la vez.

## 12. Datos legales del cliente

Si el cliente ya firmó antes con Momentum, **sus datos están en ese contrato**: razón social,
cédulas, correo contractual. Se sacan de ahí, pero **se verifican**:

| Tipo | Formato de la cédula |
|---|---|
| Sociedad de Responsabilidad Limitada (SRL) | 3-102-XXXXXX |
| Sociedad Anónima (S.A.) | 3-101-XXXXXX |
| Persona física | provincia-tomo-asiento, por ejemplo 1-0000-0000 |

En un caso real el contrato viejo ponía **el mismo número como cédula jurídica y personal**. El
formato era de persona física, así que era la del representante, y la jurídica faltaba.

## 13. Tiempos de respuesta — cuando el cliente pide protegerse

**El riesgo.** El cliente ya vivió que algo se rompe y el proveedor tarda días en contestar
(en un caso real, con automatizaciones anteriores y el proveedor de viaje). Pide tiempos por escrito y
algo concreto si no se cumplen. Sin límites, esa cláusula se vuelve una correa.

**Cómo se arma:**
- **Horario hábil**: lunes a viernes, 8:00 a 17:00, hora de Costa Rica, sin feriados.
- **Tres tipos de caso**: crítico (detiene la operación: 12 horas hábiles de primera respuesta,
  2 días hábiles de solución o alternativa temporal), importante (2 días / 3 días), ajuste
  (2 días con fecha estimada). **No prometer 4 horas** si trabajás solo: no vas a estar
  pendiente del celular todo el día, y 4 horas compromete demasiado. Y que la tabla cierre:
  la primera respuesta de un crítico nunca más lenta que la de un importante, ni más tarde que
  el plazo de su propia solución.
- **Primera respuesta no es solución**: es el acuse con un primer diagnóstico.
- **Canales oficiales** y el reloj corre desde que reporta la persona designada.
- **Ausencias**: aviso con anticipación y cómo se atienden los críticos; los tiempos se mantienen.
- **Si no se cumple**: crédito de dos horas de trabajo por caso, descontado del pago final o aplicado a
  trabajo futuro, **con tope** (15% del precio de la fase). *Se propuso además que el
  cliente pudiera traer a un tercero si un crítico no se resolvía en tres días; el founder lo sacó.
  No se ofrece por defecto.*
- **Exclusiones**: fallas de proveedores de terceros, conectividad del cliente, fuerza mayor.
- **Vigencia**: desarrollo y mes de soporte. Después, sistema caído sin costo, y tiempos solo con
  un acuerdo de soporte aparte.

## 14. El pago final no espera por el Cliente

**El riesgo.** El pago final va "contra entrega de la fase completa" y la cláusula 8 corre la
entrega un día por cada día de espera. Si el sistema está hecho pero falta algo que solo puede
dar el cliente (revisar una migración, un Excel, textos, la fecha de una capacitación), la
entrega no se completa y **el saldo nunca se vuelve exigible**. La espera del cliente termina
siendo plata que no entra. *(Caso real, octubre 2026: sistema listo antes del plazo y el
saldo trabado porque el equipo del cliente no pasaba documentos.)*

**La cláusula.**
> **Entrega con insumos pendientes del Cliente.** Si a la fecha de entrega pactada el
> Profesional terminó todo lo que depende de él y lo que falta solo espera respuestas,
> aprobaciones, accesos o insumos del Cliente, lo notificará por escrito con la lista de lo
> pendiente. **El pago final es exigible en la fecha de entrega originalmente pactada**, como si
> la Fase se hubiera entregado. Lo pendiente se completa sin costo adicional dentro de los
> treinta (30) días naturales siguientes a la recepción de los insumos, y su garantía corre
> desde que se entrega. Si transcurren sesenta (60) días sin que el Cliente entregue esos
> insumos, esas partes se tienen por cumplidas con la entrega técnica lista para usar.

**Y ajustar la cláusula 8:** los días de espera corren la entrega **de lo que depende de ese
insumo**, no la fecha del pago final.

**Variante más blanda,** si el cliente se resiste: dejar retenido solo un porcentaje chico del
saldo (10% a 15%) atado a lo que depende del cliente, y que el resto sea exigible en la fecha
pactada.

## Lista de chequeo antes de mandar

- [ ] Exclusión de Hacienda **en el cuerpo del módulo de ventas**, no solo en "no incluye"
- [ ] Responsable / Encargado definido si hay datos de empleados
- [ ] "Entregado" definido con aceptación tácita a 5 días hábiles
- [ ] Cláusula de terceros para todo hito que dependa de una plataforma
- [ ] Tope de responsabilidad
- [ ] Garantía de 30 días
- [ ] Propiedad del código y de los datos
- [ ] Cuentas a nombre del cliente
- [ ] IVA 13% y tipo de cambio BCCR
- [ ] Cláusula de pausa por cliente ausente
- [ ] El pago final exigible en la fecha pactada aunque falten insumos del cliente (cláusula 14)
- [ ] Salida con exportación de datos
- [ ] Contrato de servicios aparte, para firmar antes del primer pago
- [ ] Tope de responsabilidad con la excepción de dolo y culpa grave, si hay NDA
- [ ] Si hay datos de salud: cláusula expresa, NDA ajustado y consulta legal
- [ ] Rondas de ajuste separadas de la garantía
- [ ] Cédulas verificadas contra su formato
- [ ] Si el cliente pidió tiempos de respuesta: horario hábil, tipos de caso, créditos con tope y vigencia
