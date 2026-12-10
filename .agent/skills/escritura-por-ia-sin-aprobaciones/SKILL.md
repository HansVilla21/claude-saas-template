# Skill: Que la IA escriba en el sistema sin cola de aprobaciones

> Capturada 2026-12-10, de la fase 2 del MCP del CRM: el equipo cambia desde Claude el prompt del bot, estados, etiquetas, seguimientos, formularios, catálogo, agenda y reglas de Meta, en producción. Va después de [`conector-mcp-para-tu-saas`].

## Cuándo usar esta skill

- Un conector (o un agente interno) va a **cambiar** cosas que usan clientes reales.
- La primera idea fue «que quede pendiente de aprobación» y quien lo va a usar es de confianza.
- Hay que decidir qué puede hacer la IA sola y qué sigue siendo solo de una persona en la pantalla.

## Proceso

### 1. Decidir qué entra directo

Lo que se probó primero: **retener** los cambios sospechosos (un enlace, un teléfono, un monto, borrar un «nunca», texto copiado de un chat) hasta que alguien los apruebe con un clic. En el uso real duró dos días: «eso de hacerlos de la página lo siento como muy tedioso… al final, es una doble verificación».

Lo que quedó: **todo entra directo**, y la seguridad la ponen estas cuatro cosas:

1. **Historial** de cada cambio, con la foto de antes y quién fue.
2. **Deshacer** desde la pantalla, que devuelve tal cual (una llave que no existía vuelve a no existir).
3. **Aviso** en la campana del sistema a los dueños de la plataforma. Por WhatsApp solo lo de seguridad (alguien conectó, primera escritura desde una conexión nueva, el candado se apagó): el resto es spam.
4. **Topes** por día, por persona y por negocio, y tope a los apagados en serie. Al llegar, la IA recibe un **no** y lo explica en el chat. Es un freno contra un error en cadena, no una revisión.

Los detectores (enlaces, montos, correos, pedidos de datos o de pago, prohibiciones debilitadas) se conservan para **avisar**, no para frenar.

### 2. Lo que no pisa a nadie

- Todo cambio lleva el **md5 o `actualizado_at` de origen** y se aplica bajo candado: si alguien publicó en el medio, se rechaza y se dice.
- El mismo candado se le pone al botón **«Guardar»** de la pantalla vieja: escribe solo lo que cambió y rechaza si lo vivo cambió. Sin eso, la pantalla abierta desde antes pisa lo que publicó la IA.
- Escrituras en funciones `security definer` ejecutables **solo** por `service_role`, verificado con `has_function_privilege` (no alcanza con leer los `revoke`).

### 3. Permisos por persona

- Una lista global es el piso de todos. Una tabla aparte (`permisos`, que **nace vacía**: los correos no van en la migración) da `todo` a quien corresponda, con los topes multiplicados.
- Lo que nunca, ni con acceso total: secretos (cualquier llave con forma de `key`, `secret`, `token`, `password`), borrar, chats cerrados por privacidad y los permisos del propio conector.
- La lista de llaves de configuración que se pueden escribir **sale del código que las lee**, con una prueba que falla si el motor lee una que la lista no tiene o al revés. Una llave desconocida se rechaza sugiriendo la parecida (`model` → «¿quisiste decir `modelo`?»).

### 4. Que la IA no mienta sobre lo que hizo

Las descripciones de las herramientas, la guía y `quien_soy` son parte del producto. Si un texto dice «queda retenido» y ya entra directo, la IA le dice al usuario que no pasó nada. Prueba: ninguna descripción contiene la palabra del comportamiento viejo.

Las instrucciones del servidor tienen tope de largo (4.096): medirlas en una prueba.

### 5. El ensayo y la prueba

- Cada migración se ensaya contra la base viva en un bloque que **siempre aborta**, con controles negativos (la persona sin permiso frenada, el secreto rechazado, el Deshacer manipulado rechazado).
- Antes de dárselo al equipo, **el dueño hace una prueba de 15 minutos** en un negocio de pruebas, con todo prendido solo durante esa prueba.
- Todo entra **apagado** y se prende con OK.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| Publicar quedaba frenado por una llave fuera de la lista | La lista sale del código del motor |
| La herramienta que manda mensajes a leads se prendió junto con las demás | Las que salen al mundo se prenden aparte |
| El equipo recibe el aviso de las pruebas | Avisarles antes; no hacer un PR para esquivarlo |
| El «quién y cuándo» nombraba a la persona equivocada | Probarlo con dos personas |
| La revisión del candado apagó el conector 10 minutos después de un merge | Ver [`candado-revisado-que-apaga`] |

## Output esperado

- Herramientas de escritura con historial, Deshacer, aviso, topes y bloqueo contra pisar.
- Una tabla de permisos por persona y la lista de lo que sigue siendo solo de la pantalla.

## Ejemplo

**Input:** «Quiero que Pietro publique el prompt desde su Claude, no como borrador».

**Output:** `publicar_prompt` con md5 de origen bajo candado, la versión anterior en el historial, Deshacer, aviso en la campana y tope de 10 por día. Prender o apagar el bot, el modelo y el esfuerzo quedan fuera para quien no tiene acceso total.
