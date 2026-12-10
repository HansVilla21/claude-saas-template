# Índice de skills de proceso (`.agent/skills/`)

**228 skills.** Las leen los agentes vía Read tool: `.agent/skills/<nombre>/SKILL.md`.

Cada una salió de un problema real que ya nos costó tiempo, y documenta **el gotcha**, no solo el procedimiento. Las marcadas ⭐ son **cross-project**: valen en cualquier proyecto, no solo en este.

> **Cómo elegir:** buscá por el síntoma, no por la tecnología. La mayoría de estas skills existen porque algo *parecía funcionar* y no funcionaba.
> **Antes de crear una nueva:** leé `creador-de-skills`.

---

## 🔬 Método de trabajo y verificación

Cómo saber que algo funciona de verdad. Si vas a decir "listo", empezá acá.

| Skill | Qué resuelve |
|---|---|
| ⭐ `verificar-funcionamiento-end-to-end` | El estándar del proyecto: "compila" / "corrió" / "respondió 200" / "se ve bien" **no** son "funciona". Fuente de verdad por capa + Definition of Done de 3 preguntas |
| ⭐ `probar-camino-produccion-sin-efectos-externos` | Probar el camino REAL de producción cortando justo antes del envío al mundo. El flag va en el dato, no en el entorno |
| ⭐ `probar-migracion-contra-base-viva-con-rollback` | `BEGIN` + migración + assertions + controles negativos + bloque que SIEMPRE aborta. Da números medidos, no estimados |
| ⭐ `verificar-base-del-pr-antes-de-mergear` | `MERGEABLE` responde "¿se puede?", no "¿a dónde?". Dos PRs figuraban MERGED y su código nunca llegó a producción |
| ⭐ `enforcement-con-hook-no-con-regla` | Una regla escrita depende de que alguien se acuerde. Cuándo algo merece hook y el gotcha que lo anula |
| `verificar-visual-midiendo-contraste` | Medir el ratio WCAG real en el browser. El instinto daba 3.2:1; medir dio el camino a 6.42:1 |
| `debugging-silent-errors` | `console.error` estructurado, reproducir antes de instrumentar, códigos de error de Postgres/Supabase |
| `worktree-para-no-pisar-el-checkout` | Trabajar cuando otra persona está en el mismo repo (un commit quedó huérfano). Apéndice: **repartir el trabajo entre varios ayudantes** en copias paralelas, aflojar las pruebas compartidas antes de repartir y **borrar una copia enlazada sin vaciar el `node_modules` de la principal** |
| ⭐ `cosechas-en-paralelo-sin-pisarse` | N sesiones a la vez sobre el mismo repo reclaman el mismo número y rompen el conteo. El número se reclama en el PR, el conteo se **deriva**, el índice se **verifica** contra el disco — y un push a una rama no es un cambio entregado |
| `mesa-arquitectonica-multiagente` | Panel multi-agente + jueces adversariales para decisiones arquitectónicas grandes |
| `creador-de-skills` | La meta-skill: cuándo y cómo capturar un proceso |
| ⭐ `git-footguns-de-sesion` | Los 3 que borran trabajo **sin dar error**: untrackear un dir con ediciones sin commitear, dos sesiones sobre la misma rama con `git add -A`, y el Credential Manager multicuenta |
| `respaldo-total-espejo-privado-repo-de-repos` | Cuando el repo del deploy excluye `memory/`, ese cerebro queda en un solo disco. Espejo privado con rama `respaldo-full-<fecha>`, y el trade-off de los `.env` en claro decidido explícito |
| `handoff-dossier-a-otro-proyecto` | Empaquetar un proyecto para que otro agente lo retome sin la conversación |
| ⭐ `verificar-frontend-sin-ver` | Pedirle el CSS al server y listar qué clases generó Tailwind **de verdad**, sin sesión ni captura. El JIT deja clases zombi; `min-width:auto` le gana a tu `w-80` |
| ⭐ `probar-todas-las-ramas-no-solo-la-feliz` | Una prueba verde sobre una rama es evidencia sobre **esa** rama. `frío` con tilde: los leads C y D reventaban con 500 y la primera prueba dio verde |
| ⭐ `brecha-entre-aceptado-y-guardado` | "Se perdió lo que puse" con todo en 200: entre que el sistema ACEPTA el trabajo (subidas, audio, autoguardado, wizards, importadores) y lo GUARDA hay una brecha. Medido: 21 archivos en el Storage, 11 anotados en la base. Qué revisar antes de dar por terminada una pantalla de varios pasos |
| `distinguir-detenido-a-proposito-de-roto` | Una tabla de ejecuciones llena de `running` que nunca terminaron no es una tasa de falla. Separar "se detuvo a propósito" (un portón, un gate) de "se rompió" antes de medir cada cuánto falla y de decidir un rediseño |
| ⭐ `clasificar-por-lista-no-por-fallback` | Una rama "todo lo demás" con efecto hacia afuera (un mensaje, un correo, un cobro) también le responde a lo que el proveedor invente mañana. Clasificar por lista explícita |
| ⭐ `config-que-deja-el-sistema-mudo` | Un guard escrito para el caso feliz (`desde < hasta`, `min < max`) que una configuración rara no cumple nunca: el sistema no tira error, se calla. Validar la combinación al guardar |
| `rama-de-salida-varios-prs` | Juntar N PRs listos en UNA rama que se prueba como producto antes de mergear: el orden, los que se tocan entre sí, y construir encima de lo que todavía no está en `main` |
| ⭐ `coordinar-sesiones-registro-unico` | Sesiones hijas en paralelo sin que el founder se pierda: registro del día, decisiones numeradas de a una y un cuadrito con un solo «Te toca» |
| `ci-sobre-deuda-que-no-se-ignora` | CI en un repo con deuda vieja: bloquea lo tocado y cuenta lo viejo sin frenar |
| ⭐ `cambio-opcional-que-no-toca-a-nadie` | «Sin la opción queda igual»: foto antes y después byte a byte, corrida A/A y control negativo |

## 🗄️ Datos, RLS y seguridad de base

El grupo con más incidentes del proyecto. Casi todos comparten un modo de fallo: **la escritura no avisa.**

| Skill | Qué resuelve |
|---|---|
| ⭐ `detectar-escritura-filtrada-rls` | Bajo RLS, un `update` que no matchea **no devuelve error**: afecta 0 filas y responde éxito. La única detección es `.select()` y contar |
| `rls-write-bloqueada-por-policy-desalineada` | 5 causas de "un rol no puede guardar y no aparece error", con el método de reproducir bajo el rol real |
| `habilitar-rls-tabla-expuesta` | Prender RLS en una tabla viva sin romper el backend (enable + policies juntos, o queda deny-all silencioso) |
| `fuente-unica-derivar-de-hijos` | Dos vistas que muestran "lo mismo" leyendo columnas distintas y divergen: elegir UNA fuente y derivar |
| `jsonb-config-save-no-pisar-campos-ajenos` | Un "Guardar" de config jsonb que borra los campos de otros writers |
| `supabase-edge-function-secret-auth` | Endpoints internos autenticados por secret |
| `chatbot-db-schema-supabase` | Schema multi-canal + multi-nicho |
| `migraciones-postgres-directo-con-guard-de-proyecto` | La Management API da 403 en `security definer` / `create policy`. Y con el MCP apuntando a **otra** base, el guard del ref en el aplicador es requisito, no paranoia |
| ⭐ `soft-delete-bloqueado-por-rls` | La papelera que no borra **ni para el admin**: al poner `deleted_at` la fila deja de satisfacer la policy de SELECT. `with check (true)` no lo evita |
| ⭐ `demo-con-datos-falsos` | Las filas de demo son inventadas y rotuladas, **nunca** registros del cliente. Casi se dejan dos prospectos reales marcados como compradores de $38.500 y $62.000 |
| `datos-reales-vs-seed-demo` | Cuando llega el dato real: **borrar** los agregados sembrados, cazar los fallbacks tipo `?? 47`, blindar `db:seed` |
| `rol-aislado-cartera-rls` | Rol que ve solo su cartera. El bug a cazar es la "cola abierta" que expone las carteras privadas — excluirlas del SELECT **y** del UPDATE |
| `importacion-con-lote-deshacible` | `import_batch_id`: deshacer por `created_at` se lleva lo que entró por el formulario y los webhooks en la misma ventana |
| `historial-importaciones-deshacer` | El paso siguiente: historial de todas las importaciones y deshacer **cualquiera**, incluido lo que «completar» rellenó en contactos existentes. El lote se registra antes de escribir y no se le cree al navegador; «completar» devuelve lo que cambió DE VERDAD (CTE `antes … for update`, sin `RETURNING OLD` en Postgres ≤17); `reverted_at` para no revertir dos veces —si no, vacía lo que puso OTRO lote—; lotes huérfanos hasta el deploy; aviso fuerte para los viejos |
| ⭐ `resultado-de-cita-y-asistencia` | Las citas quedan «agendadas» para siempre y no se sabe cuántos llegan. 🔴 Un trigger viejo convertía CUALQUIER actividad en «último contacto = ahora»: marcar «No asistió» en 49 citas atrasadas dejaba 49 leads «contactados hoy». «Sin marcar» se deriva; marcar es UNA transacción que no pisa lo que marcó otro, deshace con el contacto previo y hace upsert de la actividad; asistencia = realizadas ÷ (realizadas + no asistió), «sin datos» y no 0 %; el no-show propone reagendar |
| `supabase-storage-borra-en-silencio` | `storage.remove()` devuelve `error: null, data: []` sin policy de SELECT: subir funciona y borrar no. Más el índice único parcial que se viola **por el camino**, no por el destino |
| ⭐⭐ `service-role-con-cookies-fuga-de-pii` | `createServerClient` de `@supabase/ssr` **lee cookies y la cookie le gana a la llave**: con sesión la RLS aplica, sin sesión bypasea todo. Un `GET /api/investors` sin login devolvía cédulas y teléfonos reales, con status 200 |
| ⭐⭐ `revocar-execute-incluye-public` | `revoke execute … from anon, authenticated` **no cierra una función**: nace con EXECUTE para PUBLIC y anon lo hereda. En el CRM, una función devolvía nombre o teléfono de cualquier contacto a un `curl` sin sesión, y la de al lado tenía el revoke incompleto. **2º caso** (2026-10-25): un RPC que ESCRIBE, abierto dos meses; mejor `security invoker` que chequear adentro, prueba con rollback por rol (ojo con las «colas abiertas» de la RLS) y dos hallazgos de revisión falsos, desmentidos con `pg_policies` y `pg_proc` |
| `borrar-entidad-con-fk-no-action` | El default de Postgres es **bloquear**. El orden de borrado lo dicta la base: se valida con `BEGIN … ROLLBACK` contra datos reales, y los dependientes de segundo nivel van primero |
| ⭐ `borrar-entidad-deja-sus-archivos` | Borrar un cliente, un usuario o una conversación con adjuntos: las FK con cascade limpian la base, NO el Storage. Antes de decirle que sí a "borrame esta cuenta" |
| ⭐ `historial-de-cambios-por-trigger` | "¿Quién cambió esto y cómo llegó a este estado?": historial por trigger en una tabla propia, no un `audit_log` genérico que nadie llena. Primero se cuentan todos los caminos que escriben la columna |
| ⭐ `supabase-disco-lleno-pasa-a-solo-lectura` | El disco de Supabase se llena, la base pasa a solo lectura y el sistema entero se calla: REST da 522 o se cuelga mientras auth y las Edge Functions contestan rápido |
| ⭐ `vigilancia-cruzada-dos-testigos` | El sistema se cae y **nadie se entera** porque lo que tenía que avisar vive adentro de lo caído (pg_cron no corre con la base en solo lectura; el cron de Vercel no corre con Vercel apagado). Dos testigos en lados opuestos que se miran entre sí, prueba de **escritura**, aviso reclamado una vez, deduplicar sin estado cuando el estado es lo caído, y un aviso para cuando el respaldo tapa la caída |
| ⭐ `candado-revisado-que-apaga` | Una consulta que busca huecos cada hora y apaga la función de riesgo; «RLS sin políticas» no le alcanza |

## 🏢 Multi-tenant y SaaS

| Skill | Qué resuelve |
|---|---|
| ⭐⭐ `elegir-la-cuenta-no-conectar-todas` | Conectar por OAuth **todas** las cuentas que la persona administra: una autorización dejó 16 canales de cuatro clientes dentro de un solo negocio, suscritos al webhook. Listar → elegir UNA → verificarla contra el proveedor |
| ⭐ `config-por-tenant-no-literal-en-el-flujo` | La lógica de UN rubro cableada en el flujo compartido. El guard es un contrato, no un flag |
| `catalogo-multifuncional-por-preset` | Una base que se adapta a cualquier rubro por configuración; rubro nuevo = preset nuevo sin código |
| `crm-admin-panel-master-gated` | Panel admin gateado por rol master |
| `onboarding-cliente-crm` | Alta de un cliente externo de punta a punta, con gotchas numerados |
| `setup-correo-auth-saas` | Subdominio + Resend + Supabase Auth + flujos de reset/invitación (links con `token_hash`, **no** PKCE) |
| `embudo-activacion-saas` | Diseñar el camino confianza → completar → usar → pagar |
| `onboarding-estado-server-side` | Estado de onboarding desde señales reales, no `localStorage` por dispositivo |
| `async-job-pattern` | UI → job → worker → polling + refund de créditos |
| `key-de-ia-en-configuracion` | La API key del proveedor se pega en Configuración y vive **cifrada en la base**, no en el `.env`. El modelo se pregunta a `/v1/models`, no se hardcodea |
| `valor-derivado-pendiente-config` | Comisión/valor calculado de una tabla editable, **sin fallback**: si falta la config el hecho entra igual y el valor queda `pendiente_config` + alerta |
| ⭐ `onboarding-cliente-en-el-producto` | El onboarding del cliente DENTRO del producto, en vez de un Word, un Google Form o mensajes sueltos de WhatsApp, cuando el servicio se configura con información del cliente |
| ⭐ `novedades-dentro-del-producto` | "La gente no sabe lo que agregamos" / "nadie usa X": novedades dentro del producto, y que nunca se olvide anunciar lo que se sube |
| ⭐ `portar-bot-n8n-propio-al-crm` | Mover el bot propio de n8n de un cliente (prompts, persona, historial) al bot único del CRM multi-tenant, donde cada tenant aporta su `bot_config` |
| ⭐ `reparto-leads-por-porcentaje` | Repartir los leads nuevos entre el equipo en proporciones (60/40) aunque los atienda un bot. El «round robin» que ya existía nunca asignó una conversación (un CHECK rechazaba el valor y el error se tragaba), «el que tiene menos» con 60/40 da 5/5, y guardar el dueño en la fila que el bot lee **lo dejaba mudo** |
| ⭐ `descargar-editar-subir-con-cabecera` | Alguien no técnico cambia un texto largo que vive en la base (un prompt, una plantilla) bajándolo, editándolo con su IA y subiéndolo. El archivo dice adentro de qué tenant y de qué versión salió: el de otro cliente no se sube y no se pisa lo que alguien subió en el medio |
| ⭐ `conector-mcp-para-tu-saas` | Que el equipo use tu SaaS desde Claude: OAuth, token que no sirve fuera del conector y desconexión que corta |
| ⭐ `escritura-por-ia-sin-aprobaciones` | La IA escribe directo, con historial, Deshacer, aviso, topes y sin pisar lo de otro |

## 🤖 Bot, n8n y LangChain

| Skill | Qué resuelve |
|---|---|
| ⭐ `opciones-del-modelo-con-significado` | El modelo elige de una lista cerrada que lee una persona (motivo del pase, categoría) **por el nombre**: un estudio médico que manda una regla del negocio salía "El bot se atascó". Tres causas apiladas (falta la opción, nadie explicó qué significa cada una, y el cliente dejó el parche escrito en su propio prompt), cada consumidor de la lista con su orden de despliegue, y la prueba con el modelo real: 9/15 → 18/18 |
| ⭐ `revisor-adversarial-para-decisiones-de-ia` | Un LLM decide con criterios escritos por una persona (estados, calificaciones) y se adelanta: 10 de 10 pases a «Llamada agendada» antes de tiempo. Más autocontrol al mismo pase no sirvió (reescribía las condiciones para que le cerraran); sí un **revisor aparte que busca qué falta**, que no actúa si falla, más citas verificadas por código en UN mensaje. Banco de replay con casos reales: 27/54 → 26/26 |
| `n8n-workflow-build-script` | Deploy vía API PUT + verificación por hash SHA-256 contra el n8n vivo |
| `n8n-workflow-versioning` | Snapshots, tags y procedimiento de rollback |
| `n8n-code-node-debug-pattern` | Debug de Code nodes |
| `n8n-task-runner-no-crypto` | UUID v4 + hash manuales cuando el sandbox restringe `crypto` |
| `n8n-trace-id-postgres-overwrite` | Los Postgres nodes pisan campos custom del item |
| `n8n-merge-combineall-trap` | `combineAll` = cross-product que muere con input vacío |
| `n8n-information-extractor-schema-mode` | `fromJson` espera un ejemplo, **no** un schema literal |
| `n8n-langchain-agent-postgres-memory` | Agente + memoria conversacional en Postgres |
| `n8n-properties-search-tool-pattern` | Tool HTTP con `$fromAI()` desde un LLM agent |
| `n8n-pipeline-rapido-vs-pesado` | Separar el camino que responde del que procesa |
| `bot-multibubble-output-flow` | Responder en burbujas (Formateador → Parser → Split Out → Expand) |
| `bot-handoff-system-end-to-end` | Handoff bot → humano completo |
| ⭐ `marca-del-pase-en-el-chat` | `handoff_*` en columnas guarda solo el último pase: tabla de eventos llenada por trigger, el marcador corrido **después** de la despedida del bot, y el segundo pase que daba **0 filas** en silencio porque devolver al bot dejaba el pase `pending` |
| ⭐ `escribir-toma-la-conversacion` | El equipo escribía y el bot contestaba encima (423 mensajes en 45 días). Trigger en `messages` —`sender_kind='agent'` solo no alcanza: los seguimientos también lo son—, portones otra vez después de esperar y después de pensar, y lo del equipo a la memoria del bot |
| ⭐ `bot-lee-pdf-del-cliente` | El PDF se **resume una vez al llegar** (data URL, solo PDF, MIME antes de bajar, vacío no es éxito) y el texto al modelo **prohíbe opinar**. Con el generador de un estudio inventado en Python puro y los **tres** lugares que tienen que conocer un tipo nuevo |
| `bot-anti-loop-detector` | Anti-loop + descalificación |
| `bot-llm-marker-expand-pattern` | Marcadores del LLM expandidos aguas abajo |
| `bot-whatsapp-unsupported-fallback` | Recuperar los mensajes `unsupported` del clic de anuncio |
| `sales-framework-spsp-whatsapp` | SPSP adaptado a WhatsApp |
| ⭐ `cache-compartida-entre-usuarios` | La caché de prompts solo acierta entre usuarios si lo igual para todos va primero y marcado, y lo de cada uno después. Medir antes de tocar; mover la marca no cambia el texto que lee el modelo |
| ⭐ `workflow-n8n-activo-sin-recibir` | Un workflow ACTIVO puede no estar recibiendo nada: un bot 3 días mudo, en verde y sin un error. Verificar la entrada, sobre todo al migrar un número, cambiar de proveedor o conectar un tenant |
| `cargar-prompt-al-motor` | Cargar en el motor un prompt escrito afuera. Regla del founder (2026-10-17): el texto del autor va **tal cual** y sus trampas se le reportan; lo nuestro es la config (Sonnet 5, aviso al pasar, topes sacados de su texto). Cargado no es listo: se mide el estilo contra sus reglas antes de decir "listo" |
| ⭐ `texto-literal-por-marcador` | El negocio quiere que el bot mande **su** texto tal cual ("como copy paste") y el modelo lo resume, y aunque lo copie la limpieza, el partidor y el recortador lo cambian. El modelo **elige** un marcador `[FICHA:ref]` y el código pega el texto exacto en su propio mensaje; la memoria guarda el marcador. Medido: un recordatorio al final sin las excepciones de la nota las anula |
| ⭐ `probar-bot-con-escenarios` | Un escenario por regla dura, revisor automático de todas las respuestas con control negativo |
| ⭐ `horario-lo-calcula-el-sistema` | El bot promete «en unos minutos» con el negocio cerrado: el horario lo calcula el código |
| `rutas-y-zonas-configurables-del-bot` | Según qué pide y de dónde es, a quién va: configurable y sin adivinar |
| `bot-agenda-citas-en-el-chat` | Ofrecer horarios y reservar dentro del chat con los mismos candados que la página |
| ⭐ `orden-visual-que-decide-el-motor` | El orden de columnas que el usuario arrastra y que el motor lee como regla |
| ⭐ `dependencia-secundaria-que-cae-en-silencio` | El bot contesta y el análisis, los audios o las fotos llevan días fallando |

## 💬 WhatsApp, webhooks e integraciones

| Skill | Qué resuelve |
|---|---|
| ⭐ `bsp-media-expira-archivar-propio` | El CDN del BSP **borra la media a los 7 días** (medido). Se perdieron 54 archivos antes de detectarlo |
| ⭐ `webhook-fanout-sin-reconciliacion` | El proveedor entrega el mismo evento a dos endpoints y nadie reconcilia si uno falla |
| `webhook-contar-event-types-antes-de-arreglar` | `group by event_type` **antes** de tocar el webhook. El mismo error se cometió 3 veces en una sesión |
| ⭐ `conectar-numero-que-ya-recibe` | El número se conectó en el proveedor **antes** que en el CRM y los mensajes se descartaban. Bot apagado y canal en **una** escritura (cargar el canal lo enciende), reproceso firmado por el webhook real y cada mensaje con su **hora real** |
| `conexion-whatsapp-ycloud-supabase-n8n` | Montar la conexión completa en un proyecto/cliente nuevo |
| `ycloud-webhook-to-supabase` | La ingesta que persiste |
| `whatsapp-proactivo-a-staff` | Avisar al equipo por plantilla aprobada cuando pasa un evento en la DB |
| ⭐ `vigilar-proveedor-que-no-avisa` | El número (o la cuenta, o el token) se cae en el proveedor y **no llega ningún evento**: Jacó ~20 días y Roberto ~15 h sin WhatsApp, y al prender la revisión apareció un tercero con 18 días. Revisión periódica con máquina de estados que no avisa de más (2 fallas seguidas, primer chequeo callado, gracia tras conectar, no saber ≠ caído), un aviso por caída y otro por vuelta reclamado de forma atómica, secreto del cron generado en el Vault y franja para todo el equipo |
| `whatsapp-image-delivery-ycloud` | Formato de imagen que Meta acepta (JPG/PNG — WebP se rechaza en silencio) |
| `nota-de-voz-real-whatsapp` | Nota de voz con la ondita, no adjunto |
| `outbound-delivery-server-action` | Envío saliente confiable desde el CRM |
| `ingesta-email-cloudflare-worker` | Correo → Worker → Edge Function, idempotente y por usuario |
| `gmail-forwarding-auto-confirm` | Auto-confirmar el reenvío server-side |
| `apify-integration-pattern` | Fetch directo, normalización `-1`/null, `ScraperError` tipado |
| `prospai-webhook-crm` | LinkedIn → CRM: los 16 eventos, el payload de prueba con placeholders literales que hace fallar el test, guardar crudo antes de validar |
| `fathom-transcripciones-al-crm` | El body **crudo** antes de parsear (re-serializar rompe la firma); el webhook-id es la clave de idempotencia; 🔴 `ON DELETE CASCADE` en la tabla de eventos borra el historial |
| `manychat-instagram-al-crm` | IG → CRM **sin** la API de ManyChat (esa es pull y cuesta): "Solicitud externa", push, Pro estándar. El receptor ya existía — grep + curl antes de reconstruir |
| ⭐ `salida-a-crm-externo` | Lo que entra a tu CRM aparece solo en el CRM del cliente (Zoho, HubSpot), en una dirección y sin romper sus automatizaciones. Lo caro solo aparece contra su cuenta viva: el enlace que abre el inicio en vez del registro, el Lead borrado que da un 400 suelto y no un 404 |
| `meta-ads-conexion-oficial` | Standard Access alcanza para multi-negocio, pero un tercero no puede autorizar tu app → no hay OAuth. La cuenta se **fija**, nunca se lista |
| ⭐ `meta-tech-provider-de-cero-a-app-review` | Ser Tech Provider de Meta para que cada cliente conecte SU WhatsApp/IG/Messenger: las 7 puertas en orden, los 4 bloqueos que aparecen recién al conectar el primer número (verificado ≠ registrado; sin App Review no se conecta ni el número propio) y la revisión de la app pantalla por pantalla |
| ⭐ `eventos-a-meta-desde-crm-whatsapp` | Avisarle a Meta qué lead de un anuncio que abre WhatsApp calificó o compró (Conversions API de mensajería). Con el número en un BSP tu app **no puede ser socio** de la cuenta ("número máximo de socios"): el token lo genera el portafolio del cliente sobre tu app, con aprobación de otro admin. Y `events_received: 1` **no** es "procesado": sin el permiso revisado, Meta acepta y no muestra nada |
| ⭐ `fb-login-sdk-fedcm-y-callback` | `FB.login` con `config_id` que falla solo en producción: FedCM tira tu configuración ("la app necesita al menos un permiso compatible") y el SDK rechaza un callback `async`. Se diagnostica leyendo la URL de la ventana |
| ⭐ `whatsapp-coexistencia-embedded-signup` | Conectar el número que el negocio sigue usando en el celular y traer 6 meses de chats sin que el pasado dispare avisos, "no leídos", realtime ni ventanas de 24 h falsas |
| ⭐ `webhook-meta-multicanal` | Recibir WhatsApp, Instagram y Messenger directo de Meta con una sola URL: traductores puros por sobre → eventos normalizados → un procesador |
| ⭐ `estado-antes-que-mensaje` | El aviso del proveedor (entregado, pagado) llega antes que la cosa y el webhook lo descarta: tabla de pendientes + trigger + candado por id, sin deadlock |
| ⭐ `nombre-de-relleno-visible` | "Lead sin nombre" tratado como nombre: le gana al teléfono en pantalla y sale "Hola Lead," en plantillas. `nombreReal` para hablarle a la persona, `nombreVisible` para mostrarla |
| `agendamiento-google-calendar` | Calendly propio sobre Google Calendar. Lo que lo mata en silencio: dejar la app en "Testing" — el refresh token vence a los 7 días y la agenda muere un martes |
| ⭐ `coexistencia-leido-y-sin-leer` | Con coexistencia: "los chats se abren solos" en el celular, no queda la burbujita de nuevos, o el lead ve azul y nadie le contestó. "Leído" en WhatsApp y "sin leer" en el CRM |
| `primer-contacto-sin-texto` | Leads de anuncios click-to-WhatsApp que llegan como `unsupported` (error `131060`) sin texto y nunca reciben respuesta, y que además inflan el "Sin atribución" de las campañas |
| ⭐ `wamid-dos-formatos-y-memoria-del-bot` | Borrar o editar un mensaje de WhatsApp: la API no lo permite (el cliente lo sigue viendo), el `revoke`/`edit` da `target_not_found`, y el bot tiene que olvidarlo en su propia memoria |
| ⭐ `envios-que-sobreviven-al-deploy` | Mensajes en «Enviando» para siempre después de un deploy |
| ⭐ `mensaje-automatico-no-es-persona` | La bienvenida automática del celular calla al bot |
| ⭐ `cambiar-flujo-prendido-sin-mandar-atras` | Editar un seguimiento prendido mandaba de golpe a quien ya había pasado |
| `recordatorios-de-cita-sin-el-motor-de-seguimientos` | Avisar antes de la cita sin colgarse del motor de mensajes programados |
| ⭐ `avisos-push-pwa-sin-app-de-tienda` | Que el celular avise con el sistema cerrado, sin publicar una app |

## 🎨 UI, UX y frontend

| Skill | Qué resuelve |
|---|---|
| ⭐ `guia-interactiva-sobre-pantallas-reales` | Un sistema que **acompaña** paso a paso marcando el botón real (no un manual). El recorrido es un **dato**, el motor es puro, y el catálogo se **prueba** contra el código (anclas, nombres de botón, roles, hechos) con control negativo. Incluye la revisión que ninguna prueba hace y el **barrido en navegador real** (scripts) |
| ⭐ `guia-pasos-dentro-de-ventanas` | Tocar el panel de la guía cerraba la ventana y borraba lo escrito; un paso `campo` adentro se trababa; `volverSi` retrocedía solo. El patrón: **la ventana se explica en el paso que la abre**, y cuándo sí valen `campo` y `volverSi` |
| ⭐ `editar-dato-que-el-webhook-reescribe` | "Editar contacto" cuando una integración también escribe los datos: el webhook pisaba el nombre en cada mensaje y la edición **volvía atrás sin error**. Un dueño por campo, precedencia en el resolver único (medida antes: 13 de 1.769), teléfono de solo lectura si hay id del proveedor, modal no optimista, y un cumpleaños como `date` |
| ⭐ `lectura-cortada-por-max-rows` | "Se guardó pero al recargar no está": PostgREST corta en 1.000 filas **sin error** y faltan las más nuevas. Diagnóstico (logs de clave duplicada + conteo por tenant + prueba con control positivo), el helper `leerTodo` paginado con orden total, y por qué `.limit()` y subir `max_rows` no lo arreglan. **2º caso** (8.022 leads, 7 pantallas): `.in()` revienta con ~500 ids (la URL) y sin mirar `error` devuelve vacío → `fetchIn` en tandas; decidir con `count`; el orden decide qué se pierde; `count head`; barrido de todas las lecturas; verificar contra SQL directo; tope explícito si el fix cambia algo hacia afuera. **3er caso** (2026-10-24): `.in()` en una ESCRITURA tumba la acción en lote entera (350 uuid pasan, 400 no) → `enTandas` en orden; un hilo se lee desde lo ÚLTIMO (desc + techo + reverse) — una importación de historial llevó un chat a 4.841 y se abría en junio |
| ⭐ `paginar-lista-en-servidor` | La continuación del tope de 1000: con la lectura arreglada, la lista mandaba 4,2 MB por visita y su kanban pintaba 111.074 elementos (3,3 s congelada). Primero medir peso, lectura y pintado por separado y topar lo que pinta «todo»; después, vista SQL con `security_invoker` —sin eso le muestra todo a cualquiera—, UNA implementación de filtrar y ordenar reusada en página, contadores, ids, CSV y kanban, las trampas de PostgREST (NULL fuera de `neq` dentro de `or()`, `*` comodín, 416 en una página que ya no existe), la prueba vieja contra nueva en la base real y medir CON la RLS |
| ⭐ `contadores-que-siguen-los-filtros` | Tarjetas y chips con número junto a una barra de filtros: el número = las filas que aparecen al tocarlo. Conteo por facetas (todos los filtros menos el que la tarjeta controla), con la misma función de filtrado que la tabla y prueba de propiedad |
| ⭐ `menu-de-comandos-en-composer` | Escribir `/` o `:` y que el chat abra un menú (plantillas, emojis): menú **en el flujo**, detección pura que no se dispara con `1/2`, la hora ni `:)`, cursor atado al texto, Enter que **elige y no envía**, dos menús en un mismo textarea, y por qué la lista de plantillas mostraba todo el cuerpo (`line-clamp` + `block` en el mismo elemento) |
| ⭐ `selector-de-emojis-tipo-whatsapp` | Selector de emojis "como WhatsApp": se compra hecho (`emoji-picker-element`, carga tardía, datos propios) y el trabajo está en los bordes — el buscador no ignora **tildes** (4 → 26 resultados), las **banderas no existen en Windows** (polyfill de 77 KB solo donde hace falta), el botón aplasta la fila del composer (medir la **columna** con container query, no la ventana) y en celular enfocar sube el teclado encima del panel |
| ⭐ `no-decidir-dentro-del-updater` | La pantalla lo muestra hecho y la base no se enteró: una bandera prendida **adentro** del updater de `setState` se lee antes de que React lo corra. Medirlo con 3 registros, sacar la decisión afuera y verificar contra la base |
| ⭐ `auditar-responsive-midiendo` | El desborde no es "algo muy ancho": es algo que **se niega a encogerse**. Las 3 formas, invisibles para tsc y el linter |
| ⭐ `acciones-en-lote-seguras` | Selección múltiple sin los 3 desastres típicos (actuar sobre lo que no se ve, decir 50 cuando cambiaron 40, ser más permisivo que la app) |
| ⭐ `reporte-in-app-con-snapshot-efimero` | Reportar un bug cuando lo que hay que reportar es efímero y el servidor no puede reconstruirlo |
| `drill-down-numero-a-lista` | Hacer clickeable un número del dashboard — comparando las DEFINICIONES antes de enlazar |
| `ui-distintiva-no-ai-default` | No caer en el "default genérico de IA" al crear o rediseñar |
| `reskin-marca-coherente` | Migrar un template heredado a una marca propia (landing == app) |
| `prototipo-ui-a-datos-reales` | Conectar un prototipo mock a datos reales sin reescribir la UI |
| `dialogo-confirmacion-no-nativo` | Nunca `window.confirm`/`alert`/`prompt` — regla del founder |
| `popover-portal-no-absolute` | Popovers SIEMPRE con portal, NUNCA `absolute` (el mismo bug 3+ veces) |
| `toaster-montado-por-scope` | Toasts que no aparecen y no dan error: falta el `<Toaster>` en ese scope |
| `refrescar-vista-server-tras-mutacion-cliente` | "Hago algo y tengo que refrescar para verlo" |
| `pantalla-se-actualiza-sola` | "Tengo que recargar constantemente": lo que cambian OTROS (una reserva por link, la asistente, un webhook) y las pestañas abiertas horas. Primero diagnosticar (no todo «recargar» es dato viejo); `router.refresh()` al volver a la pestaña y cada minuto con freno por inactividad —Vercel Hobby cuenta CPU—; solo en pantallas auditadas, no en el layout; cachés del cliente con refresco silencioso |
| `realtime-canal-muere-en-silencio` | El canal se cae y la UI queda vieja hasta F5 |
| `supabase-realtime-broadcast-pattern` | Broadcast Changes (`postgres_changes` está deprecado) |
| `desktop-notifications-from-realtime` | Notificaciones del SO enganchadas a un realtime por-usuario |
| `intencion-ui-persistir-sessionstorage` | Persistir una intención que la DB no distingue (marcar no-leído) |
| `inbox-message-bubble-render` | Render de burbujas multi-tipo |
| `crm-inbox-conv-list-filters-strip` | Tira de filtros horizontal con scroll + fades |
| `crm-contact-detail-tabs` | Ficha de contacto full-page con pestañas |
| `selector-que-obliga-eleccion-consciente` | Cero preselección + tarjeta con descripción y ejemplos, jerga interna fuera. El `null` de "todavía no eligió" vive en el estado **local** de la pantalla, nunca asciende al tipo del dominio |
| `galeria-rapida-thumbnails-url-estable` | El polling que re-firma signed URLs recarga **todas** las imágenes en cada tick. La cura es una URL estable por id, no optimizar el polling |
| ⭐ `manual-de-ayuda-dentro-del-producto` | El manual vive en `/ayuda` y se **lee de las pantallas reales**, no de memoria. Contenido como dato tipado; el enlace no pasa por el gate del nav |
| `construir-landings-cliente` | 3 landings de conversión sobre el material real del cliente: blueprint, autoridad por landing, audio-testimonios, subdominios DNS-only |
| `boton-llamar-softphone-vs-telefono` | `tel:` en Mac se lo queda FaceTime. Los softphones registran `callto:`, que cae directo sin configurar nada. **2º caso** (elegir Zoiper, WhatsApp o Zoom): `wa.me` sin código de país no abre (le pasaba al 60 % de la base), WhatsApp no empieza llamadas por enlace, Zoom solo marca con Zoom Phone, casillas con varios números, el canal recordado sin romper la hidratación, y en Windows `callto:` hay que asignarlo a mano |
| ⭐ `portar-el-diseno-no-interpretarlo` | Si te pasaron un diseño, el trabajo no es diseñar: es **portar**. Grepear las etiquetas y construir con tu estética cuesta la pantalla entera — y cada superficie del handoff puede traer su propio sistema |
| ⭐ `aviso-derivado-que-se-apaga-solo` | Cuando piden "notificaciones para estar al tanto": un aviso que se deriva del estado y se apaga solo, en vez de una tabla `notificaciones` con `leido` |
| `canal-realtime-compartido-por-topic` | Dos componentes montados a la vez (la campana de escritorio y la de celular escondida con CSS) piden el mismo canal de Realtime y uno queda sordo: "las notificaciones no son confiables" sin nada mal en la base |
| ⭐ `lectura-y-realtime-sin-hueco` | El mensaje que cae entre la lectura inicial y la suscripción al canal: está en la base y en la lista, pero no en el chat abierto hasta recargar. Toda pantalla que arma su estado con lectura + stream en vivo |
| `ventana-con-direccion-propia` | Un modal que se abre encima de donde estás y sigue teniendo URL (configuración, ficha, perfil, foto): se comparte, se recarga y se enlaza. Cuándo sí, y cuándo alcanza con un diálogo común |
| ⭐ `ayuda-que-se-encuentra` | El manual está adentro y nadie encuentra nada: buscador que perdona y temas que espejan el menú |
| ⭐ `formulario-que-escribe-en-el-contacto` | Formularios cuyas respuestas quedan en la ficha, decidiendo el destino en la base |
| `citas-colectivas-todos-juntos` | Un servicio que dan varias personas a la vez e invitados del cliente |

## 📊 Números, dinero y tiempo

| Skill | Qué resuelve |
|---|---|
| ⭐ `porcentaje-necesita-minimo-muestra` | Una tasa que **ordena** una lista necesita mínimo de muestra. 1 lead / 1 cierre = 100% encabezando la tabla donde se decide el presupuesto |
| `umbral-compartido-cron-cliente` | El mismo umbral en un cron SQL y un filtro TS, sin que diverjan |
| `inicio-dia-timezone-fija` | "Hoy" anclado a una TZ fija, no al runtime (bug clásico server-UTC vs negocio-local) |
| ⭐ `motor-de-horarios-libres` | Agenda propia tipo Calendly: el motor de horarios libres como función **pura** que usan la página, el bot y la vista previa (listar y validar con la misma función, el error abierto de Cal.diy). Día especial > feriado > semana, márgenes que agrandan lo ocupado y no el borde, grilla alineada a la hora en punto en la zona del **negocio**, cupos, límite diario, ventana por el inicio, la zona del cliente con ±2 días. Feriados de CR en código (Pascua). Trae el motor, 52 pruebas y el esquema en `assets/` |
| ⭐ `reservar-sin-pisarse-pagina-publica` | La página para que un cliente reserve solo y el link para mover o cancelar. El motor ofrece y la **base decide quién gana**: candado por servicio y por candidato (ordenado por id) y revisión de choques, cupo y límite del día bajo el candado. Token como sha256, respuestas con su pregunta copiada, márgenes congelados, antibot sin cuentas, contacto sin pisar, avisos anotados en la cita. Probada con una carrera real de 7 rondas. Trae la migración, las acciones, el formulario y la prueba de carrera en `assets/` |
| `dinero-multimoneda-app-financiera` | Precisión decimal + moneda nativa por cuenta (evita "plata fantasma") |
| `tipo-de-cambio-real-bccr-hacienda` | FX real de Costa Rica sin API key, con caché y fallback |
| `creditos-por-imagen-reserva-y-refund` | Cobrar por la unidad que **cuesta**, no por la request: ledger append-only, refund por unidad fallida, y el founder exento por **saldo**, no por código |
| `pagina-de-cuenta-billing-saas` | Tarjeta de estado + período de gracia + historial del ledger |
| `probar-pasarela-de-pago-en-prod` | Validar pagos end-to-end con productos de $1 cuando el sandbox está caído |
| `feedback-con-recompensa-en-creditos` | Otorgamiento **manual**, para controlar costo y evitar gaming |
| `watermark-en-display-plan-gating` | Nunca servir el master limpio a un free. Un overlay CSS es decoración, no seguridad |
| ⭐ `comisiones-por-quincena-y-pagos-fijos` | Comisiones que se pagan en fechas fijas con factura (el 15 y el 28): cada pago se comisiona en la quincena en que ENTRÓ, el calendario es un dato que el cliente edita y no código, UNA función decide la factura de una fecha y un trigger guarda el resultado (recalcular con el calendario de hoy reescribe facturas pagadas), y los pagos fijos que se generan solos |
| ⭐ `costo-real-de-ia-por-cliente` | Cuánto cuesta de verdad cada cliente: IA anotada, mensajes cobrados y fijos repartidos |

## 🔐 Auth y deploy

| Skill | Qué resuelve |
|---|---|
| `auth-supabase-google-nativo` | Email/clave + Google nativo que muestra tu dominio |
| `supabase-google-login-movil-vs-desktop` | GIS en desktop vs OAuth redirect en móvil (la sesión no se establecía en el celular) |
| `deploy-seguro-vercel-preview-prod` | Preview → prod sin romper |
| `verificar-ui-detras-de-auth-en-local` | Verificar una pantalla detrás de login sin poder loguearte: sacar la ruta de `PROTECTED_PREFIXES` en local **y revertir** — el revert es parte del cambio |
| ⭐ `subir-archivos-grandes-sin-pasar-por-el-servidor` | Vercel corta todo request a **4.5 MB** en el edge: `bodySizeLimit` no salva y tu validación de tamaño nunca corre. URL firmada + subida directa al storage |
| ⭐ `trabajar-en-la-cuenta-del-cliente` | Su GitHub y su Vercel: una credencial por host en Windows, la regla `insteadOf` que reescribe SSH→HTTPS, y por qué **`git push` no deploya** en Hobby |
| `dominio-que-envia-pero-no-recibe` | Enviar y recibir son dos sistemas. Sin **MX** cada respuesta a un boletín rebota, y el proveedor no avisa porque su tablero está verde |
| `programar-envios-cron-vercel` | ⚠️ El gotcha decide la feature: Hobby corre el cron 1×/día y no a la hora exacta. En su proyecto la feature se **quitó** en vez de mentirle al cliente |
| `firma-electronica-simple-con-validez-legal` | Firmar sin comprar DocuSign y que la firma pruebe algo: identidad → código de un solo uso al canal ya registrado → confirmación, con el PDF **congelado** y su hash. Lo que falta casi siempre no es la identidad, es la integridad |
| `rate-limit-en-memoria-no-existe-en-serverless` | Un `Map` de módulo no cuenta nada en producción, pero **frena perfecto en local** — así termina marcado como hecho. El estado del límite vive fuera del proceso y se prueba contra producción |
| ⭐ `link-gastado-por-antivirus` | El antivirus del correo abre el enlace antes que la persona y lo gasta |

## 📦 Entregar el proyecto

Que el sistema no muera con vos. Los dos documentos tienen lectores distintos.

| Skill | Qué resuelve |
|---|---|
| ⭐ `reporte-de-traspaso-del-proyecto` | Un repo **no** es un traspaso: 13 secciones, y la #8 (accesos — dueño, quién paga, qué vence) es la que salva el proyecto. Los pendientes se parten por dueño |
| ⭐ `manual-de-ayuda-dentro-del-producto` | El documento hermano, para quien **usa** el sistema (ver arriba, en UI) |

## 🧾 Cotizar

| Skill | Qué resuelve |
|---|---|
| `cotizar-crm-desde-llamada` | De la transcripción de una llamada a la cotización del CRM, sin prometer de más: de dónde sale cada dato que "no tenemos", y cada promesa cruzada con el código vivo. El generador vive en el repo privado de PM |

## 💡 Estrategia, marca y oferta

| Skill | Qué resuelve |
|---|---|
| `evaluar-icp` · `definir-avatar` · `descubrir-dolor` · `construir-oferta` | El pipeline de oferta sobre el framework Hormozi (`memory/frameworks/hormozi.md`) |
| `arrancar-angosto-antes-de-ensanchar` | El negocio hace muchas cosas: separar el **paraguas** (todo lo que vendés) de la **cuña visible** (LA cosa que mostrás una y otra vez) |
| `filtro-de-esencia-de-marca` | El gate previo a publicar: ¿esto se rastrea al posicionamiento, o nos subimos a un tema porque estaba de moda? Corre **al entrar** al plan, no al publicar |
| `matar-el-olor-a-ia` | Catálogo de tells del texto generado y cómo borrarlos sin mover el claim. En mensajes de bot no es estilo: es producto |
| `destripar-video-de-competencia` | Que Claude **vea** el video, no que lo lea: frames con ffmpeg + separar OBSERVADO de INFERIDO. Leer por caption daba "reels de 15-30s"; medir dio ~83s |

## 🌐 Sitio público, catálogo y CMS para cliente PYME

La vertical que no es n8n/WhatsApp/CRM: web pública + catálogo + panel para que el cliente lo mantenga solo.

| Skill | Qué resuelve |
|---|---|
| ⭐ `auditar-datos-antes-de-programar-features` | Antes de convertir el feedback de una llamada en un plan, **contá las filas de producción**. Tres quejas que sonaban distintas eran un solo agujero: 81/83 sin precio, 0/83 con descripción |
| `catalogo-desde-pdf-del-cliente` | El catálogo vive en PDFs de Canva, que exporta el texto letra por letra. Importador que **no** escribe en la base: produce CSV + informe de cruce |
| `fotos-de-pdf-con-revision-humana` | Extraer fotos midiendo nitidez, y **nunca** subirlas automático: los catálogos del cliente traían stock y un render de IA con marca de agua |
| `chatbot-web-tools-sobre-datos-vivos` | Asistente en la web (no WhatsApp): el catálogo va en **herramientas**, no en el prompt — precios exactos y costo que no crece con el catálogo |
| `completitud-de-contenido-en-el-panel` | Que un cliente no técnico termine de llenar 230 fichas. La IA redacta prosa, el **humano** pone los hechos |
| `panel-en-subdominio-por-middleware` | `admin.cliente.com` sirviendo el panel por rewrite, con la sesión refrescada en el mismo middleware |
| `reporte-de-estado-para-cliente-no-tecnico` | Los **tres** documentos son distintos y mezclarlos cuesta la reunión: resumen, hoja de revisión y reporte de estado |
| ⭐ `seo-local-y-search-console` | "¿Cómo salimos primeros en Google?": en lo local mandan la **ficha de Maps y las reseñas**, no la web. La copia vieja que se declara canónica (308 por host), títulos con lo que se busca, el mito del "un solo H1" y Search Console por DNS sin tocar el SPF |
| `supabase-free-se-pausa-y-tumba-el-sitio` | El plan gratis se pausa por **inactividad** — o sea justo en pilotos y demos. Diagnóstico en 30s por API |

## 🖼️ SaaS con motor de IA generativa

Construir un producto donde el valor lo produce un modelo. El patrón que las une: **el motor casi nunca es el problema**.

| Skill | Qué resuelve |
|---|---|
| ⭐ `causa-raiz-mala-calidad-ia-esta-en-el-input` | El hallazgo madre: cuando un producto de IA saca output malo con usuarios reales, la causa raíz casi nunca es el motor — es un **input malo que el producto aceptó sin avisar**. Orden de sospecha de 5 pasos y plan de 3 capas |
| ⭐⭐ `motor-de-recetas-de-prompts-para-imagen` | El moat: prompt por bloques + rotación con paso **coprimo** para que no salgan gemelas (el bug era `angles[i % 5]` con count=9 — aritmética, no modelo) + las 7 reglas que sobrevivieron a producción |
| ⭐ `probar-motor-ia-fuera-de-la-app` | Correr el módulo **real** desde un script standalone: A/B sobre datos reales por ~$0.50, sin auth, sin créditos y sin ensuciar la base |
| `gate-0-validar-motor-antes-de-construir` | Harness aislado con criterios de PASS escritos **antes**. 12 imágenes y $0.76 decidieron endpoint, costo por unidad y latencia — y descartaron un subsistema entero |
| `limites-del-motor-de-imagen` | Los 3 techos: la moderación la dispara la **foto**, no el prompt · las imágenes-referencia no transfieren estilo en `edits` · el residuo del modelo se anota, no se pelea |
| `generar-creativos-de-anuncios-con-ia` | Incluye la regla de coherencia de marca: producto simple → anuncio simple |
| `anexar-creativos-a-pack-existente` | "Generar más" y "variar UNO" sobre el mismo job: claim atómico done→running, offset de path, `finally` siempre a done, reserva/refund |
| `anti-abuso-costo-ia-saas` | Defensa en profundidad para un SaaS con motor de IA: email-verify, blocklist de desechables, tope por IP/día y tope global de costo — env-tunable y fail-open |

## 🎯 Ejecución y modo de trabajo del founder

| Skill | Qué resuelve |
|---|---|
| ⭐ `tarjeta-de-hoy-una-sola-cosa` | Toda la estrategia lista y cero output: el bloqueo no es falta de plan, es que abrir el proyecto exige **decidir**. `HOY.md` ejecutable sin abrir nada más + gate numérico de salida |
| ⭐ `perfil-de-operador-del-founder` | El `CLAUDE.md` documenta **qué** se construye; nadie documenta **cómo** responderle al humano que dirige. La corrección que el founder hace dos veces es una regla que falta en un archivo |
| `archivar-en-vez-de-borrar` | La maquinaria sobrante cobra renta. Cambiar "¿esto sirve?" (irrefutable) por "¿se usó en 4 semanas?" y archivar con `git mv` |

---

## Historial por tier

El orden **cronológico** de captura (qué salió de qué sesión, con el contexto completo de cada tier) está en `CLAUDE.md`, sección "Estructura del template" → `.agent/skills/`. Este README es el índice **temático**; el de `CLAUDE.md` es el **narrativo**.
