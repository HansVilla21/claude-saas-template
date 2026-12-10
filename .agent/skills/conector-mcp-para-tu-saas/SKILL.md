# Skill: Conector MCP para tu propio SaaS (que el equipo lo use desde Claude)

> Capturada 2026-12-10, de las fases 0 y 1 del MCP del CRM (Supabase + Next.js en Vercel), en producción. La parte de escribir va en [`escritura-por-ia-sin-aprobaciones`] y el vigilante del candado en [`candado-revisado-que-apaga`].

## Cuándo usar esta skill

- El equipo quiere preguntarle a Claude por los datos de **tu** producto (conversaciones, números, configuración) sin pasarte capturas.
- Vas a exponer un `/api/mcp` propio con login real, no con una llave compartida.
- Ya tenés RLS multi-tenant y no querés abrirle un agujero con el token de la IA.

## Proceso

### 1. Tres anillos, para que un token robado no sirva fuera del conector

| Anillo | Dónde | Qué hace |
|---|---|---|
| 1 | La app web | Un token con `client_id` **no es** una sesión: las pantallas y las server actions lo rechazan |
| 2 | Supabase Auth | Un *Custom Access Token Hook* le pone `role = conector_mcp` a todo token con `client_id`. Ese rol no tiene **ningún** permiso: PostgREST, Storage y Realtime responden 42501 |
| 3 | La base | Políticas `as restrictive` en toda tabla con RLS: un token de conector no inserta, no actualiza, no borra, y solo lee una lista blanca |

El servidor MCP **nunca usa el token de Claude contra la base**: verifica el token entero (ES256, emisor, rol, cliente y persona en listas), y firma su propio JWT interno de 60 s con `role = authenticated`. Así la RLS de la persona sigue mandando.

### 2. La pantalla de consentimiento no puede guardar el permiso

Si Supabase guarda el permiso, **la segunda vez aprueba solo, sin clic**: alguien puede mandarle a una persona del equipo un enlace de «conectar» de su propio cliente y quedarse con el acceso. Por eso:

- se revoca el permiso **apenas se aprueba**, así cada conexión pasa por un clic y un aviso;
- si aparece un permiso guardado, no se sigue;
- lista de personas permitidas **y** de clientes permitidos; sin cualquiera de las dos, no se aprueba nada;
- sin iframe y sin caché;
- el `next` del login se valida contra una sola ruta propia (si no, es una redirección abierta).

Registro automático de clientes **apagado**: Claude se conecta con un id de cliente fijo que se pega una vez.

### 3. Desconectar tiene que cortar en el acto

- **No se revoca comparando el `iat`:** un refresh trae `iat` nuevo y el token «revocado» revive. Se compara contra `auth.sessions.created_at`, que no cambia, y un token cuya sesión ya no existe está revocado.
- «Desconectar» anota la revocación **y** borra las sesiones del conector (con ellas, los refresh tokens).
- Interruptor global en una tabla de configuración y **edad máxima** (30 días): se vuelve a iniciar sesión solo en el conector, no en el navegador.

### 4. Las funciones DEFINER son la puerta de atrás

Una función `security definer` que lee saltándose la RLS le sirve a cualquier `authenticated`. A cada una se le agrega una línea que tira 42501 si el token es de conector. Los helpers de la RLS (`is_master()`, `mis_agencias()`) no se tocan: responden solo sobre el propio usuario.

Al reemplazarlas, el cuerpo se copia de `pg_get_functiondef` de la base **viva**, no del archivo de migración.

### 5. El servidor de lectura

- Puerta en **cada llamada**: token, JWT interno, no revocado, y el rol exigido de verdad (si pedís `super_admin`, exigilo; un `support_readonly` que solo se mira en la pantalla no es de solo lectura).
- Registro de la llamada **antes** de responder. Si no se pudo registrar, no responde.
- Límites: por minuto, por día, y uno aparte para las llamadas con datos personales.
- Sin credenciales y sin correos de contactos, ni siquiera los escritos dentro de un chat (filtro sobre el texto).
- Solo en producción (en un preview responde 404).
- `/.well-known/oauth-protected-resource` (RFC 9728).

### 6. La guía del sistema la sirve el propio MCP

Instrucciones al conectar más una herramienta de consulta, no un skill suelto: se actualiza con el deploy y nadie instala nada. Con un candado en el `pre-push` (como Novedades y Ayuda) para que no se desactualice.

### 7. Probar de punta a punta, con la base real

Mínimo: sin token, token del navegador y cliente fuera de lista → 401; persona sin rol → 403; todas las herramientas; búsqueda de correos y teléfonos completos en las respuestas; Origin ajeno; GET → 405; el registro; desconectar y que la **llamada siguiente** dé 401.

En el caso real la corrida 36/36 cazó dos fallas que las unitarias no: la llave privada no se importaba (`key_ops` del JWK) y salía un correo escrito dentro de un chat.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| Encender el hook de tokens rompe el login de **todos** si falla | La función no puede tirar error nunca; se prende en horario muerto, con la prueba de login y la vuelta atrás listas |
| Supabase cachea las llaves ~20 minutos | Importar la llave nueva y probar media hora después |
| Claude no ve una herramienta nueva | En claude.ai hay que reconectar; la app de escritorio cachea la lista hasta salir desde la bandeja |
| Una herramienta manda mensajes hacia afuera | Se lista aparte y `quien_soy` lo dice |
| Cuentas personales de Claude del equipo | Decidir antes qué ve cada uno, y recomendar apagar el entrenamiento con sus chats |

## Output esperado

- Pantalla de consentimiento, servidor `/api/mcp` de solo lectura, rol sin permisos, hook, políticas restrictivas, desconexión que corta y pantalla con las conexiones vivas.
- La prueba de punta a punta repetible.

## Ejemplo

**Input:** «Necesito que Pietro pueda ver el CRM desde su Claude sin que me pida capturas».

**Output:** fase 0 (login y candado) y fase 1 (15 herramientas de lectura con registro y límites). Antes de prender nada en producción, cada paso pasa por un OK aparte; la primera conexión real la hace el founder.
