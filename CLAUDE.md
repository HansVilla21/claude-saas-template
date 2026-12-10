# Claude SaaS Template

## Qué es este proyecto

**Template madre** para construir SaaS y aplicaciones web con Claude Code como copiloto. Provee un sistema completo de agentes especializados, skills curadas, memoria estructurada, y referencias de calidad para arrancar proyectos sin partir de cero cada vez.

Este NO es un proyecto en sí — es la **base reusable** desde la que se inicializan proyectos concretos en `proyectos/<nombre>/`.

## Cómo se usa

### Para arrancar un proyecto nuevo

1. Crear carpeta en `proyectos/<nombre-del-proyecto>/`
2. Inicializar la estructura mínima dentro:
   ```
   proyectos/<nombre>/
   ├── .claude/agents/        ← agentes específicos del proyecto (ia, scraping, etc.)
   ├── .agent/skills/         ← skills propias del proyecto (procesos repetibles)
   ├── memory/                ← cerebro del proyecto (proyecto, posicionamiento, stack, decisiones)
   ├── inputs/                ← material de entrada
   ├── outputs/               ← entregables
   ├── templates/             ← prompts y formatos del proyecto
   ├── src/                   ← código de la aplicación
   ├── docs/                  ← documentación técnica
   ├── CLAUDE.md              ← instrucciones específicas del proyecto (extiende a este)
   ├── .env.example, .env, .gitignore, README.md
   └── (opcional) .mcp.json   ← MCPs específicos del proyecto
   ```
3. Cada subproyecto es un **repo de git independiente** (ver "Versionado" abajo)

### Para usar este template como referencia

- Los **agentes en `.claude/agents/`** están disponibles automáticamente para Claude Code en cualquier subproyecto
- Las **skills de Claude Code en `.claude/skills/`** también — son project-local del template pero se heredan a cualquier sesión que se abra desde la raíz
- Las **skills de proceso en `.agent/skills/`** las leen los agentes vía Read tool — son procesos repetibles aplicables a cualquier SaaS (ICP, oferta, avatar, pain discovery, meta-skill)
- Los **frameworks en `memory/frameworks/`** son la "biblia operativa" compartida que los agentes consultan (ej: Hormozi)
- Los **repos en `inputs/repos-referencia/`** son material de consulta para los agentes

## Estructura del template

```
.
├── .claude/
│   ├── agents/        Agentes genéricos reusables (17):
│   │                  · técnicos (8): arquitecto, frontend-builder, backend-builder,
│   │                    code-reviewer, debugger, security-auditor, penetration-tester,
│   │                    orquestador (genérico)
│   │                  · estrategia/SaaS (4): hormozi-strategist, saas-strategist,
│   │                    pain-discovery, billing-engineer
│   │                  · pipeline n8n (3): n8n-architect → n8n-builder → n8n-reviewer
│   │                    (el reviewer tiene VETO; ver "Construcción de Workflows n8n")
│   │                  · prompting (2): langchain-prompt-designer (system prompts de
│   │                    agentes LangChain), prompt-reviewer (checklist pre-deploy)
│   └── skills/        64 skills de Claude Code (slash commands), por familia:
│                      · UI/UX y diseño (13): ui-ux-pro-max, ui-styling, design,
│                        design-system, brand, brandkit, banner-design, slides,
│                        emil-design-eng, taste-skill, minimalist-skill,
│                        redesign-skill, soft-skill
│                      · animación GSAP (7): gsap-core, gsap-timeline,
│                        gsap-scrolltrigger, gsap-plugins, gsap-react,
│                        gsap-performance, gsap-utils
│                      · marketing y CRO (14): copywriting, customer-research,
│                        product-marketing-context, marketing-psychology,
│                        launch-strategy, social-content, email-sequence,
│                        pricing-strategy, page-cro, onboarding-cro,
│                        signup-flow-cro, paywall-upgrade-cro, meta-pixel-capi,
│                        output-skill
│                      · seguridad (12): owasp-security, supabase-pentest
│                        (orquestador) + su suite: supabase-detect,
│                        supabase-audit-rls, supabase-audit-authenticated,
│                        supabase-audit-auth-config, supabase-audit-auth-signup,
│                        supabase-audit-functions, supabase-audit-buckets-public,
│                        supabase-evidence, supabase-report, supabase-help
│                      · chatbot / n8n / prompting (10): momentum-architect,
│                        momentum-prompt-gen, momentum-prompt-optimizer,
│                        momentum-n8n-builder, momentum-workflow-variants,
│                        n8n-workflow-audit, n8n-expression-validator,
│                        n8n-langchain-prompts-rules,
│                        n8n-postgres-prepared-statements,
│                        langchain-agent-prompt-design
│                      · infra y datos (6): chatbot-db-schema-supabase,
│                        chatbot-manychat-supabase-multicanal,
│                        vercel-domain-migration, onvo-setup,
│                        onvo-checkout-flow, onvo-troubleshooting
│                      · marca y legal (2): marca-momentum, blindaje-cr
├── .agent/
│   └── skills/        228 skills de proceso reusables:
│                      Originales (5): creador-de-skills (meta-skill),
│                      evaluar-icp, definir-avatar, descubrir-dolor, construir-oferta.
│                      Tier 1 — Bot/N8N/WhatsApp core (5, capturadas 2026-05-21):
│                      n8n-workflow-build-script, n8n-code-node-debug-pattern,
│                      whatsapp-image-delivery-ycloud, n8n-pipeline-rapido-vs-pesado,
│                      bot-llm-marker-expand-pattern.
│                      Tier 2 — Integración full-stack (5, capturadas 2026-05-21):
│                      ycloud-webhook-to-supabase, supabase-realtime-broadcast-pattern,
│                      bot-handoff-system-end-to-end, inbox-message-bubble-render,
│                      sales-framework-spsp-whatsapp.
│                      Tier 3 — Nicho específico (5, capturadas 2026-05-21):
│                      supabase-edge-function-secret-auth,
│                      n8n-properties-search-tool-pattern,
│                      crm-inbox-conv-list-filters-strip,
│                      n8n-langchain-agent-postgres-memory,
│                      bot-anti-loop-detector.
│                      Tier 4 — Outbound + Contactos + Admin (3, capturadas 2026-05-29):
│                      outbound-delivery-server-action, crm-contact-detail-tabs,
│                      crm-admin-panel-master-gated.
│                      Tier 5 — Meta-decisión + Operations (2, capturadas 2026-05-30):
│                      mesa-arquitectonica-multiagente (panel multi-agente
│                      + jueces adversariales para decisiones arquitectónicas
│                      grandes; incluye template.js parametrizable) +
│                      n8n-workflow-versioning (política formal de versionado
│                      de workflows N8N: snapshots, tags, rollback procedure).
│                      Tier 6 — N8N 1.121 gotchas (4, capturadas 2026-06-01,
│                      del fix loop de bot-c-v1): n8n-task-runner-no-crypto
│                      (UUID v4 + hash djb2 manuales cuando el sandbox restringe
│                      crypto global) + n8n-trace-id-postgres-overwrite (Postgres
│                      nodes pisan campos custom del item; usar $('NodeName')
│                      directo) + n8n-merge-combineall-trap (combineAll =
│                      cross-product que muere con input vacío; default a
│                      'append') + n8n-information-extractor-schema-mode
│                      (fromJson espera ejemplo, NO schema literal; usar
│                      'manual' + inputSchema para schemas dinámicos).
│                      Tier 7 — Flujo de salida del bot (1 nueva + 2
│                      extensiones, capturadas 2026-06-12 del pulido de
│                      bot-c-v1): bot-multibubble-output-flow (flujo
│                      Formateador→Parser→Split Out→Expand para responder
│                      en burbujas; wrapper output del Basic LLM Chain, el
│                      límite de burbujas lo pone el parser no el prompt, no
│                      aplastar \n con /\s+/g) + extensiones a
│                      bot-handoff-system-end-to-end (reactivar bot limpia
│                      bot_paused_until, no solo handler) y a
│                      n8n-workflow-build-script (deploy vía API PUT +
│                      verificación por hash SHA-256 contra el N8N vivo).
│                      Tier 8 — Arquitectura de datos (1, capturada 2026-06-14
│                      de la Misión 6 de crm-v2): fuente-unica-derivar-de-hijos
│                      (cuando dos vistas muestran "lo mismo" leyendo columnas
│                      distintas y divergen: elegir UNA fuente de verdad y
│                      DERIVAR el dato en la otra vista desde las filas hijas —
│                      repuntar writes + patch realtime + fallback; sin trigger,
│                      sin backfill, sin doble-columna sincronizada).
│                      Tier 9 — Seguridad DB (1, capturada 2026-06-15 de la
│                      Misión 8 de crm-v2): habilitar-rls-tabla-expuesta
│                      (prender RLS en una tabla viva sin romper el backend:
│                      auditar TODOS los consumidores y su ROL DB —¿service_role
│                      bypassa?—, calcar las policies de una tabla hermana, usar
│                      los helpers SECURITY DEFINER existentes, verificar
│                      adversarialmente, recién ahí aplicar; enable+policies
│                      juntos o queda deny-all silencioso).
│                      Tier 10 — Infra SaaS producción (1, capturada 2026-06-15
│                      de la Misión 9 de crm-v2): setup-correo-auth-saas
│                      (poner un SaaS en prod: subdominio Vercel + Resend
│                      verificado sin pisar el correo existente —usa subdominio
│                      send.— + Supabase Auth SMTP + Site URL/NEXT_PUBLIC_SITE_URL
│                      + flujos reset/invite-only/invitación-fija-contraseña +
│                      plantillas de correo branded; checklist e2e).
│                      Tier 11 — Patrones de CRM web (3 nuevas + 1 update,
│                      capturadas 2026-06-22 de M5-M8 de crm-v2):
│                      umbral-compartido-cron-cliente (un mismo umbral en un
│                      cron SQL y un filtro cliente TS: helper puro + constante
│                      nombrada + cross-reference + verificación contra la DB
│                      viva, para que notificación y filtro nunca diverjan) +
│                      inicio-dia-timezone-fija ("hoy"/corte de día anclado a
│                      una TZ fija con aritmética de offset, NO setHours del
│                      runtime —bug clásico server-UTC vs negocio-local—) +
│                      intencion-ui-persistir-sessionstorage (persistir una
│                      intención que la DB no distingue —marcar no-leído— en
│                      sessionStorage + guard en el auto-read + re-armado en
│                      mount, para que sobreviva F5/back-nav). Update a
│                      setup-correo-auth-saas: links de correo con token_hash
│                      + verifyOtp en /auth/confirm, NO PKCE code (rompe
│                      cross-device; fix del reset de Pietro).
│                      Tier 12 — Roles/permisos + UI (2, capturadas 2026-07-08
│                      del onboarding de Givi en crm-v2):
│                      rls-write-bloqueada-por-policy-desalineada (un rol
│                      no-privilegiado no puede GUARDAR y no aparece error, pero
│                      a owner/admin sí; causa: WITH CHECK divergido del USING
│                      tras mover una fuente de verdad entre tablas + triggers
│                      SECURITY INVOKER que propagan el 42501 a otra tabla;
│                      incluye el método de reproducir bajo el rol real
│                      —set local role + jwt.claims + rollback— y verificar
│                      positivo Y negativo) + dialogo-confirmacion-no-nativo
│                      (nunca window.confirm/alert/prompt; usar/armar un
│                      <ConfirmDialog> del design system con variantes
│                      default/warning/destructive; regla del founder).
│                      Tier 13 — Inbox estilo WhatsApp + método (4 nuevas + 1
│                      extensión, capturadas 2026-07-16 de la sesión de
│                      adjuntos/reacciones/citas del CRM):
│                      bsp-media-expira-archivar-propio (⭐ cross-project: el
│                      CDN del BSP BORRA la media a los 7 días —medido: 7.0d
│                      HTTP 206 / 7.1d 404—; se perdieron 54 archivos para
│                      siempre antes de detectarlo. Archivar a Storage propio
│                      al recibir, en background, degradando si falla; el
│                      filtro del rescate NO es direction='inbound' sino DÓNDE
│                      APUNTA la URL —el echo de coexistencia muere igual) +
│                      webhook-contar-event-types-antes-de-arreglar ("solo el
│                      lead hace las cosas" es FALSO: las reacciones llegan por
│                      3 event_type distintos; el mismo error se cometió 3
│                      veces en una sesión. `group by event_type` ANTES de
│                      tocar el webhook; el `default` que hace JSON.stringify
│                      envenena la memoria del bot) +
│                      probar-migracion-contra-base-viva-con-rollback (BEGIN +
│                      migración + assertions de invariantes + controles
│                      negativos + ROLLBACK; verificar después que prod quedó
│                      intacta. Da números medidos, no estimados) +
│                      verificar-visual-midiendo-contraste (medir el ratio WCAG
│                      real en el browser componiendo el velo sobre el fondo:
│                      el instinto de "aclarar el velo" daba 3.2:1, oscurecerlo
│                      6.42:1). Extensión a
│                      rls-write-bloqueada-por-policy-desalineada: causa 4 —
│                      la policy de SELECT y la de WRITE de la MISMA tabla
│                      mirando fuentes de verdad distintas (el rol VE y hace
│                      clic, no pasa nada, sin error).
│                      Tier 14 — SaaS/Scraping patterns (3, capturadas 2026-06-11,
│                      de Hookly): async-job-pattern (UI→job→worker→polling+refund
│                      créditos), apify-integration-pattern (fetch directo,
│                      normalización -1/null, ScraperError tipado),
│                      debugging-silent-errors (console.error estructurado,
│                      reproducir antes de instrumentar, error codes).
│                      Tier 15 — Auth/UX/Deploy SaaS (5, capturadas 2026-06-18, de Mi Menudo):
│                      auth-supabase-google-nativo (email/clave + Google nativo GIS que
│                      muestra tu dominio + fix 'Database error saving new user'),
│                      prototipo-ui-a-datos-reales (conectar un prototipo mock a Supabase
│                      sin reescribir la UI; perfil real + derivados en vivo),
│                      embudo-activacion-saas (diseñar el camino del usuario:
│                      confianza→completar→usar→pagar + tarjeta de activación),
│                      deploy-seguro-vercel-preview-prod (preview→prod sin romper),
│                      ingesta-email-cloudflare-worker (forwarding → Worker → Edge
│                      Function, idempotente, por usuario, nunca botar).
│                      Tier 16 — Finanzas + Auth/Onboarding SaaS (7, capturadas
│                      2026-06-18/20 de Mi Menudo): dinero-multimoneda-app-financiera
│                      (precisión decimal + moneda nativa por cuenta + saldo en vivo;
│                      evita "plata fantasma") + tipo-de-cambio-real-bccr-hacienda
│                      (FX real CR vía BCCR/Hacienda JSON sin API key, endpoint propio
│                      + caché + fallback; nunca hardcodear el tipo de cambio) +
│                      supabase-google-login-movil-vs-desktop (login Google+Supabase
│                      en SPA: GIS/signInWithIdToken en desktop vs OAuth redirect en
│                      móvil —la sesión no se establecía en el cel y rebotaba al login) +
│                      gmail-forwarding-auto-confirm (auto-confirmar el reenvío de Gmail
│                      server-side; el usuario no toca el link de confirmación) +
│                      onboarding-estado-server-side (estado de onboarding desde señales
│                      reales del server, NO localStorage por-dispositivo —reaparecía como
│                      cuenta nueva en otro device) + ui-distintiva-no-ai-default (no caer
│                      en el "default genérico de IA" al crear/rediseñar landing o UI;
│                      distintivo y de alta calidad desde la v1) + reskin-marca-coherente
│                      (migrar un template heredado a una marca propia coherente: auditar
│                      la capa de tokens + cazar overrides de --accent en runtime + barrer
│                      colores hardcodeados; landing == app).
│                      Tier 17 — WhatsApp proactivo a staff (1, capturada 2026-08-05
│                      de crm-v2): whatsapp-proactivo-a-staff (avisar por WhatsApp a
│                      un agente/staff cuando pasa un evento en la DB —caso canónico:
│                      handoff— vía plantilla Meta aprobada: colgarse de la fila
│                      `notifications` que ya hace el fan-out + trigger pg_net que lee
│                      secretos de Vault → Edge Function que resuelve teléfono + número
│                      del negocio + datos del lead y manda la plantilla YCloud, con
│                      tabla de log/anti-spam y degradación total. Gotchas no-obvios:
│                      proactivo fuera de la ventana de 24h EXIGE plantilla aprobada;
│                      la plantilla no puede empezar/terminar en variable; las
│                      "variables con nombre" de YCloud son posicionales por debajo;
│                      hardcodear lo que es igual para todos los tenants; botón URL
│                      dinámico = base fija + sufijo `<slug>/inbox?conv=<id>`; revocar
│                      EXECUTE del trigger SECURITY DEFINER a anon; guardado del perfil
│                      por server action —el update client-side falla silencioso—).
│                      Tier 18 — Catálogo multifuncional (1, capturada 2026-08-05
│                      de crm-v2): catalogo-multifuncional-por-preset (sección donde
│                      cada negocio carga LO QUE VENDE —propiedades, servicios,
│                      productos— con UNA base que se adapta a cualquier rubro por
│                      configuración y que el bot consume. Enfoque híbrido: tabla base
│                      `catalog_items` (columnas compartidas + `attributes` jsonb) +
│                      "preset" por vertical sobre el sistema de módulos existente
│                      (`module_definitions`: config_schema=ficha de atributos,
│                      extractor_schema, tool_config.mode, prompt_fragment, ui_slots).
│                      Plomería una vez, rubro nuevo = preset nuevo sin código. Dos
│                      modos de bot: `search` (rubro grande → tool con fallback
│                      multi-pass, cap 5) vs `inline` (rubro chico → lista completa
│                      inyectada en el prompt, `list_all`). UI con form dinámico
│                      derivado de la ficha (cero forms por rubro) + fotos a Storage
│                      por agencia + server action con gate de rol. Gotchas: jsonb
│                      `->>` es TEXTO —filtrar numéricos en memoria—; el camino de
│                      lectura debe servir al owner REAL no solo master (presets
│                      scope=global + agency_modules is_member_of); `agency_id` lo pone
│                      el flow nunca el LLM; confirmar enums/uniques del schema antes;
│                      solo `available`+`is_published`+no borrado se muestra al lead).
│                      **Apéndice 2026-10-13:** un TERCER camino para rubros sin tope
│                      (productos): búsqueda en Postgres con RPC (tsvector `spanish` +
│                      `unaccent` IMMUTABLE + trigramas, niveles todas → alguna →
│                      parecido → categoría sola, cada relajación avisada al modelo),
│                      el RESUMEN en el prompt en vez de la lista, una herramienta por
│                      módulo enrutada por nombre, panel paginado en el servidor y las
│                      4 fallas que solo mostró el motor real.
│                      **Apéndice 2026-11-14:** el inventario exportado del
│                      sistema de la tienda (2.577 filas sin categoría ni marca):
│                      no cargar la cantidad del día —un 0 esconde el producto—
│                      ni pedidos con nombre de cliente; sin precio, prohibir
│                      `precio_max`; las categorías las ponés vos y la búsqueda
│                      las LEE, así que cada palabra tiene que valer para todos
│                      sus productos («Pañales de adulto y bebé» traía adultos
│                      a quien pedía bebé); el resumen muestra solo 25 y una
│                      categoría visible pero equivocada repite el cruce, así
│                      que para un producto se busca solo con texto; y se mide
│                      leyendo los argumentos en `metadata.herramientas`.
│                      Tier 19 — Método de trabajo (3, capturadas 2026-08-11 de la
│                      sesión de etiquetas + drill-down del CRM):
│                      verificar-base-del-pr-antes-de-mergear (⭐ cross-project:
│                      `mergeable: MERGEABLE` responde "¿se puede mergear?", NO
│                      "¿a dónde?" — dos PRs figuraban MERGED pero su
│                      `baseRefName` era otra rama y el código NUNCA llegó a
│                      producción; casi se repite el mismo día porque GitHub solo
│                      reapunta un PR apilado si la rama base se BORRA. Incluye
│                      cómo auditar PRs viejos mergeados fuera de main y cómo
│                      rescatarlos) + drill-down-numero-a-lista (hacer clickeable
│                      un número del dashboard: enlazar a la lista que ya existe
│                      en vez de construir un modal; comparar las DEFINICIONES de
│                      las dos pantallas antes de enlazar —si "sin atender" y "sin
│                      asignar" cuentan distinto, ese número NO se enlaza—; una
│                      fuente única que construye Y lee la URL; y verificar el
│                      ROUND-TRIP completo exigiendo número === filas, no que se
│                      armó un string) + worktree-para-no-pisar-el-checkout
│                      (trabajar cuando el founder está en el mismo repo: un
│                      `git checkout` suyo movió HEAD a mitad de una feature y
│                      otro commit quedó HUÉRFANO; incluye el gotcha de que un
│                      worktree FUERA del repo da ~96 errores fantasma de tsc con
│                      idéntica versión de paquetes → va DENTRO para heredar el
│                      node_modules, y el reflog como red de seguridad).
│                      Tier 20 — La escritura que no avisa (2 nuevas + 2
│                      extensiones, capturadas 2026-08-13 de las acciones en
│                      lote del CRM): detectar-escritura-filtrada-rls
│                      (⭐ cross-project: bajo RLS un `update` que NO matchea el
│                      USING **no devuelve error** — afecta 0 filas y responde
│                      éxito, así que `if (error)` nunca entra y la UI optimista
│                      queda mintiendo. La única detección es pedir `.select()` y
│                      CONTAR filas. Incluye dónde NO sirve: cuando el write
│                      vuelve la fila invisible para quien la hizo —reasignar a
│                      otro— el RETURNING viene vacío aunque haya funcionado, y
│                      eso va por server action. 3 incidentes del proyecto salen
│                      de este mismo modo de fallo) + acciones-en-lote-seguras
│                      (selección múltiple + acciones masivas sin los 3 desastres
│                      típicos: actuar sobre filas que el usuario ya no ve —se
│                      resuelve DERIVANDO la selección como intersección con lo
│                      visible, garantía estructural y no un efecto que compite
│                      con el clic—; decir "50" cuando cambiaron 40 —reportar
│                      `appliedIds` de la base + los motivos, y tratar "ya
│                      estaban así" como ÉXITO—; y ser más permisivo que la app
│                      de a una fila —si escribís con admin client el gate propio
│                      es la ÚNICA barrera: tenant del contexto nunca del
│                      navegador, destino validado, tope por lote—).
│                      **Extensiones:** probar-migracion-contra-base-viva-con-rollback
│                      suma el **bloque que SIEMPRE aborta** (`DO` que termina en
│                      `raise exception`, con el reporte dentro del mensaje del
│                      error): no existe camino en que la escritura persista, y
│                      como la DDL es transaccional permite aplicar la policy
│                      NUEVA adentro y medir antes/después en el mismo bloque —
│                      reemplaza al paso de "confirmar que el rollback funciona".
│                      Y rls-write-bloqueada-por-policy-desalineada suma la
│                      **causa 5** (policies de TABLAS DISTINTAS que expresan el
│                      MISMO permiso y divergen: el agente VE el lead y PUEDE
│                      etiquetarlo pero NO cambiarle el estado) + el aviso
│                      **3d: leé la policy VIVA, no la migración** — se reportó
│                      un bug inexistente por leer un `.sql` que una migración
│                      posterior ya había arreglado.
│                      Tier 21 — Reportar lo que no se puede reconstruir (1,
│                      capturada 2026-08-13 de la sección de reportes del CRM):
│                      reporte-in-app-con-snapshot-efimero (⭐ cross-project:
│                      poner "reportar un bug" DENTRO del producto cuando lo que
│                      hay que reportar es EFÍMERO — un playground, un preview,
│                      una vista derivada que tu base no guarda. La pregunta que
│                      decide todo el diseño es una sola: *"¿el servidor puede ir
│                      a buscar después lo que el usuario vio?"*. Si no puede, el
│                      **snapshot viaja con el reporte en el instante del clic**
│                      —jsonb, no FK: no hay a qué apuntar— y de ahí sale todo lo
│                      demás. Lo no-obvio: la evidencia la manda el CLIENTE y no
│                      hay alternativa, así que la línea que importa es cuál campo
│                      viene del navegador y cuál del contexto autenticado —un
│                      transcript inventado solo ensucia el reporte de quien lo
│                      inventó, un `agency_id` del navegador escribe en la cuenta
│                      de otro—; una burbuja rota se DESCARTA pero lo que ni
│                      siquiera es un array SÍ falla (front roto, conviene
│                      enterarse); al recortar por tamaño se tira lo VIEJO porque
│                      el final es donde está la evidencia; la selección se
│                      congela DESMONTANDO el modal al cerrar, no con un efecto
│                      que sincronice —el linter de React rechaza eso y tiene
│                      razón—; nombre y correo del que reportó se COPIAN o darlo
│                      de baja vuelve el reporte anónimo; e INSERT y UPDATE van
│                      como policies SEPARADAS porque no expresan el mismo
│                      permiso —reportar es de todos, gestionar es del dueño del
│                      panel—. Incluye el chequeo que ni tsc ni el build ven: si
│                      el join con la tabla del tenant viene vacío bajo RLS,
│                      TODA la bandeja dice "Negocio eliminado").
│                      Tier 22 — El número que dirige la plata (1, capturada
│                      2026-08-13 rediseñando "Por campaña" del CRM):
│                      porcentaje-necesita-minimo-muestra (⭐ cross-project:
│                      una tasa —conversión, cierre, apertura, rating, error—
│                      que ORDENA una lista necesita un mínimo de muestra. Caso
│                      real: un anuncio con **1 lead y 1 cierre daba 100%** y
│                      encabezaba la tabla, en verde, por encima del que trajo
│                      **89 con 3 cierres (3%)** — en la pantalla donde el
│                      cliente decide en qué anuncio pone el presupuesto. El
│                      fondo es de razonamiento, no de diseño: una tasa es una
│                      ESTIMACIÓN y su incertidumbre depende del denominador
│                      (con n=1, el intervalo de "100%" va de ~2% a 100%), así
│                      que ordenar por el valor puntual sin mirar n pone el
│                      ruido arriba SIEMPRE. Lo no-obvio del arreglo: (1)
│                      SEGMENTAR y no filtrar —esconder las filas de poca
│                      muestra hace que el cliente crea que su anuncio nuevo no
│                      se está midiendo—, con los insuficientes abajo ordenados
│                      por VOLUMEN; (2) apagar el color y la barra, que es la
│                      mitad del daño porque el color se lee ANTES que el
│                      número; (3) escalar la barra solo con los significativos
│                      o el ruido aplasta a los datos reales; (4) el CSV
│                      necesita su columna `datosSuficientes` porque en Excel lo
│                      primero que hacen es reordenar por el %. Incluye el
│                      control negativo que hace que el test discrimine
│                      —"ordenar solo por tasa lo pondría primero"— y por qué
│                      se eligió el umbral duro sobre el lower-bound de Wilson
│                      o el suavizado bayesiano: en un dashboard de CLIENTE el
│                      orden tiene que poder explicarse en una línea).
│                      Tier 23 — Lo que no encoge, desborda (1, capturada
│                      2026-08-14 del arreglo responsive completo del CRM):
│                      auditar-responsive-midiendo (⭐ cross-project: el
│                      desborde horizontal en celular casi nunca es "algo es
│                      muy ancho" — es algo que **se niega a encogerse**, y en
│                      CSS eso tiene tres formas, TODAS invisibles para tsc,
│                      el linter y el build: (1) un track de grid `1fr` es
│                      `minmax(auto, 1fr)` y ese `auto` es un PISO —el olor
│                      delator es que la rama de desktop ya usa `minmax(0,1fr)`
│                      porque alguien ya se peleó con esto, y la de mobile
│                      quedó en `1fr`—; (2) `flex-1` sin `min-w-0`, y peor con
│                      un control de formulario adentro porque su ancho
│                      intrínseco (~180px) pasa a ser piso duro —medido: el
│                      composer del chat pedía 398px en una caja de 375—; (3)
│                      texto sin corte, que muerde en los campos que caen a un
│                      email cuando falta el nombre. Más la cuarta: restar
│                      alturas a mano (`calc(100dvh - 49px)`) ignora los
│                      banners condicionales —el de impersonación se enciende
│                      JUSTO en el caso de todos los días—; se reemplaza por
│                      un shell que define el alto y pantallas que piden
│                      `h-full`, avisando que eso mueve el scroll del `body` a
│                      `main`. Trae el script de auditoría con las dos piezas
│                      no obvias (ignorar lo que vive dentro de un scroller
│                      horizontal INTENCIONAL, y reportar solo el ancestro más
│                      alto), el control negativo que prueba que la medición
│                      discrimina, los blancos táctiles por NIVELES (44 suelto
│                      / 36 denso / 24 piso duro de WCAG 2.5.8) con el truco
│                      del `<label>` que agranda el área sin agrandar lo que se
│                      ve —y reenvía el clic con el `shiftKey` intacto—, y la
│                      regla de NO inflar lo que WCAG exime por estar dentro de
│                      una frase: un reporte en cero puede ser peor producto.
│                      Incluye el bug que no es de tamaño sino de EXISTENCIA
│                      —una acción colgada de `group-hover` no existe en una
│                      pantalla sin hover— y los 4 gotchas que hacen MENTIR al
│                      reporte: medir sobre el esqueleto de carga, el bucle que
│                      no espera el cambio de ruta —delator: el mismo número de
│                      caracteres en rutas distintas—, un panel que no compone
│                      frames congela las animaciones y una geometría de modal
│                      parece rota, y el ROL de la sesión decidiendo qué podés
│                      ver —con `agent` el composer roto ni se renderiza—).
│                      Tier 24 — Ejecución y marca (7, capturadas 2026-08-22 del
│                      sistema de contenido Content OS; ninguna es de contenido
│                      en sí, todas son método transferible a cualquier proyecto):
│                      tarjeta-de-hoy-una-sola-cosa (⭐ cuando el proyecto tiene
│                      TODA la estrategia lista y CERO output: el bloqueo no es
│                      falta de plan, es que abrir el proyecto exige DECIDIR.
│                      Se reduce a `HOY.md` —una tarjeta ejecutable sin abrir
│                      otro archivo ni elegir nada— + `COLA.md`, triggers de
│                      rotación en lenguaje natural, umbral de reposición y un
│                      GATE numérico de salida —N unidades publicadas— porque
│                      el riesgo #1 es que "mejorar el sistema" reemplace a
│                      producir) + perfil-de-operador-del-founder (⭐ el
│                      `CLAUDE.md` documenta QUÉ se construye y nadie documenta
│                      CÓMO responderle al humano que dirige; la corrección de
│                      estilo o de ritmo que el founder hace DOS veces es una
│                      regla que falta en un archivo, y mientras viva en el chat
│                      se re-aprende cada sesión. Se llena por observación con
│                      citas textuales, no por entrevista; incluye plantilla de
│                      6 secciones y la separación dura entre lo operativo —va
│                      al repo— y lo personal/clínico —vive fuera—) +
│                      matar-el-olor-a-ia (catálogo de tells del texto generado
│                      y cómo borrarlos SIN mover el claim: paralelismo negativo
│                      "no es X, sino Y" con tolerancia cero, frases plantilla,
│                      vocabulario de modelo, ritmo parejo, simetría de tres,
│                      puntuación de máquina —crítico en mensajes de bot, ahí no
│                      es estilo sino producto—. Si falta un dato real se marca
│                      [PENDIENTE], nunca se inventa) +
│                      destripar-video-de-competencia (pipeline para que Claude
│                      VEA un video y no
│                      solo lo lea: scraper de API → `videoUrl` del CDN +
│                      transcript → `destripar-video.sh` extrae frames con
│                      ffmpeg → Claude los lee con Read y escribe el teardown
│                      separando OBSERVADO de INFERIDO. Analizar por caption da
│                      conclusiones falsas con mucha confianza: la lectura de
│                      texto decía "reels de 15-30s", la medición real dio ~83s.
│                      Las URLs del CDN caducan en horas ⇒ bajar en la misma
│                      sesión del scrape; <$0.10 por teardown) +
│                      archivar-en-vez-de-borrar (la maquinaria sobrante cobra
│                      renta: cada pieza que existe es una opción que hay que
│                      descartar antes de trabajar. No se poda porque la
│                      pregunta "¿esto sirve?" es irrefutable —habla del futuro—;
│                      se desbloquea cambiándola por "¿se usó en 4 semanas?" y
│                      archivando con `git mv` espejando rutas. Archivar vuelve
│                      REVERSIBLE una decisión irreversible, y las reversibles se
│                      toman rápido: 17→11 skills y 6→4 agentes en una sesión sin
│                      una sola discusión. El `archive/README.md` con "cuándo
│                      reactivar" es lo que separa un archivo de un cementerio;
│                      el paso que siempre se olvida es actualizar las TABLAS DE
│                      RUTEO —un orquestador que enruta a un agente archivado
│                      falla en silencio) + filtro-de-esencia-de-marca (gate de
│                      4 preguntas antes de publicar cualquier cosa de cara al
│                      público; la que más piezas mata es "¿lo podría haber
│                      publicado cualquier competidor?" —prueba de foso—. No
│                      prohíbe las tendencias, prohíbe las tendencias SIN
│                      traducir; lo descartado se anota con su condición de
│                      reevaluación o la discusión se reabre cada mes) +
│                      arrancar-angosto-antes-de-ensanchar (separar el PARAGUAS
│                      —todo lo que se vende, amplio, es el ROI— de la CUÑA
│                      visible —UNA sola cosa que se muestra una y otra vez—.
│                      El error es hacer la cuña tan ancha como el paraguas
│                      "para no perder clientes", y el resultado es el opuesto:
│                      nadie puede terminar "ah, vos sos el de ___". La cuña es
│                      la PUERTA, no el catálogo: angosto para entrar, ancho para
│                      facturar. El instinto de variar llega mucho antes de que
│                      el mercado se sature —ese cansancio interno es la trampa—;
│                      se repite con muchos ángulos sobre UN sistema-bandera y se
│                      ensancha por señal escrita, no por aburrimiento).
│                      Tier 25 — Lo que parece config y no lo es (4 nuevas + 2
│                      extensiones, capturadas 2026-08-17/18 de las sesiones de
│                      Roberto a producción y del flujo del handoff):
│                      config-por-tenant-no-literal-en-el-flujo (⭐ cross-project:
│                      en multi-tenant, la lógica de UN rubro cableada en el
│                      flujo COMPARTIDO. El MISMO modo de fallo apareció dos
│                      veces en dos días: el nodo Router tenía el clasificador de
│                      un cliente escrito a mano —los prompts de router que cada
│                      cliente tenía cargados NUNCA se ejecutaron, y una alarma
│                      médica la venía atendiendo el bot en vez de escalar—, y un
│                      nodo inyectaba, haciéndose pasar por el mensaje del lead,
│                      "pedile la zona o el código de la propiedad" a los leads
│                      de un fisioterapeuta. Lo no-obvio: (1) no hay error, log
│                      ni test que lo agarre —funciona perfecto para el cliente
│                      cuyo literal quedó cableado—; (2) el guard NO es un flag
│                      (`usar_router_propio:true` dice "quiero", no "funciona"):
│                      se verifica que lo cargado declare el CONTRATO del
│                      consumidor, porque un cliente tenía bajo la llave `router`
│                      un filtro pre-bot con otro schema y sin guard quedaba MUDO
│                      en producción; (3) un valor FUERA del contrato no degrada
│                      —el Switch descarta el ítem y el bot no contesta; el
│                      BACKUP solo dispara si el campo NO EXISTE—; (4) el default
│                      va en el flujo con nombre de default y los que dependían
│                      del texto viejo lo conservan por override cargado ANTES
│                      del deploy; (5) el control que NO discrimina se reporta
│                      igual) + probar-camino-produccion-sin-efectos-externos
│                      (⭐ cross-project: probar el camino REAL de producción
│                      cortando en el último centímetro, justo antes del nodo que
│                      sale al mundo. Un flag EN EL DATO —`__eval_synthetic`— no
│                      en el entorno: una env var apaga el envío para TODOS,
│                      incluido el lead que escriba en ese momento. Trae la
│                      matriz mínima de 4 —caso nuevo · el camino de TODOS ·
│                      no-regresión de un cliente VIVO · idempotencia—, y los dos
│                      rastros a limpiar: las filas sintéticas y la memoria
│                      conversacional del agente, que si volvés a probar por el
│                      mismo hilo los recuerda) +
│                      webhook-fanout-sin-reconciliacion (el proveedor entrega el
│                      MISMO evento a dos endpoints independientes —uno persiste,
│                      otro reacciona— y si una entrega falla NADIE reconcilia:
│                      el bot contestó una foto que en la base no existe. Dos
│                      suscriptores al mismo evento no son redundancia, son dos
│                      formas independientes de perderse el evento. Arreglo:
│                      INSERT idempotente por la llave natural del proveedor
│                      colgado EN PARALELO —en serie convierte la red de
│                      seguridad en un punto de falla nuevo— con la unicidad
│                      garantizada por constraint, nunca por select-previo. Y el
│                      hueco se documenta: si el evento perdido es el PRIMER
│                      mensaje de un lead nuevo, el rescate no lo salva) +
│                      enforcement-con-hook-no-con-regla (una regla escrita
│                      depende de que alguien se acuerde; un hook no. La regla
│                      "nunca push directo a main" estaba escrita desde el
│                      2026-05-29 y el 2026-07-15 un commit directo deployó a
│                      producción sin preview. Trae el filtro de 3 preguntas para
│                      decidir si algo merece hook, las 3 propiedades del hook
│                      que sobrevive —explica en vez de solo bloquear, escape
│                      explícito con nombre propio en vez de `--no-verify`,
│                      y conoce sus falsos positivos: un merge en main NO es un
│                      commit directo— y el gotcha que lo anula: `.git/hooks/` NO
│                      se versiona, así que sin `git config core.hooksPath
│                      .githooks` el hook existe en el repo, se lee, da confianza
│                      y NO corre. El hook real viaja en `.githooks/pre-commit`
│                      de este template).
│                      **Extensiones:** verificar-funcionamiento-end-to-end suma
│                      **"el nodo corrió" ≠ "el nodo escribió"** (un INSERT
│                      reportaba `success` sin escribir: nombre de enum mal
│                      escrito + `onError: continueRegularOutput` —que es lo
│                      CORRECTO en producción— convirtiendo el error en un ítem
│                      silencioso; el manejo de errores que necesitás en prod es
│                      justo el que esconde el bug en la prueba). Y
│                      whatsapp-proactivo-a-staff suma dos: el endpoint
│                      **`?wabaId=` de YCloud IGNORA el filtro** (devuelve las
│                      plantillas de toda la cuenta → creés que tu cliente ya
│                      tiene la plantilla, es de otro, y el aviso muere con
│                      `ycloud_403`) y los **parámetros fantasma** (se mandaba
│                      `send_lead_message` en el payload y la función nunca lo
│                      lee: antes de confiar en un flag, buscá su LECTOR).
│                      Sin tier (capturadas en el camino, faltaban del índice):
│                      verificar-funcionamiento-end-to-end (⭐ el estándar de
│                      prueba del proyecto: "compila"/"corrió"/"respondió
│                      200"/"se ve bien" NO son "funciona"; fuente de verdad por
│                      capa + Definition of Done de 3 preguntas) ·
│                      onboarding-cliente-crm (alta de un cliente externo de
│                      punta a punta, con gotchas numerados desde #-2) ·
│                      conexion-whatsapp-ycloud-supabase-n8n (montar la conexión
│                      WhatsApp en un proyecto/cliente nuevo) ·
│                      jsonb-config-save-no-pisar-campos-ajenos (un "Guardar" de
│                      una config jsonb que borra los campos de otros writers) ·
│                      realtime-canal-muere-en-silencio (el canal se cae y la UI
│                      queda vieja hasta F5) · desktop-notifications-from-realtime
│                      (notificaciones del SO enganchadas a un realtime
│                      por-usuario) · refrescar-vista-server-tras-mutacion-cliente
│                      ("hago algo y tengo que refrescar para verlo") ·
│                      popover-portal-no-absolute (popovers SIEMPRE con portal,
│                      NUNCA `absolute` — el mismo bug 3+ veces) ·
│                      toaster-montado-por-scope (toasts que no aparecen y no dan
│                      error: falta el `<Toaster>` en ese scope) ·
│                      nota-de-voz-real-whatsapp (nota de voz con la ondita, no
│                      adjunto) · bot-whatsapp-unsupported-fallback (recuperar
│                      los mensajes `unsupported` del clic de anuncio cableando
│                      el fallback del Switch — 3 leads reales quedaron sin
│                      respuesta).
│                      Tier 26 — Sitio + catálogo + CMS para cliente PYME
│                      (8, capturadas 2026-08-22 de un proyecto de 4 meses:
│                      web pública + catálogo + panel + chatbot, Next.js 15 +
│                      Supabase + Vercel). Es la vertical que faltaba: hasta
│                      acá el template era casi todo n8n/WhatsApp/CRM.
│                      · auditar-datos-antes-de-programar-features (⭐ el más
│                        transferible: antes de convertir el feedback de una
│                        llamada en un plan, CONTÁ las filas de producción.
│                        Caso medido: 3 quejas que sonaban distintas eran un
│                        solo agujero —81/83 sin precio, 0/83 con descripción,
│                        0 variantes—, así que media lista pedida NO se veía
│                        aunque se programara. La Fase 1 pasó a ser importar
│                        datos, no UI. Incluye el SQL del censo, el mapa
│                        queja→causa con `archivo:línea`, y por qué el seed
│                        local nunca sirve para esto).
│                      · catalogo-desde-pdf-del-cliente (el catálogo del
│                        cliente vive en 4 PDF de Canva: Canva exporta el texto
│                        letra por letra —"C Ó D I G OC M - 2 0"— así que las
│                        regex no matchean nunca y hace falta pdfjs; y agrupar
│                        filas redondeando la Y a una rejilla INVIERTE precios
│                        —pasó, Queen/King— hay que agrupar por proximidad con
│                        tolerancia. Importador que NO escribe en la base
│                        —produce CSV para Excel + JSON + informe de cruce— y
│                        cargador aparte, idempotente, con los nuevos en
│                        visible=false y sin pisar precios ya publicados.
│                        Trae `lib-catalogo-pdf.mjs` reusable tal cual).
│                      · fotos-de-pdf-con-revision-humana (extraer imágenes con
│                        pdfjs+sharp, filtrar por geometría + dispersión +
│                        NITIDEZ —medida: degradado ~0.1, borrosa ~0.14, foto
│                        usable 1.4–7.0— y NUNCA subir automático: los
│                        catálogos del propio cliente traían stock y un render
│                        de IA con marca de agua, que pasó todos los filtros
│                        por ser nítido. Hoja de revisión HTML para que el
│                        cliente marque cuáles son suyas. Gotcha caro:
│                        preguntar con `has()` en page.objs/commonObjs devuelve
│                        false para objetos que se están resolviendo y perdió
│                        un catálogo entero, en silencio).
│                      · chatbot-web-tools-sobre-datos-vivos (asistente EN LA
│                        WEB —no WhatsApp, no n8n— con Vercel AI SDK + OpenAI:
│                        el catálogo NO va en el prompt, va en herramientas, y
│                        por eso los precios son exactos y el costo no crece
│                        con el catálogo. Sin RAG ni embeddings. Los 3 bugs
│                        reales de producción: el modelo INVENTA el slug —el
│                        fix es que la tool se defienda con fallback por nombre
│                        y desambiguación devuelta como datos, no instruir el
│                        prompt—, expone slugs al usuario, y escribe los montos
│                        en formato gringo. Más: 503 + fallback a WhatsApp sin
│                        API key para poder desplegar antes de que el cliente
│                        apruebe el gasto, columna `fuente` para trazar el
│                        lead, y stream de texto plano en vez de useChat para
│                        no atarse a la versión del SDK).
│                      · supabase-free-se-pausa-y-tumba-el-sitio (el plan
│                        gratis se pausa por INACTIVIDAD: sitio 500 y builds
│                        con `fetch failed`. Se cae por no usarse, o sea justo
│                        en pilotos y demos. Diagnóstico en 30s por API
│                        —status INACTIVE— antes de leer un solo log de Next,
│                        restore ~4 min sin pérdida de datos, y keep-alive con
│                        cron de Vercel. Gotchas: los crons se identifican por
│                        PATH —dos con la misma ruta es UNO— y solo corren en
│                        producción). **Apéndice 2026-10-13:** Vercel también
│                        apaga todo —402 `DEPLOYMENT_DISABLED`, dominio propio
│                        incluido— si el cobro de Pro falla, y «Reactivar» no
│                        paga la factura: leer `billing.status` por API,
│                        chequeo externo de `/login` y rescate a mano de lo
│                        que quedó fuera de la ventana del cron.
│                      · completitud-de-contenido-en-el-panel (que el cliente
│                        no técnico SÍ termine de llenar 230 fichas: completitud
│                        como función pura, badge que dice QUÉ falta, filtro de
│                        incompletos, drawer con "Guardar y siguiente" y lote
│                        solo-sobre-vacíos. Regla de oro: la IA redacta prosa
│                        —descripción, como borrador que el humano aprueba— y
│                        el HUMANO pone los hechos —maderas, plazos—, porque
│                        una IA que "deduce" el material publica una mentira
│                        comercial firmada por el cliente).
│                      · panel-en-subdominio-por-middleware (admin.cliente.com
│                        sirve /panel en la raíz vía rewrite, el dominio público
│                        redirige, y la sesión de Supabase se refresca en el
│                        mismo middleware — una sola app, un deploy, tipos
│                        compartidos. Gotcha que aparece sí o sí: en el host de
│                        admin TODO se reescribe a /panel/*, así que apagar un
│                        widget del sitio público con usePathname no alcanza,
│                        hay que mirar el HOST — el dueño veía el chatbot de
│                        atención al cliente dentro de su propio gestor).
│                      · reporte-de-estado-para-cliente-no-tecnico (los TRES
│                        documentos son distintos y mezclarlos cuesta la
│                        reunión: resumen del cliente —solo logros, HTML
│                        autocontenido que abre de un toque en WhatsApp—, hoja
│                        de revisión —decisiones como preguntas, para pantalla
│                        compartida— y reporte de estado —el completo, en el
│                        repo—. Con plantilla HTML parametrizable, mobile-first
│                        y con modo oscuro. Gotcha: antes de pedir un insumo,
│                        verificá que sea del cliente — se le pidieron "las
│                        reseñas de Google" dos reportes seguidos siendo que
│                        son públicas y tomarlas era trabajo nuestro).
│                      Tier 27 — Lo que se quedó en el espejo (8 + 3 apéndices,
│                      capturadas 2026-07-06/08/10 en FreshAdFlow, subidas
│                      2026-08-22): son las skills que FreshAdFlow numeró como
│                      sus Tiers 9/10/11, se commitearon en la rama
│                      `feat/skills-seguridad-saas` de su espejo privado y
│                      NUNCA llegaron al madre — mientras tanto el madre reusó
│                      los números 9/10/11 para otras cosas, así que entran
│                      renumeradas. **Seguridad free→pago:**
│                      watermark-en-display-plan-gating (nunca servir el master
│                      limpio a un free; un overlay CSS es decoración, no
│                      seguridad) + anti-abuso-costo-ia-saas (defensa en
│                      profundidad para un SaaS con motor de IA: email-verify,
│                      blocklist de desechables, tope por IP/día y tope global
│                      de costo, todo env-tunable y fail-open).
│                      **Crecimiento/ops + pagos:**
│                      generar-creativos-de-anuncios-con-ia (incluye la regla
│                      de coherencia de marca: producto simple → anuncio
│                      simple) + probar-pasarela-de-pago-en-prod (validar pagos
│                      E2E con productos de $1 cuando el sandbox está caído) +
│                      feedback-con-recompensa-en-creditos (otorgamiento
│                      manual, para controlar costo y evitar gaming) +
│                      pagina-de-cuenta-billing-saas (tarjeta de estado +
│                      período de gracia + historial de ledger) +
│                      handoff-dossier-a-otro-proyecto (empaquetar un proyecto
│                      para otro agente). **Iteración sobre lo generado:**
│                      anexar-creativos-a-pack-existente ("generar más" y
│                      "variar UNO" sobre el mismo job: claim atómico
│                      done→running + bump de count, offset de path, finally
│                      siempre a done, reserva/refund; el enabler es guardar el
│                      prompt por ítem). Más 3 apéndices append-only sobre
│                      skills que ya estaban: debugging-silent-errors (leer los
│                      logs de prod con el MCP de Vercel ANTES de hipotetizar —
│                      la firma decía "rate limit", el log decía
│                      `billing_hard_limit_reached`), deploy-seguro-vercel-
│                      preview-prod (las env vars se snapshotean en el build →
│                      redeploy; y verificar que estén en la PLATAFORMA, no
│                      solo en el `.env`) y onvo-troubleshooting (sandbox
│                      caído, monto mínimo ~$0.50, período de gracia).
│                      Tier 28 — Lo que el motor no dijo (12, capturadas
│                      2026-08-22 de la auditoría completa de FreshAdFlow —
│                      aprendizajes de julio que nunca se habían capturado):
│                      ⭐ causa-raiz-mala-calidad-ia-esta-en-el-input (el
│                      hallazgo madre: cuando un producto de IA saca output
│                      malo con usuarios reales, la causa raíz casi nunca es el
│                      motor — es un input malo que el producto aceptó sin
│                      avisar. Las 2 primeras usuarias generaron TODO en modo
│                      "Producto" —el default preseleccionado— vendiendo una
│                      masajes y la otra un e-book; el motor, obligado a
│                      "mantener el producto exactamente igual", inventó un
│                      tarro de crema y un libro pegado. Trae el orden de
│                      sospecha de 5 pasos y el plan de 3 capas: UI primero,
│                      guards después, techo del modelo se anota) +
│                      ⭐ probar-motor-ia-fuera-de-la-app (correr el módulo de
│                      recetas REAL —no una copia— desde un script standalone
│                      con `node --experimental-strip-types` + file URL: A/B
│                      sobre datos reales de usuarios por ~$0.50, sin auth, sin
│                      créditos y sin ensuciar la base) +
│                      selector-que-obliga-eleccion-consciente (cero
│                      preselección + tarjeta con descripción y ejemplos en el
│                      idioma del usuario + jerga interna fuera —"Concepto"
│                      pasó a "Digital"—, y el detalle que ahorra un día: el
│                      `null` de "todavía no eligió" vive en el estado LOCAL de
│                      la pantalla, nunca asciende al tipo del dominio) +
│                      gate-0-validar-motor-antes-de-construir (harness aislado
│                      cero-dependencias con criterios de PASS escritos ANTES;
│                      12 imágenes y $0.76 decidieron endpoint, costo por
│                      unidad, latencia —y con ella que el job asíncrono era
│                      requisito, no opción— y descartaron un subsistema
│                      entero) + ⭐⭐ motor-de-recetas-de-prompts-para-imagen
│                      (el moat: prompt compuesto por bloques, rotación con
│                      paso COPRIMO para que no salgan gemelas —el bug era
│                      `angles[i % 5]` con count=9, aritmética, no modelo—,
│                      `coreRules` con las 7 reglas que sobrevivieron a
│                      producción, y "poco texto ≠ texto vago") +
│                      migraciones-postgres-directo-con-guard-de-proyecto (la
│                      Management API da 403 en `security definer`/`create
│                      policy`; y con el MCP apuntando a OTRA base, el guard
│                      del ref en el aplicador es el requisito, no la paranoia)
│                      + creditos-por-imagen-reserva-y-refund (cobrar por la
│                      unidad que CUESTA, ledger append-only, refund por unidad
│                      fallida, y el founder exento por SALDO y no por código)
│                      + limites-del-motor-de-imagen (los 3 techos: la
│                      moderación la dispara la FOTO y no el prompt · las
│                      imágenes-referencia NO transfieren estilo en `edits` —el
│                      logo sí porque es un objeto a colocar, la estética no—,
│                      solución real = vision-to-text · y el residuo del modelo
│                      se anota, no se pelea) +
│                      galeria-rapida-thumbnails-url-estable (el polling que
│                      re-firma signed URLs recarga TODAS las imágenes en cada
│                      tick; la cura es una URL estable por id, no optimizar el
│                      polling) + respaldo-total-espejo-privado-repo-de-repos
│                      (cuando el repo del deploy excluye `memory/`, ese cerebro
│                      queda en un solo disco: espejo privado con rama
│                      `respaldo-full-<fecha>`, y el trade-off de los `.env` en
│                      texto plano decidido explícito, con git-crypt como
│                      alternativa) + git-footguns-de-sesion (los 4 que borran
│                      o pisan trabajo sin dar error: untrackear un dir con
│                      ediciones sin commitear, dos sesiones sobre la misma
│                      rama con `git add -A`, el Credential Manager
│                      multicuenta, y el paso que falla sin frenar a los
│                      siguientes: el `git worktree add` murió por rutas
│                      largas y el `git commit` corrió en el checkout con
│                      trabajo ajeno. En la terminal de Claude Code `set -e`
│                      no frena; el arreglo es commitear con la plomería de
│                      git sin tocar el checkout. Sumado 2026-09-10) +
│                      verificar-ui-detras-de-auth-en-local (quitar la ruta de
│                      `PROTECTED_PREFIXES` en local y REVERTIR — el revert es
│                      parte del cambio; Google GIS no corre en un preview de
│                      Vercel).
│                      Tier 29 — La cosecha del CRM de Josué (13, capturadas entre
│                      2026-07-15 y 2026-08-05, todas construidas y EN VIVO en un
│                      CRM de asesor de inversiones): prospai-webhook-crm (LinkedIn
│                      → CRM: los 16 eventos, el payload de prueba con placeholders
│                      literales que hace fallar el test, webhook no editable →
│                      crear-antes-de-borrar, guardar crudo antes de validar) +
│                      fathom-transcripciones-al-crm (el body CRUDO antes de parsear
│                      —re-serializar rompe la firma y parece que el proveedor firma
│                      mal—; el webhook-id ES la clave de idempotencia; 200 a casi
│                      todo porque reintentar lo que fallás VOS duplica; TRES estados
│                      y no dos, porque un secreto de webhook solo se prueba
│                      RECIBIENDO uno; preguntá por el HECHO (`is_won`) y no por el
│                      NOMBRE, que el cliente lo renombra; 🔴 ON DELETE CASCADE en la
│                      tabla de eventos = el botón de "quitar" borra el historial
│                      entero; y el grande: EL CÓDIGO QUE YA EXISTE PUEDE SER UNA
│                      FICCIÓN —ese webhook tenía CINCO invenciones y nadie lo notó
│                      porque nunca corrió) + manychat-instagram-al-crm (IG → CRM SIN
│                      la API de ManyChat —esa es pull y cuesta; se usa "Solicitud
│                      externa", push, Pro estándar—; el disparador "Nuevo contacto"
│                      YA es una-vez-por-persona y mata el reflejo del tag; el secret
│                      se INVENTA y va idéntico en Vercel + ManyChat, y una env nueva
│                      NO aplica sin redeploy; el reflejo a matar: el receptor YA
│                      existía y estaba desplegado —grep + curl (401=vivo) antes de
│                      reconstruir) + meta-ads-conexion-oficial (Standard Access
│                      ALCANZA para multi-negocio —probado contra la API— pero un
│                      tercero NO puede autorizar tu app, así que NO hay OAuth: el
│                      cliente comparte su cuenta y tu token la lee; la cuenta se
│                      FIJA —un token ve VARIAS y podés mostrarle a un cliente el
│                      gasto de un tercero—; el gasto viene en la MONEDA y la ZONA de
│                      la cuenta y ninguna falla ruidosamente; debug_token TE DICE
│                      cuándo vence; y el hoyo que hay que NOMBRAR: el gasto no trae
│                      los leads, y un "Leads: 0" al lado de la inversión le echa la
│                      culpa a las campañas de un agujero propio) +
│                      agendamiento-google-calendar (Calendly propio sobre Google
│                      Calendar: lo que lo mata en silencio es dejar la app en
│                      "Testing" —el refresh token se vence a los 7 días y la agenda
│                      muere un martes cualquiera—; el cartel de "app no verificada"
│                      se dispara por los scopes de CADA REQUEST y no del proyecto;
│                      el token NO depende del dominio; sin conectar NO se ofrece ni
│                      un horario, porque una tabla vacía de citas se lee como "todo
│                      libre"; freeBusy con error TIRA, nunca devuelve [];
│                      **apéndice 2026-10-27**: segundo caso, la agenda propia
│                      multi-negocio del CRM —leer eventos y no freeBusy para no
│                      contar dos veces las citas propias, conexión por persona,
│                      sin leer = ocupado todo el rango, trigger + cola + id de
│                      evento fijo, invitar sin duplicar el .ics—;
│                      **apéndice 2026-11-10**: los otros calendarios de la
│                      misma cuenta —`calendarlist.readonly` opcional, elegir
│                      con los propios marcados, un elegido que falla deja
│                      ocupado sin marcar rota la conexión, y el gotcha de
│                      `export type` en un archivo `'use server'`, y el id fijo
│                      del evento que puede estar ocupado por la copia de una
│                      invitación ajena: solo sirve con `organizer.self`—) +
│                      key-de-ia-en-configuracion (la API key del proveedor se pega
│                      en Configuración y vive CIFRADA en la base, no en el .env:
│                      destraba la espera de la cuenta del cliente y deja el
│                      multi-negocio servido; el modelo NO se hardcodea, se le
│                      pregunta a /v1/models; la puerta `tieneSustancia()` corta
│                      ANTES de llamar, porque un modelo sin material no dice "no sé",
│                      inventa; y el gotcha que casi la mata: el texto más largo del
│                      registro era el TEMPLATE DEL PROPIO CLIENTE) +
│                      rol-aislado-cartera-rls (rol que ve SOLO su cartera; el bug a
│                      cazar es la "cola abierta" que expone carteras privadas —hay
│                      que excluirlas del SELECT Y del UPDATE—) +
│                      valor-derivado-pendiente-config (comisión/valor calculado de
│                      una tabla editable: SIN fallback —si falta la config el hecho
│                      entra igual y el valor queda `pendiente_config` + alerta, se
│                      congela al configurar; nunca inventar el número) +
│                      programar-envios-cron-vercel (⚠️ el gotcha decide la feature:
│                      HOBBY corre el cron 1×/día y NO a la hora exacta → en este
│                      proyecto la feature se QUITÓ en vez de mentirle al cliente) +
│                      datos-reales-vs-seed-demo (cuando el prototipo empieza a
│                      recibir datos reales: BORRAR los agregados sembrados en vez de
│                      ignorarlos, cazar los fallbacks hardcodeados tipo `?? 47`,
│                      blindar db:seed para que no borre el trabajo del cliente) +
│                      demo-con-datos-falsos (capturada después de casi dejar a dos
│                      prospectos REALES marcados como que habían comprado $38.500 y
│                      $62.000: las filas de demo son inventadas y rotuladas con
│                      prefijo visible, NUNCA registros del cliente; el deshacer se
│                      escribe ANTES del cambio; email y teléfono van en NULL, porque
│                      un `@ejemplo.test` es un rebote duro contra el dominio del
│                      cliente y la reputación de envío NO se arregla con un script) +
│                      verificar-frontend-sin-ver (⭐ pedirle el CSS al server y listar
│                      qué clases generó Tailwind DE VERDAD —sin sesión ni captura—:
│                      el JIT se atrasa con clases y arbitrarios NUEVOS y deja el CSS
│                      congelado con clases zombi; `min-width:auto` de flexbox le gana
│                      a tu `w-80` y hace que las dimensiones las decida el TEXTO;
│                      `toLocaleTimeString` rompe la hidratación por un espacio
│                      invisible que cambia según la versión de ICU. Nació de 3 rondas
│                      de "no me convence" con el diseño bien) +
│                      construir-landings-cliente (3 landings de conversión sobre el
│                      material real del cliente: blueprint, autoridad por landing,
│                      audio-testimonios, subdominios en Cloudflare DNS-only).
│                      Tier 30 — Entregar sin que el sistema muera con vos (9,
│                      capturadas 2026-08-22 de la cosecha del CRM de Josué; son los
│                      aprendizajes de agosto que nunca se habían escrito):
│                      ⭐ subir-archivos-grandes-sin-pasar-por-el-servidor (Vercel
│                      CORTA el cuerpo de todo request a 4.5 MB, límite duro de
│                      plataforma en Hobby Y Pro, aplicado en el edge ANTES de tu
│                      función: por eso `bodySizeLimit` de next.config no salva nada y
│                      tu validación de tamaño NUNCA corre —el usuario no ve tu
│                      mensaje porque el código no arranca—; el flujo correcto son 3
│                      pasos desde el primer commit: el server FIRMA (createSigned
│                      UploadUrl, gate intacto, ruta decidida por el server), el
│                      navegador sube DIRECTO al storage, y recién ahí se registra el
│                      metadato; en local NO se reproduce, así que todo "ya funciona"
│                      probado con pnpm dev es falso) + ⭐ soft-delete-bloqueado-por-rls
│                      (la papelera que no borra: poner `deleted_at` desde la sesión
│                      VIOLA la RLS hasta para el admin y aun con `with check (true)`,
│                      porque al borrar la fila deja de satisfacer la policy de SELECT
│                      —la estás haciendo desaparecer para vos mismo—; el fix es
│                      service role gateado por requireAdmin, que es como ya funciona
│                      el "restaurar"; se confirma impersonando contra la base con RLS
│                      on/off, JAMÁS por la UI, que refresca optimista y miente; y
│                      arreglá la FUNCIÓN, no el botón: el mismo bug tenía dos puertas
│                      reportadas como bugs distintos) +
│                      ⭐ manual-de-ayuda-dentro-del-producto (el manual VIVE
│                      en el producto —ruta /ayuda— y su
│                      contenido se LEE de las pantallas reales, no de memoria: un
│                      manual que miente es peor que ninguno porque el usuario deja de
│                      confiar al primer error; contenido como DATO tipado en
│                      lib/help/content/*, la UI solo dibuja, con un bloque `botones`
│                      que es lo que la gente busca parada frente a la pantalla; uno
│                      solo para todos los roles —filtrar por rol duplica el
│                      mantenimiento y rompe la llamada telefónica en la que el admin
│                      le explica a su asistente—; el enlace NO pasa por el gate del
│                      nav, porque el rol con menos permisos es el que más lo
│                      necesita, y en mobile va un "?" o el manual no existe donde se
│                      abre. 19 pantallas → 24 artículos; el inventario destapó un bug
│                      real) + ⭐ trabajar-en-la-cuenta-del-cliente (su GitHub, su
│                      Vercel: Windows guarda UNA credencial por host y actualizarla
│                      en otro proyecto te saca del repo del cliente con un
│                      "Repository not found" que suena a que te lo quitaron; una
│                      regla global `insteadOf` reescribe TODA URL SSH a HTTPS y por
│                      eso el remoto en `git@github.com:` no sirve —la forma
│                      `ssh://git@github.com/` con BARRA la esquiva sin borrar la
│                      regla—; y Vercel Hobby NO soporta colaboración: los deploys de
│                      git se BLOQUEAN si el autor del commit no es el dueño de la
│                      cuenta, así que `git push` NO deploya y el fallo es MUDO —un
│                      commit quedó BLOCKED y nadie se dio cuenta—; se deploya por API
│                      con gitSource y el script VERIFICA el dominio; el uso comercial
│                      en Hobby está fuera de términos: se le dice al cliente y decide
│                      él) + probar-todas-las-ramas-no-solo-la-feliz (`frío` VA CON
│                      TILDE: un CHECK de Postgres vs un literal sin tilde hacía que
│                      los leads C y D reventaran con 500 en producción y se PERDIERAN
│                      los datos de la persona, mientras A y B guardaban bien —y la
│                      primera prueba, hecha con el perfil de capital alto, dio
│                      verde—; una prueba verde sobre una rama es evidencia sobre esa
│                      rama y nada más: una prueba POR rama, verificada contra la
│                      base, y los valores permitidos como tipo literal para que los
│                      agarre el compilador. Segunda mitad: NO probar endpoints con
│                      acentos usando curl desde la consola de Windows —rompe el UTF-8
│                      antes de salir a la red y parece un bug de codificación de la
│                      app— usar Node con Buffer.from(json,"utf8")) +
│                      ⭐ reporte-de-traspaso-del-proyecto (un repo NO es un traspaso:
│                      el código dice QUÉ hace el sistema, no de quién es cada cuenta,
│                      por qué está así, ni qué falta y de quién depende; 13 secciones
│                      probadas en un CRM real, con la #8 —accesos: dueño, quién paga,
│                      qué vence— como la que salva el proyecto; los pendientes se
│                      PARTEN por dueño (bloqueados por el CLIENTE / técnicos /
│                      comerciales) o los 20 se leen como deuda tuya; cero secretos,
│                      solo nombres de variables y dónde viven; y escribirlo ENCUENTRA
│                      bugs, porque documentar obliga a mirar) +
│                      importacion-con-lote-deshacible (`import_batch_id`: deshacer
│                      por `created_at` se lleva por delante lo que entró por el
│                      formulario y los webhooks en la misma ventana; un uuid por
│                      corrida —el MISMO para todas las tandas— hace el lote
│                      nombrable: "Ver solo estos" es la mitad más usada, el deshacer
│                      va a PAPELERA, gateado a admin e idempotente, y las filas
│                      viejas quedan SIN lote a propósito porque inventarles uno sería
│                      fabricar un hecho) + dominio-que-envia-pero-no-recibe (enviar y
│                      recibir son DOS sistemas: SPF/DKIM habilitan enviar, pero sin
│                      MX el dominio NO recibe y cada respuesta a un boletín REBOTA
│                      —el correo con más intención de compra del mes es justo el que
│                      se pierde, y el proveedor no avisa porque su tablero está
│                      verde—; se verifica en 30 segundos con nslookup -type=MX; se
│                      presentan TRES opciones —reenvío gratis / casilla real /
│                      bandeja en el sistema— y la tercera es DEV que se cotiza
│                      aparte, no soporte; y se dice que los rebotes ya ocurridos no
│                      se recuperan) + boton-llamar-softphone-vs-telefono (`tel:` en
│                      una Mac se lo queda FaceTime; los softphones tipo Zoiper
│                      registran `callto:`, que FaceTime no toca → cae directo sin que
│                      el cliente configure nada; `tel:` se queda solo para mobile y
│                      la decisión se toma DESPUÉS de montar, o hay desajuste de
│                      hidratación; si aparece Skype, `sip:`; y decir que un enlace
│                      abre el marcador y NO registra la llamada: eso es integración
│                      telefónica y se cotiza).
│                      Tier 31 — Cosechar en paralelo (1, capturada 2026-08-22
│                      de la propia madrugada de 4 cosechas simultáneas):
│                      cosechas-en-paralelo-sin-pisarse (⭐ cross-project:
│                      correr N sesiones a la vez sobre el mismo repo hace que
│                      todas reclamen el MISMO número de tier —pasó: tres PRs
│                      pidiendo el 24— y que el conteo declarado quede mal en
│                      todas, porque cada una calculó "lo que había + lo mío" y
│                      lo que había cambió debajo. Ninguna sesión se equivocó:
│                      el defecto es del índice, que asume UN escritor. Lo peor
│                      no es el conflicto ruidoso sino el que git resuelve solo
│                      —dos bloques en puntos distintos hacen auto-merge y el
│                      número de arriba queda mintiendo—. Y esta skill se
│                      PERDIÓ exactamente así: su primer commit se pushó a una
│                      rama cuyo PR ya se había mergeado un minuto antes —rama
│                      verde, PR MERGED, archivo ausente de main—; se detectó
│                      al verificar contra el disco después del merge. Las 3
│                      reglas: el número se reclama en el PR (gana quien lo
│                      abrió primero) no en el archivo; el conteo se DERIVA con
│                      `ls | wc -l` después de cada merge, nunca de memoria; y
│                      el índice se VERIFICA contra el disco por grep —chequeo
│                      que además atrapa un nombre partido en dos líneas por el
│                      ancho de columna, que deja de resolver—. Al resolver: en
│                      un índice acumulativo la resolución correcta es `ours +
│                      theirs` con el contador recalculado, nunca elegir un
│                      lado —eso borra el trabajo del otro y el archivo sigue
│                      siendo válido, así que nadie se entera—.
│                      Más: un push exitoso a una rama NO es un cambio
│                      entregado —confirmar con `git merge-base --is-ancestor
│                      <commit> origin/main`).
│                      Tier 32 — El silencio que nadie reporta (2, capturadas 2026-08-24
│                      activando el bot nocturno de un cliente):
│                      config-que-deja-el-sistema-mudo (⭐ cross-project: un guard escrito
│                      para el caso feliz vuelve IMPOSIBLE una configuración que la UI sí
│                      deja guardar, y el resultado no es un error sino el SILENCIO
│                      permanente. Caso medido: `fromMin < toMin` hacía que un turno de
│                      18:00 a 05:00 —justo lo que el cliente necesitaba— nunca pudiera
│                      estar adentro: el bot contestaba "fuera de horario" las 24 h y se
│                      pausaba ~23, todos los días, sin una sola línea roja. Nunca es uno
│                      solo: el MISMO nodo tenía `days: []` —que el panel documenta como
│                      "sin restricción de día"— produciendo la misma mudez por otra
│                      puerta. Trae la pregunta que los desenmascara (¿existe una config
│                      guardable que haga esta condición falsa PARA SIEMPRE?), la regla de
│                      fallar hacia el lado barato —en un bot el modo caro es el silencio,
│                      en cobros o permisos es el opuesto—, por qué la UI tiene que
│                      EXPLICAR el caso raro y no solo permitirlo —"de 18:00 a 05:00" se
│                      lee al revés y el negocio marca el día equivocado—, y cómo probar
│                      el motor REAL con el reloj inyectado más el control negativo sin el
│                      cual el verde es falso) + distinguir-detenido-a-proposito-de-roto
│                      (⭐ cross-project: un estado que significa "en vuelo" pero que
│                      también se usa para "se detuvo a propósito" NO es un estado, es una
│                      ausencia de información —y con esa ausencia no se decide nada. El
│                      founder iba a sacar la extracción del flujo de n8n porque el 26 %
│                      de los turnos quedaba colgado; al medirlos de a uno, 237 de 264
│                      eran conversaciones en manos humanas, 183 con handoff, 87 con pausa
│                      y solo 7 sin explicación —y la rama de error del extractor NUNCA
│                      se había disparado. El bot se detenía BIEN y nadie lo anotaba: una
│                      decisión de arquitectura cara estaba por tomarse sobre un número
│                      que no medía lo que parecía. Causa única: la traza se crea ANTES de
│                      los portones, y `Chatbot Activado?` tenía la rama false COLGANDO EN
│                      EL VACÍO —una rama muerta no figura como final en ningún listado—.
│                      Lo no-obvio: NO cerrar el registro en una rama PARALELA (lo
│                      cerrarías mientras el proceso trabaja, y desde ahí tus métricas
│                      mienten al revés); el valor nuevo necesita migración o el CHECK lo
│                      rechaza y —con el cierre en modo no-romper-el-flujo— el error queda
│                      INVISIBLE; guardar el MOTIVO y no solo el estado, porque el portón
│                      evaluaba 3 condiciones con AND; no pisar la metadata al cerrar; y
│                      marcar el backfill para que la fila de prueba tenga que venir SIN
│                      esa marca —si no, el backfill te "confirma" el nodo nuevo y no
│                      probaste nada—. El backfill solo donde el motivo es inequívoco:
│                      adivinárselo a un registro viejo es fabricar un dato).
│                      Tier 33 — El cajón de sastre que le habla al cliente (1 nueva +
│                      1 extensión, capturadas 2026-08-28 del bot que se disculpaba
│                      con quien le mandaba un corazón):
│                      clasificar-por-lista-no-por-fallback (⭐ cross-project: una
│                      rama fallback responde "todo lo que no reconocí", así que
│                      desde el momento en que produce SALIDA VISIBLE, cada tipo
│                      que no listaste —y cada tipo que el proveedor invente
│                      mañana— es un mensaje equivocado a un cliente real. Caso
│                      medido: un lead reaccionó con ❤️ y el bot le contestó "no
│                      pude abrir el mensaje"; preguntó "Esto es IA?", el bot dijo
│                      que era humano, volvió a pasar, y cerró con "No parece
│                      porque has caído dos veces en el mismo error". En el cajón
│                      había 72 eventos que NO merecían la disculpa (reaction 35,
│                      revoke 25, edit 12) contra 54 que sí —más de la mitad mal
│                      clasificado, dos meses y medio sin un error en ningún log,
│                      porque para los tipos que SÍ listaste funciona perfecto y
│                      el único detector es contar—. Peor: el evento `edit` TRAE
│                      el texto completo, o sea el bot tenía el mensaje en la mano
│                      y se disculpó por no poder abrirlo, tres veces al mismo
│                      prospecto. La pregunta que lo desenmascara: ¿esta rama le
│                      habla a alguien de afuera? Si sí, no puede definirse por
│                      exclusión. Trae: el SQL que parte los tipos en merece/no
│                      merece —y el segundo, el que verifica que la lista SE PUEDE
│                      cerrar, porque si hay eventos con el campo vacío cerrarla
│                      DESCARTA tráfico—; tres ramas y no dos (whitelist ·
│                      contenido recuperable se PROCESA · descarte con NOMBRE, que
│                      un NoOp sin nombre vuelve "no contestó a propósito"
│                      indistinguible de "está roto"); la tabla del lado barato de
│                      fallar —en un bot el modo caro es hablar de más, en cobros
│                      y permisos es callarse, misma decisión con el signo
│                      invertido—; y el paso que rompe todo si lo hacés ORDENADO:
│                      la whitelist va en el índice donde el fallback YA estaba
│                      cableado, o el off-by-one desconecta justo el caso que ese
│                      fallback rescataba y reintroduce el bug anterior en
│                      silencio. Más el test que miente: con el off-by-one el bot
│                      IGUAL responde —responde mal—, así que hay que verificar la
│                      RUTA de ejecución y no que hubo salida.
│                      **Extensión:** bot-whatsapp-unsupported-fallback —la skill
│                      que CAUSÓ este bug— suma el apéndice de que cablear una
│                      salida fallback muerta no rescata un caso, te SUSCRIBE a
│                      todos los valores desconocidos de ese campo, y qué hay que
│                      pagar en el mismo commit para que no vuelva.
│                      Tier 34 — El bot que se mudó de casa (2, capturadas
│                      2026-09-02 pasando a Leo (Level CR) de su workflow propio
│                      de n8n al CRM): portar-bot-n8n-propio-al-crm (⭐ mover el
│                      bot que un cliente YA tenía andando a la plataforma
│                      multi-tenant. Lo primero: los prompts NO se le piden al
│                      cliente, se sacan del JSON del workflow por API —salen
│                      exactos, medido: 50.310 chars el principal—. Y el paso
│                      que falló las TRES veces que se hizo (Roberto → `ROBERTO`,
│                      Jacó → `PRINCIPAL`, Level → `LEO_PRINCIPAL` ×22): el
│                      prompt del cliente emite el nombre de SU bot como destino
│                      y el CRM solo entiende 3 valores, con DOS formas distintas
│                      de morir —el guard lo descarta y rutea con el clasificador
│                      de Momentum (tu fisioterapeuta clasificando por "aceptó la
│                      DEMO"), o si forzás el paso el Switch descarta el turno y
│                      el bot queda MUDO, porque el BACKUP solo dispara cuando el
│                      campo NO EXISTE, no cuando trae basura—. El fix es un sed
│                      global y se PRUEBA neutralizando la palabra en los dos
│                      lados: el diff tiene que salir vacío. Más: el TIPO de cada
│                      router_field se lee EN el prompt y no se adivina —el de
│                      Level dice "entero de COLONES (no string)" y declararlo
│                      string lo hacía llegar entrecomillado—; las tools son
│                      nodos del grafo y NO viajan con el prompt; `bot_enabled`
│                      es COALESCE(...,true) así que una agency con settings
│                      vacío tiene el bot ARMADO desde que le conectás el número;
│                      el playground EXIGE bot_enabled=true, así que el orden
│                      seguro es cargar→prender→probar→apagar; y la verificación
│                      NO es que el bot conteste bien —eso solo prueba el
│                      principal— sino `router_source: tenant` en los datos de la
│                      ejecución) + workflow-n8n-activo-sin-recibir (⭐
│                      cross-project: un workflow ACTIVO puede no estar
│                      recibiendo nada, y no falla —no hay ejecución, no hay
│                      error, no hay log—. Medido: un bot 3 días mudo, en verde,
│                      porque su webhook escuchaba un path que ya no estaba
│                      registrado en el proveedor. "Activo" es una propiedad del
│                      workflow: dice que n8n lo ejecutaría SI le llegara algo,
│                      no que algo le llegue. Se detecta contando ejecuciones y
│                      mirando `mode` —"webhook" es que te hablaron, "trigger" es
│                      que te despertaste solo— y cruzando el path contra los
│                      endpoints del proveedor. Trae el hermano del bug:
│                      "success" ≠ "envió" —dos workflows en success todo el día
│                      con 0 mensajes despachados, porque `onError:
│                      continueRegularOutput`, que es lo CORRECTO en producción,
│                      convierte el error en un ítem silencioso—, el alcance por
│                      CUENTA de los webhooks de YCloud (agregar un número lo
│                      engancha solo a todos los consumidores que ya estaban), y
│                      el gotcha que te hace confirmar el bug equivocado: un
│                      `limit=200` fuera de rango devuelve 0 items en vez de un
│                      error).
│                      Tier 35 — Lo aceptado que todavía no está guardado (1,
│                      capturada 2026-09-07 del formulario de puesta en marcha de
│                      Di Garda): brecha-entre-aceptado-y-guardado (⭐
│                      cross-project: entre que el sistema ACEPTA el trabajo de
│                      alguien —los bytes ya están en el Storage, las teclas ya
│                      están en el estado— y que lo REGISTRA hay una ventana, y
│                      todo lo que muere ahí se pierde SIN UN SOLO ERROR: la
│                      subida devolvió 200, el guardado devolvió 200, no hay línea
│                      roja en ningún log. Medido: **21 archivos en el Storage, 11
│                      anotados en la base**; en el log de esa tanda, once tickets
│                      firmados, once subidas completas y UN solo guardado —tres
│                      minutos después, subidas de a una, nueve y nueve—. Lo no
│                      obvio: (1) la detección es CONTAR huérfanos con un left
│                      join entre el almacén y el índice, no leer logs; (2) el
│                      REINTENTO del usuario ensucia la evidencia —quien no ve su
│                      archivo lo vuelve a subir—, así que hay que separar la
│                      pérdida real comparando por HASH (eTag/MD5) y no por tamaño
│                      ni fecha: de los 10 huérfanos, 9 tenían gemelo idéntico y
│                      **1 era pérdida de verdad**, o sea que sin el hash le
│                      decías al cliente "perdimos 10"; (3) el arreglo es registrar
│                      cada pieza APENAS llega y escribir la colección con un
│                      updater sobre el estado vivo, nunca con un valor absoluto
│                      calculado antes del `await` —25 segundos de subidas con la
│                      lista vieja en la mano; el mismo patrón al QUITAR resucita
│                      elementos—; (4) el autoguardado con debounce tiene que
│                      GUARDAR cuando la pantalla se va (`visibilitychange` +
│                      `pagehide` + desmontaje) en vez de cancelar el timer,
│                      porque en móvil iOS CONGELA los timers al bloquear el
│                      teléfono; y (5) un guardado en vuelo por vez, o el que
│                      salió primero llega último y pisa lo nuevo con lo viejo.
│                      ⛔ **El gotcha que ahorra el arreglo equivocado: un botón
│                      de Guardar NO arregla esto** —lo perdido nunca llegó al
│                      estado que ese botón guardaría— y el guardado solo-manual
│                      es PEOR que el automático, porque pierde la sesión entera
│                      en vez de un segundo; el botón resuelve la CEGUERA (que
│                      "hay cambios sin guardar" se dibujaba igual que "no hay
│                      nada"), no la pérdida, y hacen falta los dos. Trae la
│                      reproducción determinística sin dependencias con su control
│                      negativo —si el código viejo no falla en tu prueba, el
│                      verde es falso—, y el aviso de no deducirle el nombre
│                      original a un huérfano: ese nombre vivía en el índice, que
│                      es justo lo que se perdió).
│                      Tier 36 — Una URL para tres canales (1, capturada
│                      2026-09-10 al construir la recepción directa con Meta en
│                      el CRM): webhook-meta-multicanal (⭐ cross-project: recibir
│                      WhatsApp Cloud API, Instagram y Messenger sin proveedor en
│                      el medio. Una app de Meta tiene UNA URL para los tres, con
│                      el mismo sobre, la misma firma y el mismo alta: traductores
│                      puros por sobre → eventos normalizados → un solo
│                      procesador. Lo no obvio, todo medido o casi pasado: el bot
│                      que antes tenía su propio webhook del proveedor queda SORDO
│                      (y si la conversación nace `bot`, nadie se entera); el id
│                      de usuario del proveedor es opaco y buscar por él al migrar
│                      duplica todos los contactos —la identidad es el teléfono—;
│                      3 de 7 clientes guardaban el número sin `+` y conectar por
│                      Meta los dejaba con dos líneas activas y sin poder enviar;
│                      la media de WhatsApp es un id cuyo link vence a los 5
│                      minutos y pide token; varios adjuntos bajo un solo `mid`;
│                      los ecos de tu propia app; borrado y edición que caían en
│                      el fallback como burbuja falsa —ya resuelto en el webhook
│                      viejo y perdido al portar, lo encontró la revisión y no las
│                      pruebas—; estados fuera de orden que exigen un UPDATE
│                      atómico; un CHECK que tiraba el valor nuevo en silencio;
│                      con los nombres de usuario de WhatsApp Meta puede no
│                      mandar el teléfono —solo el BSUID— y exigir `from`
│                      descarta esos mensajes en silencio; y 200 vs 500
│                      clasificando por SQLSTATE, porque siempre 200
│                      pierde mensajes y siempre 500 hace un bucle).
│                      Tier 37 — Las puertas de Meta que el panel no avisa (3
│                      nuevas + 1 apéndice, capturadas 2026-09-11 del camino
│                      completo del CRM hacia Meta, de la primera verificación
│                      a la revisión de la app):
│                      meta-tech-provider-de-cero-a-app-review (⭐ cross-project:
│                      que cada cliente conecte SU WhatsApp/IG/Messenger desde
│                      tu producto. Siete puertas en orden y CUATRO bloqueos que
│                      aparecen recién al conectar el primer número, cada uno
│                      escondido detrás del anterior: FedCM tirando el
│                      config_id, el callback async, "X no puede registrar
│                      clientes" —proveedor VERIFICADO pero NO REGISTRADO: falta
│                      el asistente "Independent Tech Provider"— y el #2655111:
│                      sin App Review aprobada no se conecta NINGÚN número, ni
│                      el propio. Lo falso que se creyó: que un BSP te ahorra la
│                      revisión. Trae el círculo "para aprobar hay que mandar un
│                      mensaje y para mandarlo hay que estar aprobado" y cómo lo
│                      rompe el número de prueba de Meta; la revisión pantalla
│                      por pantalla —limpiar permisos ajenos, un video por
│                      permiso, la llamada de prueba que crear la plantilla en
│                      WhatsApp Manager NO cuenta y sí el Graph API Explorer,
│                      textos en inglés, tratamiento de datos, cuenta de revisor
│                      que tiene que VER el botón—; y el costo de despublicar la
│                      app como diagnóstico: hasta 10 días de renovación) +
│                      fb-login-sdk-fedcm-y-callback (⭐ el SDK de Facebook adopta
│                      FedCM solo si Meta lo marca para tu app, y entonces
│                      resuelve `FB.login` como un OAuth común con
│                      `scope=openid`: tu config no llega y Meta dice que la app
│                      "necesita al menos un permiso compatible". Se ve en diez
│                      segundos en la URL de la ventana —`dialog_source=fedcm`—
│                      y se arregla con `fedCM: false`. Detrás venía la segunda:
│                      el SDK valida el callback con `{}.toString` y rechaza una
│                      función async, TypeScript no lo ve y el botón queda en
│                      "Conectando…". Ninguna de las dos existe en localhost) +
│                      whatsapp-coexistencia-embedded-signup (conectar el número
│                      que el negocio sigue usando en el celular y traer 6 meses
│                      de chats. Nunca registrar un número que está en la app;
│                      pedir la sincronización —una vez, 24 h— solo después de
│                      suscribir la WABA; importar por una RPC que prende una
│                      marca local a la transacción para que el pasado no
│                      dispare avisos, "no leídos" ni realtime; y NO llenar las
│                      columnas de la ventana de 24 h con mensajes viejos. Con
│                      los payloads literales de Meta, el SQL y los seis
│                      hallazgos de la revisión).
│                      **Apéndice:** webhook-meta-multicanal suma los cuatro
│                      campos de la coexistencia (`history`,
│                      `smb_app_state_sync`, `smb_message_echoes` —viene
│                      apagado en el panel— y `account_update`, que se anota y
│                      nunca desactiva).
│                      Tier 38 — Lo que el primer número real destapó (2 nuevas +
│                      extensiones, capturadas 2026-09-12 conectando por
│                      coexistencia el primer WhatsApp real del CRM, con la
│                      revisión de Meta aprobada en menos de un día):
│                      nombre-de-relleno-visible (⭐ cross-project: el texto que
│                      el sistema pone cuando NO sabe cómo se llama alguien
│                      —"Lead sin nombre"— se trataba como un nombre en diez
│                      lugares. En pantalla le ganaba al teléfono, que era lo
│                      único que identificaba a la persona; en una plantilla
│                      salía "Hola Lead," hacia el cliente; y la IA de los
│                      seguimientos lo recibía como el nombre del cliente. El
│                      fallback de siempre `display_name || full_name || phone`
│                      no lo arregla porque el relleno no es vacío. Trae las dos
│                      funciones —`nombreReal` para dirigirse a la persona,
│                      `nombreVisible` para mostrar, con el teléfono antes que
│                      el relleno—, cuándo usar cada una, el grep que encuentra
│                      los lugares y cómo completar el nombre cuando llega sin
│                      pisar uno cargado a mano) +
│                      estado-antes-que-mensaje (⭐ cross-project: un aviso del
│                      proveedor sobre algo —entregado, pagado, firmado— que
│                      llega antes que la cosa. El webhook buscaba el mensaje, no
│                      estaba y descartaba el aviso con un motivo prolijo; el
│                      mensaje quedaba "enviado" para siempre. Medido: 36 ms de
│                      diferencia, y la prueba en vivo del arreglo repitió la
│                      carrera al primer intento. Por qué no se pide reintento
│                      al proveedor, y el patrón: tabla de pendientes + función
│                      "aplicar o guardar" + trigger AFTER INSERT y AFTER UPDATE
│                      SOLO si cambia el id, candado `pg_advisory_xact_lock` por
│                      id en los dos lados —y por qué eso no hace deadlock salvo
│                      que el UPDATE reescriba el mismo id—, SECURITY DEFINER,
│                      limpieza a los 2 días y el control negativo de borrar el
│                      trigger dentro del bloque que aborta).
│                      **Extensiones:** whatsapp-coexistencia-embedded-signup
│                      suma `prueba-real.md` —el flujo de Meta pantalla por
│                      pantalla, el #3441003 genérico que era el QR sin
│                      escanear, la agenda que NO llega al conectar sino cuando
│                      cambia un contacto, el mensaje oficial de Meta que se
│                      importaba como contacto basura, el historial sin
│                      nombres, y probar en una cuenta nueva con el número
│                      vacío porque conectar en una cuenta viva apaga su línea—;
│                      meta-tech-provider-de-cero-a-app-review anota que la
│                      revisión se aprobó en menos de un día pese al aviso de 20
│                      y que publicar no pidió renovación; y
│                      webhook-meta-multicanal suma el despliegue de la función
│                      por CLI con `--use-api`.
│                      Tier 39 — El permiso que nadie revocó (1 nueva + 3
│                      extensiones, capturadas 2026-09-12 persiguiendo el
│                      "Lead sin nombre" fuera de las pantallas del CRM):
│                      revocar-execute-incluye-public (⭐⭐ cross-project: en
│                      Postgres toda función nace con EXECUTE para PUBLIC, así
│                      que `revoke execute … from anon, authenticated` NO la
│                      cierra —anon lo hereda— y la migración se lee prolija
│                      igual. Con tablas el mismo reflejo sí funciona, por eso
│                      engaña. Salió reemplazando una función que ponía el
│                      relleno en las notificaciones: era SECURITY DEFINER y
│                      devolvía nombre o teléfono de cualquier contacto por id,
│                      sin sesión; la de al lado tenía el revoke incompleto.
│                      Las dos se cerraron y el `curl` anónimo pasó a 401, pero
│                      casi nunca es una sola: la auditoría destapó 18 más —una
│                      devolvía todas las cuentas de clientes— y se cerraron el
│                      mismo día, 33 → 15 ejecutables por anon, sin romper el
│                      cron ni los seguimientos. Trae la query con
│                      `has_function_privilege` —que resuelve la herencia; leer
│                      los grants de las migraciones no—, cómo confirmarlo desde
│                      afuera SIN llamar a las que escriben, los llamadores
│                      REALES por rol con `pg_stat_statements` —el grep no ve
│                      n8n ni con qué rol corre—, la tabla de qué rompe —trigger
│                      y cron corren como postgres; la app con sesión es la que
│                      rompe—, los dos caminos para el panel que llama con
│                      sesión —cliente de servicio después del gate, o chequeo
│                      adentro— con el orden de deploy: app primero, migración
│                      después; y por qué los helpers de RLS NO se cierran).
│                      **Extensiones:** nombre-de-relleno-visible suma los
│                      cuatro lugares que el grep de `src` no ve —otro webhook
│                      que solo llenaba `display_name` (16 leads), el asistente
│                      de IA que le decía al modelo "El contacto se llama Lead
│                      sin nombre", funciones SQL con `coalesce` que solo saltan
│                      NULL y la Edge Function del aviso al equipo—, el helper
│                      SQL `nombre_real_lead` + `telefono_legible` verificado
│                      contra salidas de `prettyPhone`, por qué en el aviso va
│                      "Sin nombre" y no el teléfono, y por qué las notificaciones
│                      viejas no se reescriben; probar-migracion-contra-base-viva-
│                      con-rollback suma cómo reemplazar una función VIVA sin
│                      cambiar nada más —copiar de `pg_get_functiondef`, generar
│                      los `execute $mN$` desde el archivo y probar
│                      `replace(vieja) = nueva` textualmente, con la columna de
│                      "forma" que explicó 40 cambios inesperados—; y
│                      whatsapp-proactivo-a-staff corrige su propio consejo de
│                      revocar solo a anon/authenticated.
│                      Tier 40 — Lo que el bot no veía y el equipo no sabía (3,
│                      capturadas 2026-09-16 de lo construido el 2026-09-15
│                      llevando a código el feedback de un cliente de
│                      fisioterapia):
│                      bot-lee-pdf-del-cliente (⭐ cross-project: el paciente
│                      manda su resonancia en PDF y el bot contesta sin saber qué
│                      dice; al profesional le llega el archivo sin una línea de
│                      qué es. El PDF se RESUME una sola vez al llegar —como una
│                      foto se describe y un audio se transcribe— y el resumen
│                      queda como texto en el registro del turno y en la memoria.
│                      Chat Completions con una parte `file` y `file_data` en
│                      data URL —el link del proveedor vence a los 7 días y el
│                      propio está firmado—, `filename` que termine en `.pdf`,
│                      solo PDF porque eran 9 de 9 en 120 días, el MIME se mira
│                      ANTES de bajar, tope de 10 MB, 30 s por debajo de la
│                      espera del lote, y un resumen vacío NO es éxito. El texto
│                      al modelo PROHÍBE opinar y deja que la regla del negocio
│                      se aplique sobre el resumen; si la lectura falla, llegó y
│                      no se inventa, nunca "no pude abrirlo". Trae el generador
│                      de un estudio INVENTADO en Python puro —objetos y `xref`
│                      a mano— para probar contra la API real: 2,7 s y USD
│                      0,0004 por PDF. Gotchas: el TERCER lugar que enumera
│                      tipos —el filtro de textos guardados del lote— quedó sin
│                      tocar, y un PDF seguido de un texto llega como "no se pudo
│                      leer"; un assert de "no contiene 'no se pudo abrir'" falla
│                      con el código bien porque la instrucción que lo prohíbe
│                      usa esas palabras; y son datos de salud que van a un
│                      tercero: avisar antes, Ley 8968) +
│                      marca-del-pase-en-el-chat (⭐ cross-project: `handoff_*`
│                      en columnas guarda solo el ÚLTIMO pase. Tabla de eventos
│                      —handoff / taken / returned_to_bot— llenada por UN
│                      trigger en `conversations`: pase cuando cambia
│                      `handoff_at`, tomar y devolver solo con `auth.uid()`
│                      —apagar el bot en masa no llena cientos de chats—,
│                      lectura calcada de la de mensajes y escritura revocada;
│                      respaldo solo del último pase con su hora real (70, 8 con
│                      resumen). En la UI, una función pura corre el marcador
│                      DESPUÉS de las burbujas del bot dentro de 2 minutos,
│                      porque la despedida se escribe después del `handoff_at`.
│                      Y el segundo pase fallaba mudo: devolver al bot dejaba
│                      `pending` y el guard contra la doble escalada daba 0
│                      filas —el cliente leía "dame un chance" y a nadie le
│                      llegaba nada—. Arreglo en dos capas: un BEFORE que cierra
│                      el pase al volver al bot, NOMBRADO para correr después
│                      del que ya existía porque Postgres ordena los triggers
│                      del mismo evento por nombre, y un guard que ignora el
│                      pendiente que ya tiene el bot. 3 pases → 3 eventos) +
│                      escribir-toma-la-conversacion (⭐ cross-project: el
│                      equipo escribió 423 mensajes en 45 días y el bot les
│                      contestaba encima. Trigger en `messages` —las tres
│                      puertas pasan por la base— que pasa la conversación a
│                      `human` y la asigna si nadie la tenía;
│                      `sender_kind='agent'` solo NO alcanza porque los
│                      seguimientos automáticos también son 'agent'; y
│                      `UPDATE OF` porque el eco del celular corrige la fila
│                      después. La carrera: el turno espera 45 s y después
│                      piensa, así que los portones se miran otra vez después
│                      de la espera y después del modelo; si ya es de una
│                      persona, el turno se suelta como `skipped` con motivo y
│                      guarda lo que dijo el cliente. Y lo que escribe el equipo
│                      entra a la memoria del bot con la misma llave de sesión
│                      —audios transcritos en `after()`, fotos y documentos
│                      como "[Foto]"—, para que al devolverla siga el hilo).
│                      Tier 41 — El número que llegó antes que el sistema (1,
│                      capturada 2026-09-16 conectando el WhatsApp de una
│                      clínica de estética):
│                      conectar-numero-que-ya-recibe (⭐ cross-project: el
│                      cliente conecta su número en el proveedor ANTES de que el
│                      CRM lo conozca, y en dos horas 218 eventos se descartan
│                      con `unknown_agency_for_phone` sin un solo error
│                      visible. El orden seguro: medir lo perdido sin leer
│                      contenido, verificar el número contra la API del
│                      proveedor, elegir el motor A PROPÓSITO —si un proceso lee
│                      cada mensaje con un modelo aunque el bot esté apagado, un
│                      negocio sin entrenar no va ahí—, y apagar el bot y cargar
│                      el canal en UNA escritura, porque cargar el canal
│                      ENCIENDE el bot: la ausencia de `bot_enabled` cuenta como
│                      prendido en los dos motores. La recuperación va por el
│                      webhook REAL, firmado como el proveedor, de a uno y por
│                      orden de llegada, respetando el límite por contacto; y
│                      después cada mensaje recupera su hora real
│                      (`created_at = sent_at`) y se recalculan los campos
│                      derivados de la conversación, porque la bandeja ordena
│                      por la hora del guardado. Gotchas: probar con UN evento
│                      no prueba el lote —el primero fue justo el que creó un
│                      lead con el número del propio negocio, y los 14
│                      siguientes chocaron—, así que se clasifica el lote antes
│                      y se mira el log a los 20; un eco con `to` igual al
│                      negocio nunca crea un lead; el borrado lógico no saca la
│                      conversación de la bandeja; y el historial anterior a la
│                      conexión no existe).
│                      Tier 42 — Lo que la pantalla mostraba y la base no (1,
│                      capturada 2026-09-18 de la bandeja de mensajes del CRM):
│                      no-decidir-dentro-del-updater (⭐ cross-project: abrir
│                      un chat lo mostraba leído y la base seguía con el no
│                      leído, que volvía al recargar; y "marcar como no leída"
│                      parecía no andar. Era UN bug: la decisión de guardar era
│                      una bandera que se prendía ADENTRO del updater de
│                      `setState`, y React solo corre el updater en el momento
│                      si no hay otra actualización pendiente —en el clic había
│                      una, `setSeleccionado` justo antes—, así que la bandera
│                      seguía en false y el guardado no salía nunca. Estaba desde
│                      el primer commit y lo tapaba un cambio de URL por el
│                      router que volvía a montar la pantalla; al pasar a
│                      `history.replaceState` quedó expuesto. El cambio que lo
│                      destapa no toca la función rota. Trae cómo medirlo con
│                      tres registros —si "después del set: false" sale antes
│                      que "updater corre", es esto—, las tres formas de sacar
│                      la decisión del updater —que decida el servidor, el valor
│                      en la mano o un `useEffect`—, el grep para encontrar el
│                      patrón copiado y la verificación del ciclo contra la base
│                      con el control negativo. Gotchas: los clics automáticos
│                      que caen mientras el menú se ubica dan falsos negativos,
│                      y restaurar datos de prueba con el chat abierto los
│                      vuelve a pisar).
│                      Tier 43 — El chat que escribe como WhatsApp (1, capturada
│                      2026-09-18 del selector de emojis de la bandeja de un CRM):
│                      selector-de-emojis-tipo-whatsapp (⭐ cross-project: un
│                      picker con buscador, categorías, tono de piel y recientes
│                      se COMPRA hecho —`emoji-picker-element`, cargado con
│                      `import()` solo al abrir y con datos propios en /public,
│                      sin CDN— y el trabajo real está en cuatro bordes que ningún
│                      tutorial cuenta, todos medidos: el buscador NO ignora
│                      tildes ("corazón" 31 resultados, "corazon" 4; se arregla
│                      agregando las palabras sin tilde a los datos, que son
│                      tuyos: 4 → 26); en Windows Chromium las banderas no
│                      existen (🇨🇷 sale "CR") y el picker no las oculta —
│                      polyfill que descarga 77 KB solo donde hace falta, el
│                      nombre de la fuente en el `font-family` del body (arregla
│                      también las burbujas), y el crédito CC-BY de Twemoji—;
│                      al sumar el botón el campo quedó en 71px a 375px, y
│                      TAMBIÉN a 1280px con el panel de contacto abierto porque
│                      el "compacto" se decidía por la ventana y no por la
│                      columna (container query `@lg:contents`: bajo 32rem los
│                      botones van en su propia fila); y en celular enfocar el
│                      campo sube el teclado encima del panel. Trae la función
│                      pura que inserta en el cursor —se lee el textarea, no el
│                      estado; 🇨🇷 y 👨‍👩‍👧 entran enteros—, el `onPick` por ref
│                      (el listener se crea una vez y guarda un cierre viejo), la
│                      verificación en navegador y en el build de producción, y
│                      los gotchas de la prueba: las teclas del automatizador no
│                      mueven el cursor, el indicador de desarrollo de Next tapa
│                      el botón de la esquina, el 404 de `database.js` es solo de
│                      desarrollo y el proxy de auth redirige los `.json` de
│                      /public sin sesión).
│                      Tier 44 — Escribir un carácter y que el chat responda (1, capturada
│                      2026-09-18 de los menús `/` y `:` del composer de un CRM):
│                      menu-de-comandos-en-composer (⭐ cross-project: escribir `/` abre las
│                      plantillas y `:feliz` busca el emoji. Parece un `onChange` y una lista y
│                      casi todo lo difícil está en los bordes, descubiertos uno por uno en el
│                      navegador: se disparaba con `1/2`, la hora `10:30` y las caritas `:)`;
│                      Enter enviaba el mensaje en vez de elegir; el menú se abría solo cuando una
│                      plantilla o la IA cambiaba el texto por otro camino; y la vista grande
│                      abierta desde un popover cerraba el popover con Escape. Trae el diseño con
│                      su porqué —menú EN EL FLUJO y no flotante, detección como función pura que
│                      mira solo antes del cursor y exige que el carácter EMPIECE la palabra,
│                      cursor guardado junto al texto al que pertenece para que solo abra lo que
│                      se ESCRIBE—, el teclado (con resultados Enter elige y no envía, sin
│                      resultados no intercepta nada, el IME nunca), cómo colgar DOS menús del
│                      mismo textarea, el menú de emojis (misma base que el panel, orden por
│                      relevancia del nombre con el más corto primero, descartar lo que el
│                      sistema no dibuja —un emoji compuesto salía como dos y tapaba el texto—) y
│                      por qué la lista de plantillas mostraba todo el cuerpo: `line-clamp-2` y
│                      `block` en el mismo elemento, `block` gana y nunca recorta. Gotchas de la
│                      prueba: `Enter` sí y `Return` no, las flechas simuladas no mueven el
│                      cursor, probar con Tab si el chat puede enviar de verdad, y un cambio de
│                      código recarga la página y pierde el chat).
│                      Tier 45 — Lo que la persona edita y el sistema reescribe · lo que el filtro
│                      no cuenta (2, capturadas 2026-09-18 de las mejoras de contactos de un CRM):
│                      editar-dato-que-el-webhook-reescribe (⭐ cross-project: agregar "editar
│                      contacto" a un sistema donde una integración también escribe los datos. El
│                      webhook reescribía el nombre del perfil en CADA mensaje y la pantalla le daba
│                      precedencia, así que editar el nombre se guardaba bien y volvía a verse el
│                      viejo en el siguiente mensaje, sin un error: un bug DIFERIDO que la prueba de
│                      30 segundos no ve. Cada campo tiene un dueño: dos columnas para el nombre
│                      (negocio vs proveedor) y el resolver único le da precedencia a la del
│                      negocio —medido antes de invertirla: 13 de 1.769—, el teléfono con id del
│                      proveedor enlazado queda de solo lectura con el motivo escrito, y el resto se
│                      edita libre. El modal no es optimista (`.select()` + contar), manda solo lo
│                      que cambió y refresca con la fila que devolvió el UPDATE. Un cumpleaños es un
│                      `date`, no un instante: aritmética sin `new Date(iso)`) +
│                      contadores-que-siguen-los-filtros (⭐ tarjetas y chips con un número junto a
│                      una barra de filtros: el número tiene que ser EXACTAMENTE las filas que
│                      aparecen al tocarlo. Contar sobre el universo deja la tarjeta en 143 con la
│                      búsqueda mostrando 1; contar sobre TODO también está mal, porque elegir
│                      "Calificados" pondría "Sin asignar" en 0. La regla es un conteo por facetas:
│                      todos los filtros MENOS el que la tarjeta misma controla, con la MISMA función
│                      de filtrado que la tabla —no reimplementar el criterio—. Trae la prueba de
│                      propiedad sobre combinaciones de filtros y su control negativo).
│                      Tier 46 — La lectura que dice "éxito" con menos filas (1, capturada 2026-09-21
│                      de las etiquetas que "no se guardaban" en un CRM):
│                      lectura-cortada-por-max-rows (⭐ cross-project: PostgREST devuelve como
│                      máximo 1.000 filas por consulta y CORTA SIN ERROR. Un usuario reportó "trato de
│                      agregar una etiqueta y no se guarda": sí se guardaba, pero el negocio tenía 1.140
│                      asignaciones y las más NUEVAS —el corte cae atrás en el orden físico— nunca
│                      llegaban a la pantalla; al recargar desaparecían y al reintentar la base rechazaba
│                      el duplicado. El mismo tope escondía 111 contactos y 61 conversaciones, solo en
│                      el único tenant sobre 1.000. Es `detectar-escritura-filtrada-rls` del lado de la
│                      lectura. Trae el diagnóstico en orden —los logs de "clave duplicada", el conteo
│                      por tenant y una prueba en la pantalla real CON control positivo, porque el
│                      primer método dio falso negativo también en las filas viejas—, el helper
│                      `leerTodo` (páginas con `.range()`, orden TOTAL con `id` de desempate, dedupe,
│                      freno de 50 páginas; un tenant chico sigue costando un solo viaje), por qué
│                      `.limit(5000)` y subir `max_rows` NO lo arreglan, que la cuenta demo de 183 filas
│                      nunca lo va a reproducir, y que un `23505` al asignar es un ÉXITO: revertir el
│                      chip fue lo que convenció a todos de que "no se guardaba").
│                      SEGUNDO CASO (2026-10-06, un CRM con 8.022 leads): siete pantallas mintiendo a la
│                      vez —un pipeline con 1.000 al azar por ordenar por una columna con empates, una
│                      pantalla de "hoy" ciega un mes por ordenar asc por fecha, un boletín que decía 999
│                      con 5.204 correos—. Suma: `.in()` también tiene tope (va en la URL: 200 uuids
│                      pasan, 493 ya fallan, y sin mirar `error` la lista sale VACÍA → `fetchIn` en
│                      tandas), decidir con `count` y no con "la página vino corta" (si bajan max_rows a
│                      500 el bug vuelve callado), `count head` para contar, `->>` en vez del jsonb
│                      entero, barrer TODAS las lecturas, verificar contra SQL directo con la misma
│                      regla, la service role que no filtra la papelera, y un tope explícito si el
│                      arreglo cambia algo hacia afuera (un envío ×5) en vez de un fix silencioso.
│                      Tier 47 — La opción que el modelo elige por el nombre (1, capturada
│                      2026-09-22 del motivo con que el bot de un CRM pasa conversaciones):
│                      opciones-del-modelo-con-significado (⭐ cross-project: una lista cerrada
│                      que devuelve el modelo y LEE UNA PERSONA —motivo del pase, categoría,
│                      intención— es parte de la interfaz, no un detalle del esquema. El bot pasaba
│                      bien las conversaciones y reportaba mal por qué: un estudio médico que una
│                      regla del negocio manda al profesional salía "El bot se atascó" (17 veces),
│                      una alarma médica "Lead calificado", un caso VIP "Lo pidió el cliente" sin
│                      que nadie lo pidiera, y la campanita decía "Motivo: scheduling" en 258
│                      avisos. Tres causas APILADAS: faltaba la opción "lo manda una regla del
│                      negocio", nunca se le explicó al modelo qué significa cada una —elegía por el
│                      nombre—, y los clientes habían dejado el parche escrito en su propio prompt
│                      ("estudio → no_se_como_seguir"), que el modelo obedece por encima de
│                      cualquier explicación genérica. Solo el código: 9/15; con la config de los
│                      clientes: 18/18. Trae: medir la opción elegida contra el texto libre que la
│                      acompaña, buscar el valor viejo en la config de cada tenant y cambiar solo
│                      las líneas que lo usan como parche, explicar QUÉ etiqueta y no CUÁNDO actuar
│                      —describir la última opción como "si no sabés cómo seguir" reintroducía un
│                      disparador que hacía pasar al bot en el 2º mensaje—, los 5 consumidores de
│                      la lista con su orden de despliegue (base → validador de otro servicio →
│                      productor → config; al revés, el validador rechaza el pase y el lead queda
│                      sin nadie, sin error), la prueba que lee la lista del validador de su
│                      código en vez de una copia a mano, y el script con el modelo real con
│                      controles que NO tienen que cambiar, primero con la config en memoria).
│                      Tier 48 — El evento que Meta recibió y no procesó (1, capturada
│                      2026-09-23 conectando un CRM de WhatsApp a la Conversions API de Meta):
│                      eventos-a-meta-desde-crm-whatsapp (⭐ cross-project: el cliente pregunta si el
│                      CRM puede avisarle a Meta qué lead calificó o compró "como el píxel". El
│                      payload salió en una tarde; lo que costó fue el ACCESO, y cada bloqueo apareció
│                      recién al sacar el anterior: con el número en un BSP, tu app no puede ser socio
│                      de la cuenta de WhatsApp —"número máximo de socios asignados", el BSP ocupa el
│                      lugar—; el portafolio del proveedor, por ser "nuevo", no puede compartir su app
│                      por semanas; lo que funcionó fue que el portafolio del CLIENTE pida acceso a la
│                      app ("Solicitar", NUNCA "Conectar", que la movería), un usuario del sistema con
│                      acceso total a la cuenta y un token sin vencimiento que otro administrador
│                      tiene que aprobar —y que al aprobar no se muestra: hay que generarlo de nuevo—.
│                      La trampa cara: Meta respondió events_received: 1 cuatro veces y ningún evento
│                      apareció en "Probar eventos", porque el permiso de eventos seguía sin revisar
│                      aunque la guía dice que se aprueba solo. Trae el conteo de ctwa_clid por
│                      negocio antes de prometer, lo que se le dice al cliente (se optimiza por
│                      compras con 10 en 30 días o por leads con más de 100 en 90, y los 7 días se
│                      cuentan desde el CLIC), el BSP que reporta "compras" por
│                      defecto con cualquier conversación de 2 mensajes, la arquitectura —trigger que
│                      solo anota, un evento por tipo y lead porque Meta no deduplica, "omitido" con
│                      motivo, modo prueba con el código copiado a la fila, cron que solo despierta
│                      si hay pendientes—, el payload mínimo sin datos personales, y la tabla de lo
│                      verificado con la fila que todavía dice ❌ hasta que Meta apruebe).
│                      **Ampliada 2026-09-28:** "avisarle a Meta que el lead es malo" NO existe
│                      —lista cerrada de 14 eventos, ninguno negativo; Conversion Leads, el que
│                      acepta etapas propias, es solo para formularios instantáneos—, así que lo
│                      malo se comunica NO mandándolo y `LeadSubmitted` va atado a una etapa que
│                      ya califica, nunca a "Nuevo"; más la categoría "salud y bienestar" que
│                      Meta puede ponerle al conjunto de datos de una clínica.
│                      **Ampliada 2026-10-07 (paso 10):** "en Meta no llega nada" era que el
│                      de los anuncios miraba OTRO conjunto —de otra cuenta de WhatsApp— y el
│                      nuestro no estaba conectado a su cuenta publicitaria; se cruza tu tabla
│                      de envíos con el Resumen (26 y 2 en los dos lados) y NO con la API de
│                      estadísticas, que da `stats: []` para eventos de mensajería; y "meté
│                      el píxel en el CRM" no corresponde: mediría a los vendedores.
│                      **Corregida 2026-10-11 (paso 4b OBLIGATORIO):** el conjunto que
│                      crea el código nace con 0 personas y 0 activos conectados —Meta
│                      procesa los eventos y nadie los usa—; antes de encender se le
│                      asigna a quien pauta (el "Acceso total" al portafolio NO alcanza)
│                      y se conecta a su cuenta publicitaria, con la ruta verificada en
│                      la configuración del negocio. Más la "calidad de coincidencia"
│                      que piden comparar con GoHighLevel: subirla con el teléfono
│                      hasheado es una decisión de privacidad, no un arreglo.
│                      **Ampliada 2026-10-13 (segundo cliente, de cero):** Meta
│                      rechaza algunos nombres de usuario del sistema sin decir
│                      por qué; pegar el token NO guarda la conexión; la cuenta
│                      de WhatsApp puede traer ya un conjunto ("unknown Event
│                      Data") y se usa ese; si dice "sin eventos", el BSP no
│                      manda compras propias; la cuenta publicitaria se saca de
│                      los `ad_id` de los leads; y las reglas las puede poner el
│                      equipo del cliente.
│                      **Ampliada 2026-11-15 (cuenta propia, tres
│                      portafolios):** en la configuración nueva de Meta,
│                      «Cuentas de WhatsApp» lista una presencia («unknown»)
│                      y no la cuenta: la real se asigna desde Messaging
│                      accounts › Linked accounts, o el token da código 100;
│                      el portafolio dueño sale de la API de YCloud; y no se
│                      cambia la optimización de un conjunto de anuncios que
│                      ya corre: con poco volumen, solo columnas.
│                      Tier 49 — El "leído" que nadie leyó (1, capturada 2026-09-24
│                      con un cliente en coexistencia —el mismo número en la app del celular y en
│                      la API—): coexistencia-leido-y-sin-leer (⭐ cross-project: "los chats se
│                      abren solos en el celular" y el lead ve azul sin respuesta. No era WhatsApp:
│                      el webhook marcaba como leído CADA entrante —heredado de n8n "para que el lead
│                      vea el azul"— y con coexistencia ese leído llega a la app del negocio. Leído
│                      es una afirmación: se marca cuando alguien CONTESTA —el bot, en paralelo al
│                      envío; una persona desde el CRM, si la entrega salió—, nunca al llegar, al
│                      abrir el chat ni con el aviso de fuera de horario: NO existe "marcar como no
│                      leído" en la API (Meta ni YCloud), así que marcar al abrir deja el "no leída"
│                      del CRM desmentido en el celular para siempre. YCloud acepta el wamid en
│                      markAsRead. El otro sentido: WhatsApp NO avisa cuando alguien abre un chat en
│                      el celular (5 tipos de evento, ninguno es "leyó"); solo llega el eco de lo que
│                      se contesta, y el eco es IDÉNTICO sea persona, saludo automático o difusión.
│                      Se decide por comportamiento, medido en 30 días ANTES de escribir la regla:
│                      descartar lo rápido Y largo (< 10 s y ≥ 40 caracteres), lo de > 24 h y el texto
│                      largo ya usado → automáticas 0/30, difusiones 0/329. Las dos versiones que el
│                      teléfono real rompió —"texto repetido" sin largo y "< 10 s" sin largo—
│                      quedan documentadas. Trigger propio en INSERT y en el UPDATE que reclama el
│                      eco, prueba con control contra la base viva, y qué revisar cuando "no llegan
│                      las notificaciones").
│                      Tier 50 — El lead que escribió y nadie vio (1, capturada 2026-09-24
│                      con un bot en código y anuncios click-to-WhatsApp): primer-contacto-sin-texto
│                      (⭐ cross-project: el lead toca el anuncio, le da enviar y queda esperando;
│                      Meta entrega ese primer mensaje con error 131060 SIN texto NI referral. Bien
│                      guardado como aviso del sistema, no pide turno: silencio. Medido en 5 negocios
│                      y 60 días: 61 contactos así, 34 nunca volvieron a escribir, 10 no recibieron
│                      NADA; y 57 de 59 caían en "Sin atribución", o sea tráfico pago contado como
│                      orgánico. Arreglo: turno SOLO si es el primer contacto y el aviso se insertó
│                      ahora; al modelo una línea que dice ser del sistema + prohibirle adivinar,
│                      pedir que repita o mencionar fallas (o la bienvenida fija); grupo propio
│                      "Anuncio sin identificar" sin `ad_id`, first-touch, ordenado DETRÁS de los
│                      anuncios reales porque una mezcla no compite en un ranking; rama propia en
│                      TODAS las pantallas que leen la atribución; clave compartida entre dos
│                      runtimes atada por una prueba; backfill reversible con marca. El gotcha
│                      mayor: 131060 NO significa "anuncio" —también llega desde WhatsApp Web o un
│                      teléfono vinculado—, solo cuenta si es el PRIMER mensaje: 2 de 76 del
│                      backfill estaban en medio de la charla. Más: la atribución no estaba donde
│                      se creía (un "0 en 1.949" falso), y una Edge Function sin entrada en
│                      `config.toml` desplegada sin `--no-verify-jwt` corta el webhook a TODOS).
│                      Tier 51 — El mensaje que cayó entre la foto y el canal (1 nueva + 1
│                      apéndice, capturada 2026-09-25 de un chat del CRM que no mostraba un
│                      mensaje que la lista sí): lectura-y-realtime-sin-hueco (⭐ cross-project:
│                      toda pantalla que arma su estado con una LECTURA más un stream en vivo
│                      tiene bordes donde un evento se pierde para siempre, sin error y con el
│                      canal SANO. Medido: la página leyó a las 16:29:11.920, el lead escribió
│                      116 ms después y el canal tardó ~5,4 s en quedar SUBSCRIBED. La firma que
│                      despista: la lista lo mostraba y el chat no — lo que se actualiza por
│                      reemplazo (una fila entera por evento) se cura con el siguiente UPDATE; lo
│                      que se arma por agregado (una lista de mensajes), nunca. Los 4 huecos:
│                      primera carga → primer SUBSCRIBED; abrir algo no cargado (el manejador
│                      descarta el evento mientras viaja la consulta); un re-sync cuya foto pisa
│                      lo que llegó en vivo; y el rejoin por token vencido, que no re-sincronizaba
│                      porque el `degraded` vivía en el canal viejo. Arreglo en dos piezas:
│                      re-sync en el PRIMER SUBSCRIBED de cada canal + un coordinador `conFoto`
│                      que re-aplica encima de la foto los eventos que llegaron mientras viajaba
│                      (exige manejadores idempotentes). Y la tabla de lo que lo rompe a medias,
│                      de una revisión independiente —el primero lo INTRODUCÍA el fix—: algo async
│                      que recrea con `?? []` el caché que el re-sync soltó (chat vacío sin
│                      error), la foto que borra los optimistas `tmp-*`, una lectura PARCIAL que
│                      reemplaza la lista, el `[]` cacheado por una apertura fallida, el salto de
│                      scroll por un array nuevo idéntico y el doble re-sync por corte. Con cómo
│                      probar una carrera que no se reproduce a mano: test del caso real + control
│                      negativo + prueba de mutación). **Apéndice** a realtime-canal-muere-en-silencio:
│                      su snippet no re-sincronizaba en el rejoin ni en la primera carga.
│                      Tier 52 — La caché que no se comparte (1, capturada 2026-09-25 al
│                      pasar un bot de WhatsApp a Claude): cache-compartida-entre-usuarios (⭐
│                      cross-project: la caché de prompts solo acierta si el texto es IDÉNTICO hasta
│                      la marca, así que un dato del usuario (nombre, etapa, estado) metido antes de
│                      ella hace que cada usuario tenga su propia caché y entre usuarios dé 0 %, sin
│                      error. Caso medido: la prueba daba el costo de gpt-4.1 y en producción salió
│                      2,6× (30 % de caché); el reflejo era "subí la caché a 1 hora", pero otro usuario
│                      a MENOS de 5 min tenía 0 %: no era la duración. Trae la consulta que lo
│                      desenmascara (mismo/otro usuario × a cuánto tiempo), el arreglo que no toca el
│                      texto (el armador devuelve `largoFijo` y el cliente parte el sistema: lo fijo
│                      con caché de 1 hora, lo del usuario sin marca, la caché automática de 5 min
│                      para el historial; prueba de que la unión es el original), cómo elegir la
│                      duración con la distribución real (1 hora = 2× escribir, se paga a la segunda
│                      lectura), cobrar aparte la escritura de 1 hora o el costo sale subcontado, y
│                      verificar con DOS usuarios contra la API: el segundo leyó 82 % y costó
│                      US$0,0126 contra 0,0645. Gotchas: la simulación miente a favor porque manda
│                      seguidas las llamadas del mismo usuario (92 % contra 30 % real); no reordenar el
│                      prompt para cachear más sin volver a probar el comportamiento; un número de
│                      prueba sin país da 0 % en producción porque el placeholder de país arma otra
│                      entrada; y la hora del cambio mal convertida mezcla turnos del modelo anterior).
│                      Tier 53 — Avisar lo que cambia y subirlo junto (2, capturadas
│                      2026-09-25 subiendo una ronda de 11 tickets a un CRM en producción):
│                      novedades-dentro-del-producto (⭐ cross-project: la sección
│                      "Novedades" con un aviso por usuario, y sobre todo el PROCESO para que
│                      cada cambio visible llegue ahí en el mismo PR sin que nadie se acuerde.
│                      Contenido como código tipado (el anuncio viaja con el cambio) con
│                      validador probado contra el registro real; "visto" por usuario en el
│                      servidor y POR ID, no por fecha (una entrada nueva, aunque sea del
│                      mismo día con sufijo -b, reenciende el aviso para todos; sumar a una ya
│                      publicada no avisa a nadie); una tarjeta clara sin flecha —el globo
│                      oscuro con flecha no pasó la mirada del founder—; imágenes que son
│                      RÉPLICAS de la interfaz con datos de ejemplo, nunca capturas, porque una
│                      captura muestra contactos reales a todos los clientes, con registro
│                      tipado y container queries; y el candado: un `.githooks/pre-push` que
│                      frena el push de una rama que cambia pantallas sin tocar el registro,
│                      con lógica pura probada, escape declarado `Sin-Novedad: <motivo>` y
│                      prueba de punta a punta con commits sueltos de `git commit-tree`) +
│                      rama-de-salida-varios-prs (juntar N PRs listos en UNA rama que se prueba
│                      como producto y entra a main en un solo merge. Lo no-obvio es la base:
│                      cada migración se clasifica por "¿el código que corre HOY tolera esto?"
│                      —leyendo el código de producción, no el de la rama—; las compatibles se
│                      aplican ANTES, así el local y la preview muestran la verdad, y las que
│                      corrigen datos que el código viejo seguiría escribiendo mal van DESPUÉS
│                      del deploy (506 medidas a la mañana, 514 aplicadas a la noche: 8 del
│                      intervalo). Lo nuevo que pide el founder en el camino sale de la rama de
│                      salida, no de main. Merge con MERGE COMMIT y no squash: así los 10 PRs
│                      quedan MERGED solos; y verificar que llegó a main, no que "se mergeó").
│                      Tier 54 — Lo que el bot sigue leyendo (1 nueva + 1 extensión,
│                      capturadas 2026-09-25 de MOM-108 y del cambio de enfoque de Novedades):
│                      wamid-dos-formatos-y-memoria-del-bot (⭐ cross-project: un mensaje
│                      borrado o editado en WhatsApp que el CRM no encuentra y que el bot sigue
│                      usando. Desde el CRM NO se puede borrar ni editar —la API de Meta y la
│                      del BSP no lo permiten; un botón solo lo escondería de tu lado—: se borra
│                      en la app o en WhatsApp Web y Meta avisa. Dos fallas silenciosas: (1) Meta
│                      nombra al MISMO mensaje con dos wamid —por teléfono o por id de usuario—
│                      con la misma clave adentro, así que 18 borrados quedaron en
│                      target_not_found; se decodifica el base64 y se compara la clave, siempre
│                      dentro de la conversación. (2) la memoria del bot es OTRA tabla: el CRM
│                      mostraba "Mensaje eliminado" y el bot lo seguía usando. Se corrige por
│                      texto, sesión y rol, solo como mensaje ENTERO —un "si" no toca
│                      "sistema"—, sin repetir en reentregas, y la corrección de datos saltea
│                      los textos repetidos en vez de adivinar: 46 corregidos, 6 salteados).
│                      **Extensión:** novedades-dentro-del-producto suma el enfoque "¿Querés
│                      hacer X?": cada novedad usable es una pregunta desde lo que la persona
│                      quiere, con pasos que nombran los botones reales y un "Sí, mostrame
│                      cómo" que los despliega; el validador lo exige y el aviso del menú
│                      pregunta por UNA cosa que ese rol puede usar.
│                      Tier 55 — Cómo llegó hasta acá (1, capturada 2026-09-26 del
│                      historial de Actividad del CRM): historial-de-cambios-por-trigger (⭐
│                      cross-project: "¿cómo llegó este registro a como está?" cuando el sistema
│                      solo guarda el último cambio. Lo no-obvio: el estado lo cambiaban 6
│                      caminos y las etiquetas 4, así que un historial escrito desde cada pantalla
│                      nace con huecos; va por trigger SECURITY DEFINER. Quién fue: la sesión
│                      manda y el navegador no firma; sin sesión, solo la procedencia que trae el
│                      MISMO update; si no, "sistema", y el camino sin sesión que sí sabe quién
│                      fue corrige su firma después. El trigger nunca rompe la escritura, guarda
│                      los NOMBRES de ese momento, no anota un update que no cambia nada, y la RLS
│                      se calca con un exists sobre el registro padre. Incluye los 8 casos del
│                      bloque que siempre aborta con control positivo, y avisar que arranca vacío).
│                      **Extensión (2026-09-26):** subir-archivos-grandes-sin-pasar-por-el-servidor
│                      suma "La otra mitad": el techo de 4.5 MB de Vercel es también el de la
│                      RESPUESTA, así que un "Descargar todo" en .zip se arma en el navegador (el
│                      server solo gatea, arma el índice con una función pura y firma URLs cortas; fflate
│                      con nivel 0 para lo ya comprimido). Trae los nombres que sirven en Windows
│                      (prohibidos, punto final, repetidos) y el bit UTF-8 verificado con el
│                      descompresor propio de Windows, y cómo verificar el zip en la página sin bajarlo.
│                      Tier 56 — La ventana que tiene dirección (1, capturada 2026-09-26 del menú
│                      de cuenta y la Configuración en ventana del CRM): ventana-con-direccion-propia
│                      (⭐ cross-project: un modal que se abre ENCIMA de donde estás y sigue teniendo URL
│                      —para no rehacer pantallas que ya son rutas ni romper los enlaces que apuntan a
│                      ellas—, con rutas paralelas `@modal` + interceptadas `(.)x` que re-exportan las
│                      páginas reales. Los siete detalles que la doc no dice: `page.tsx` y `[...resto]`
│                      en null o la ventana queda pegada al navegar; `Link replace` entre secciones y UN
│                      solo `back()` por ventana (el doble clic volvía dos pasos); en modo página las
│                      secciones son `<a>` comunes porque un `<Link>` abre la ventana encima de sí misma, y
│                      la columna va desde `lg:` (en `md:` el contenido quedaba en 282 px); Escape en
│                      captura con un predicado puro que cede a modales de adentro, desplegables y CAMPOS
│                      (tiraba lo escrito); la caja sin transform/filter persistente o encierra a los
│                      `fixed` de adentro; "cambios sin guardar" por contexto + ConfirmDialog; y una
│                      prueba que exige los dos archivos de cada sección. Trae la verificación en el
│                      navegador, incluido guardar algo desde adentro y confirmarlo tras recargar).
│                      Tier 57 — El canal que se comparte sin avisar (1, capturada 2026-09-27
│                      del ticket "notificaciones duplicadas" del CRM): canal-realtime-compartido-por-topic
│                      (⭐ cross-project: dos componentes montados A LA VEZ —la campana de escritorio y
│                      la de celular, una oculta con CSS pero montada— que abren el mismo topic de
│                      Supabase Realtime comparten UN canal, porque el cliente del navegador es singleton
│                      y `channel(topic)` devuelve el que ya existe. El segundo `subscribe` es un no-op:
│                      nunca se entera de una caída. Y cuando el primero se reconecta al vencer el JWT
│                      (removeChannel + canal nuevo, el patrón de realtime-canal-muere-en-silencio), borra
│                      el canal compartido y el otro queda sordo hasta F5 — "la campana deja de avisar
│                      después de un rato". La base no tenía un solo duplicado: el bug era del cliente.
│                      Arreglo: un solo dueño por topic (un Provider en el ancestro común), una prueba que
│                      lee el código y exige un único archivo que abra el canal —con control negativo—, y
│                      verificar insertando un evento real con la pestaña VISIBLE: oculta, el navegador
│                      frena la hidratación y los clics no llegan a React).
│                      Tier 58 — El disco que se llenó en silencio (1 nueva + 1 apéndice,
│                      capturadas 2026-10-02 del primer apagón completo del CRM en producción):
│                      supabase-disco-lleno-pasa-a-solo-lectura (⭐⭐ cross-project: un proyecto
│                      que nació en plan gratis tiene un disco de 2 GB, y Supabase pasa la base a
│                      SOLO LECTURA al 95 %. Medido: 274 MB de datos + 1 GB de WAL + sistema, sin
│                      margen; una ráfaga de 1.236 eventos de historial de WhatsApp en 55 segundos
│                      —la sincronización que manda Meta al conectar un número en coexistencia—
│                      lo llevó al 99,8 % y el bot estuvo 11,5 horas sin contestar, de noche, sin
│                      una sola alerta. Lo no obvio: (1) `ACTIVE_HEALTHY` es el CICLO DE VIDA del
│                      proyecto, no su salud —decía eso con la base muerta—; la salud está en
│                      `/health?services=db,rest,auth`, y desde afuera lo delata auth y functions
│                      respondiendo en milisegundos mientras toda consulta con la clave da 522 a los
│                      ~20 s; (2) disco ≠ base: la base era el 13 % del disco y medir tablas dice
│                      "estamos lejos"; (3) plan, compute y disco son TRES palancas —pasar a Pro no
│                      agrandó nada, el panel decía "tu plan incluye 8 GB" con el disco en 2 y el
│                      autoescalado tampoco se disparó—; (4) el reinicio de compute RECICLA WAL
│                      (99,8 → 74,8 % sin borrar un dato) y es un respiro si el disco está
│                      bloqueado por la espera de 4 horas; (5) el panel atrasa, se verifica en la
│                      base. Y lo que más duele: lo entrante durante el solo lectura NO EXISTE en
│                      tu base, el proveedor reintenta solo ~80 minutos, su API no deja listar lo
│                      entrante y el log guardó solo el error —24.099 líneas sin un teléfono—, así
│                      que la única fuente es el celular del negocio. Trae la tabla de la salida
│                      hora por hora, las dos alertas que lo hubieran cortado en minutos y el
│                      checklist de proyecto a producción). **Apéndice:**
│                      supabase-free-se-pausa-y-tumba-el-sitio corrige su línea "`ACTIVE_HEALTHY`
│                      → el problema es otro": el diagnóstico de un proyecto que no responde son
│                      dos llamadas, `status` y `/health`, y el plan gratis se cae de dos formas
│                      opuestas —por no usarse y por usarse de más—.
│                      Tier 59 — Lo que entra acá aparece solo allá (1, capturada
│                      2026-10-07 conectando el CRM al Zoho CRM de un cliente):
│                      salida-a-crm-externo (⭐ cross-project: el cliente ya trabaja en
│                      SU CRM y pide que todo lo que entra al tuyo se le pase. Una sola
│                      dirección —de ida y vuelta son dos fuentes de verdad—, y la
│                      arquitectura de Eventos a Meta: cola de UNA fila por contacto con
│                      `clock_timestamp`, cron por minuto, `skip locked`, y cerrar
│                      COMPARANDO LA MARCA también al dar un envío por perdido, o se lleva
│                      puesto el cambio nuevo. Lo que costó no fue el código sino la
│                      cuenta del cliente, y todo se midió contra ella: el enlace
│                      `tab/Leads/<id>` sin el número de organización cae en el INICIO
│                      (`EntityInfo.do` lo resuelve; `/org` no se lee con esos alcances);
│                      un Lead borrado responde 400 `INVALID_DATA` con
│                      `resource_path_index`, SUELTO y no en `data`, y el código lo
│                      anotaba como «Falló» en vez de recrearlo; la Fuente de Lead era
│                      OBLIGATORIA en su diseño y `/settings/fields` no lo marca
│                      —`/settings/layouts` sí—; y tenían reglas activas al crear (un SMS,
│                      un aviso al dueño, una fecha de captación), así que los contactos
│                      que existían ANTES de conectar se mandan con `trigger: []` y los
│                      nuevos las disparan. Más: una lectura que falla NO es «no hay
│                      datos» —en el camino de envío daba otro dueño, etiquetas borradas,
│                      duplicados y una conexión «cortada» con el token sano—; el
│                      respaldo de propietario solo al CREAR; el dueño sale de la
│                      conversación y no solo de la ficha (70 de 74 «sin vendedor» lo
│                      tenían); un dominio del proveedor validado contra lista cerrada,
│                      porque el patrón abierto aceptaba `accounts.zoho.com.evil.io`;
│                      elegir entre SUS opciones en vez de agregarle a su CRM; y la
│                      prueba con un número que nunca escribió, porque un mensaje nuevo
│                      de un contacto existente no cambia ningún dato y no viaja).
│                      Tier 60 — El dueño no es quien atiende (1 nueva + 1 apéndice,
│                      capturadas 2026-10-07 del reparto de leads y del encabezado del chat
│                      de un CRM): reparto-leads-por-porcentaje (⭐ cross-project: repartir
│                      los leads nuevos entre el equipo en proporciones (60/40,
│                      30/25/20/15/10) aunque los atienda un bot, y que el pase le avise solo
│                      al dueño. Tres hallazgos valen más que el algoritmo: el «round robin»
│                      que ya existía NUNCA había asignado una conversación —escribía
│                      'system' y un CHECK solo aceptaba bot/human, error tragado como no
│                      fatal; 0 filas en toda la historia—, así que primero se MIDE el
│                      mecanismo viejo; «el que tiene menos» da 5/5 con 60/40, la regla es el
│                      más atrasado respecto de su porcentaje (`asignados / porcentaje`, con
│                      desempates determinísticos) y ese orden ingenuo es el control
│                      negativo de la prueba; y con el reparto encendido el BOT QUEDABA MUDO
│                      —los triggers de prender/apagar el bot leían «tiene dueño» como «lo
│                      tomó una persona»—: el dueño y quién atiende son dos datos y todo lo
│                      que deduce uno del otro distingue el dueño puesto por el sistema. Trae
│                      la creación de la conversación ya con dueño en una función de la base
│                      (herencia antes que elección, `for update` sobre la config del
│                      negocio —20 en paralelo → 10/10—, `on conflict` sin sumar al conteo),
│                      pausar sin tocar porcentajes, guardar pone el conteo en cero, el pase
│                      que reasigna si el dueño salió del equipo, los leads viejos que no se
│                      reparten en masa, y la prueba real con un número que nunca escribió
│                      más el control de uno que sí). **Apéndice:** auditar-responsive-midiendo
│                      suma el segundo caso del breakpoint equivocado: el encabezado del chat
│                      decidía su forma por el ancho de la PANTALLA y con el panel del
│                      contacto abierto el chat medía 338 px a 1280 —0 px para el nombre—;
│                      el componente decide por el ancho de SU contenedor (`ResizeObserver` en
│                      `useLayoutEffect`, tres niveles) y se mide con el panel abierto y
│                      cerrado, porque el ancho de la ventana no es la variable que importa.
│                      Tier 61 — El archivo que sabe de dónde viene (1, capturada
│                      2026-10-15 de MOM-78, el prompt del bot que el equipo comercial
│                      baja y sube desde el panel master de un CRM):
│                      descargar-editar-subir-con-cabecera (⭐ cross-project: alguien NO
│                      técnico tiene que cambiar un texto largo que vive en la base —un
│                      prompt, una plantilla, una config— y la solución barata es "lo bajo,
│                      lo edito con mi IA y lo vuelvo a subir". Todo sale de UNA línea: una
│                      cabecera-comentario arriba del archivo con el tenant, la pieza y el
│                      md5 de la versión desde la que se bajó. Con eso el archivo de OTRO
│                      cliente no se sube (el nombre del archivo se cambia sin querer, la
│                      cabecera no), y si alguien subió otra cosa mientras tanto no se pisa:
│                      se compara contra la versión de ORIGEN, no contra la pantalla abierta
│                      hace horas. Trae: la función de la base que bloquea la fila, compara,
│                      archiva lo ANTERIOR y escribe con `jsonb_set` sin tocar las demás
│                      llaves —security definer, solo service_role—, la tabla de versiones
│                      con RLS y SIN policies a propósito (escrito en la migración, o
│                      alguien "arregla" el deny-all), la revisión pura en errores y avisos
│                      que corren el navegador y el servidor —el navegador solo tiene el
│                      LARGO del vigente—, el md5 de Node igual al `md5()` de Postgres
│                      verificado, el skill para la IA que edita (la cabecera intacta y
│                      NUNCA cambiarla para que el panel la acepte) y cómo probarlo: 8 casos
│                      en el bloque que siempre aborta y en pantalla simulando el archivo con
│                      `DataTransfer`. Gotchas: con el archivo de otro cliente salían dos
│                      errores y el segundo confundía —si es el archivo equivocado se dice
│                      solo eso—; "¿Subir el nuevo objeciones?" por armar el texto con
│                      `toLowerCase()` en vez de un mapa con su concordancia; y en el celular
│                      el texto del historial en una columna de 130 px por `flex-1`).
│                      Tier 62 — El prompt que llega para pegar (1, capturada 2026-10-15
│                      de la carga del prompt de una clínica en el motor del bot del CRM):
│                      ⚠️ Regla del founder desde 2026-10-17: el TEXTO del autor se
│                      carga tal cual y sus trampas se le reportan; lo que se ajusta es
│                      la configuración (Sonnet 5, aviso al pasar). Ver la sección
│                      "Cuando llega un prompt YA ESCRITO" más abajo.
│                      cargar-prompt-al-motor (⭐ cross-project: un prompt escrito afuera
│                      —el equipo comercial, otra IA— llega con "nada más hay que
│                      implementarlo", y pegarlo tal cual lo rompe aunque esté bien
│                      escrito, porque el motor le pega bloques alrededor y lee config que
│                      el autor no ve. Pasó tres veces en el CRM y ninguna dio error: el bot
│                      contesta, solo que distinto del prompt. Trae la tabla de lo que dice
│                      el autor contra lo que pasa en el motor —"son las {{HORA_CR}}" en la
│                      línea 17 cambia cada minuto y cobra el prompt entero en cada
│                      respuesta (y "al final del prompt" NO alcanza: el catálogo va detrás
│                      y dentro de la caché); el catálogo que el prompt da por inyectado
│                      llegaba cortado (30 ítems, 300 caracteres) y faltaban justo los
│                      servicios que nombra; la revisión final del autor ya no es final y la
│                      vieja del negocio le gana; el puente que escribe el prompt se vaciaba
│                      porque el negocio estaba en pase silencioso; "la espera ya está
│                      configurada" y no existía; las reglas de pase entraban al motor pero
│                      rompían CADA guardado de la pantalla de Configuración por un tope de
│                      2000—. Trae el cruce punto por punto y los cambios mínimos con un
│                      script que prueba cada reemplazo y saca el diff contra el original.
│                      La simulación va con la config COMPLETA, leyendo las transcripciones
│                      y no la tabla: de noche decía "en un ratito" en 4 de 6, y con la hora
│                      y el idioma en la instrucción del pase, en 0 de 6. Se guarda en una
│                      sola escritura con filtro por `updated_at`, verificada por md5 y sin
│                      `\r` (`write_text` de Python en Windows pone CRLF). Y se cierra con el
│                      autor: el prompt es suyo, y si no sabe dónde quedó la hora la vuelve
│                      a poner arriba).
│                      **Ampliada 2026-11-02 (la entrega trae catálogo y fotos):** el
│                      nombre del archivo puede mentir —8 de 11 fotos venían cruzadas y a
│                      quien pedía un diseño le llegaba otro, sin error—, así que se miran
│                      antes de subirlas y después se verifica qué foto salió; el bot solo
│                      ve la primera foto de cada producto; `largo_maximo_respuesta` solo
│                      baja el límite; el texto genérico del módulo puede contradecir al
│                      prompt y se resuelve con `prompt_override`; y el pase fuera de
│                      horario se prueba con el reloj fijado por `--config`, con una regla
│                      final que cubra abierto, antes de abrir y ya cerrado.
│                      **Ampliada 2026-11-14 (el puente de noche):** el aviso del pase lo
│                      escribe el campo que describe `instruccion_al_pasar`, así que el
│                      cálculo de la próxima apertura va AHÍ y no solo al final (de 0 de 3
│                      con el texto original a 8 de 11 un sábado de noche, 6 de 6 abierto);
│                      más razonamiento no lo arregla (3 de 5 con medium y con high), y lo
│                      que queda pide que el motor calcule la apertura y se la pase hecha.
│                      Tier 63 — El que decide no se revisa solo (1, capturada 2026-10-19
│                      de MOM-133, el analista que mueve el estado de los contactos de un
│                      CRM leyendo la descripción que escribe cada negocio):
│                      revisor-adversarial-para-decisiones-de-ia (⭐ cross-project:
│                      cuando un LLM decide con criterios escritos por un humano —estados,
│                      calificaciones, clasificaciones que disparan acciones— la
│                      verificación barata y robusta es un SEGUNDO pase con otro encargo,
│                      "¿qué falta?", y no más instrucciones de autocontrol al mismo pase.
│                      Caso: 10 de 10 pases automáticos a «Llamada agendada» antes de
│                      tiempo; la descripción pedía "confirmó día y hora y ya se le envió
│                      el link" y el modelo movía con un "sí" o un "a las 9am?", aunque el
│                      prompt decía "cuando dudes, no muevas". Causa de fondo: el analista
│                      solo veía los mensajes del LEAD y media descripción hablaba de lo
│                      que hizo el NEGOCIO, así que el estado no se podía cumplir con
│                      evidencia. Lo que NO sirvió, medido con el modelo real: pedirle al
│                      mismo modelo que partiera la descripción y citara cada condición
│                      —las reescribía para que le cerraran, se comía la del link, pegaba
│                      dos mensajes en una cita—, la evidencia antes de la decisión en el
│                      schema —la dejó vacía y eligió igual— y una regla sobre condiciones
│                      negativas que rompió la detección del link. Lo que sí: un revisor
│                      aparte (temperatura 0, `revision` antes de `falta`) que solo corre
│                      cuando hay que mover y la etapa tiene descripción —~175 por semana,
│                      menos de US$1—, y si falla no se mueve; más citas verificadas por
│                      código dentro de UN SOLO mensaje y no del texto corrido. Medido con
│                      un banco de replay de casos reales: viejo 27/54, autocontrol 41→47
│                      con regresiones, revisor 26/26. Gotchas del banco: cortar el
│                      historial en `created_at − ms` del análisis, las expectativas se
│                      escriben contra la regla y no contra lo que hizo el original, los
│                      audios sin transcripción invalidan el caso, y ~US$0,30 por corrida).
│                      Tier 64 — El que se cae sin hacer ruido (1, capturada 2026-10-19
│                      de MOM-126, el aviso de número de WhatsApp desconectado del CRM):
│                      vigilar-proveedor-que-no-avisa (⭐ cross-project: cuando una
│                      pieza de la que dependés —el número en un BSP, un token OAuth,
│                      una cuenta— se puede caer y el proveedor NO manda ningún evento,
│                      hay que ir a preguntar; y lo difícil no es preguntar, es no avisar
│                      de más, porque un "tu WhatsApp se cayó" falso quema la confianza
│                      más rápido que la caída. Casos: Jacó ~20 días y Roberto ~15 h sin
│                      WhatsApp, YCloud sin un solo evento, y al prender la revisión
│                      apareció un tercero (Level CR) con 18 días caído que nadie
│                      conocía. Máquina de estados pura: 2 fallas seguidas para declarar
│                      la caída, un aviso por caída y otro por vuelta (el «volvió» solo si
│                      antes salió el «se cayó»), el PRIMER chequeo no avisa —una caída
│                      vieja la decide una persona—, 30 min de gracia tras conectar
│                      porque PENDING no es caída (con `conectado_at`, no `updated_at`,
│                      que cualquier edición mueve), sin respuesta del proveedor no se
│                      cambia nada y una lista vacía no se cree. El aviso se reclama con
│                      un UPDATE condicional sobre `avisado_at` que el upsert del estado
│                      no toca, así el cron y la revisión inmediata no avisan dos veces.
│                      El secreto del cron se genera DENTRO de la migración en el Vault y
│                      la ruta lo lee por RPC: cero variables que copiar. Se avisa por un
│                      camino que no sea el caído (WhatsApp desde el número de la
│                      plataforma, campana, franja para TODO el equipo y una pantalla con
│                      los pasos), cada intento registrado. El error del envío
│                      («has not been registered») revisa ese tenant en el momento, y
│                      reconectar también. La pausa a mano vive donde reconectar la
│                      borra sola. Gotcha que casi se escapa: una caída de prueba
│                      tocando la base a mano hace que el primer cron real mande un
│                      «volvió» verdadero; se prueba con dependencias inyectadas y se
│                      limpia. Más: "desde" miente en el primer chequeo —«lo
│                      detectamos»—, el valor nuevo de un enum va solo en su migración,
│                      y el preview puede no tener las variables de producción).
│                      Tier 65 — El texto que no se copia, se elige (1, capturada
│                      2026-10-24 de la descripción tal cual de una clínica en el bot
│                      del CRM):
│                      texto-literal-por-marcador (⭐ cross-project: cuando un negocio
│                      pide que el bot mande SU texto tal cual —la descripción de un
│                      servicio, "como copy paste"—, pedirle al modelo que lo copie no
│                      alcanza: lo resume porque el prompt del autor dice "con tus
│                      palabras", y aunque lo copie, la limpieza de cada burbuja le saca
│                      los dos puntos, el partidor lo corta en burbujas de 220 y el
│                      recortador acorta lo que pasa de 660. El modelo ELIGE: pone
│                      `[FICHA:ref]` (8 caracteres del id, alargados si chocan) y el
│                      código pega el texto exacto en su propio mensaje, sin limpieza ni
│                      partidor y sin contar para el tope. Las que no salen —de otro
│                      negocio, de más, repetidas— se sacan ANTES de la memoria, que
│                      guarda el marcador y no el texto: así el modelo ve qué mandó y no
│                      aprende a pegar a mano. Nunca deja el mensaje vacío, y lo de más
│                      de 4096 se corta entre párrafos. Lo que enseñó medir con el modelo
│                      real (5 corridas, US$1,34): con la nota sola, la pregunta por el
│                      precio de una VARIANTE dentro del texto se contaba con palabras; el
│                      recordatorio al final lo arregló, pero sin repetir la excepción de
│                      la pregunta general mandó una ficha antes de que la persona
│                      eligiera. Una regla final sin sus excepciones las anula. La
│                      medición no aplica las reglas de estilo a las fichas y verifica
│                      que cada una llegó igual al catálogo: 10 de 10).
│                      Tier 66 — Quién vigila al vigilante (1, capturada 2026-10-24
│                      del vigilante del sistema del CRM):
│                      vigilancia-cruzada-dos-testigos (⭐ cross-project: en octubre
│                      el sistema se cayó tres veces y ninguna avisó —disco lleno con la
│                      base en solo lectura 11,5 h, Vercel apagado por un cobro 1 h 20,
│                      tope de gasto de Anthropic 2 h— porque lo que tenía que avisar
│                      vivía adentro de lo que se cayó: pg_cron ESCRIBE para correr, y
│                      el cron de Vercel vive en Vercel. Un vigilante no puede vivir en
│                      el dominio de falla que vigila: dos testigos en lados opuestos
│                      que se miran entre sí —un Edge Function despertado por pg_cron
│                      mira la app, el bot y el saldo del proveedor; un cron de Vercel
│                      mira la base con una ESCRITURA de prueba, porque en solo lectura
│                      las lecturas siguen andando—. Lo no-obvio: deduplicar SIN estado
│                      cuando el estado es lo caído (ventanas fijas de reloj: a lo sumo
│                      2 avisos por hora, el primero en menos de 30 min), inferir la
│                      vuelta de un hueco en el latido sin confundir el hueco de Vercel
│                      con el de la base, avisar con UNA respuesta en respaldo porque el
│                      modelo de respaldo tapa la caída del principal, generar el
│                      secreto del cron dentro del Vault, desplegar la función ANTES de
│                      la migración que arranca el cron, y no escribir de memoria el
│                      identificador del proyecto: la primera versión lo traía
│                      inventado y el cron habría llamado a la nada sin un error).
│                      Tier 67 — La factura que no se mueve (1, capturada 2026-10-24
│                      del sistema de operación de una clínica):
│                      comisiones-por-quincena-y-pagos-fijos (⭐ cross-project: el
│                      cliente paga comisiones el 15 y el 28 con factura, y cada
│                      pago se comisiona en la quincena en que ENTRÓ. El calendario
│                      es un dato que el cliente edita en Finanzas, no código: día
│                      de pago y de corte, corte mayor que pago ⇒ mes siguiente, el
│                      31 cae en el último día. UNA función decide la factura de
│                      una fecha y un trigger GUARDA el resultado en la comisión
│                      —si la pantalla recalcula con el calendario de hoy, reescribe
│                      facturas ya pagadas—. Lo que llega tarde salta a la próxima
│                      factura abierta y nunca cambia el total de una ya subida; el
│                      grupo sigue cerrado aunque algo pase a revisión (mirar
│                      `estado_previo`), y se recalcula también al cambiar de
│                      persona y al aprobarse tarde. Pagos fijos de la empresa
│                      (egreso) o de una persona (fila `tipo='fijo'` que se factura
│                      con sus comisiones; el sueldo en planilla es de la empresa,
│                      o se cuenta dos veces), con días o «en cada fecha de pago»,
│                      meses, «desde» y modo. Lo caro fueron los cuatro bugs que
│                      dos revisiones encontraron antes de publicar y ninguna prueba
│                      feliz veía: un índice por MES heredado que anotaba solo el
│                      15 de un fijo «15 y 30»; un barrido que miraba 60 días atrás
│                      con la configuración de HOY —se arregla con un avance por
│                      fijo, nada hacia atrás—; «en cada fecha de pago» contado por
│                      fecha y no por período, que al pasar del 28 al 30 el día 29
│                      dejaba DOS bases en la factura del 30, o ninguno al revés; y
│                      editar un fijo que no corregía la línea ya vencida sin pagar.
│                      Trae `referencia.sql` generalizado, «hoy» inyectable con un
│                      setting local a la transacción para probar «el 29 de
│                      octubre» cualquier día, y la lista de pruebas con su control
│                      negativo).
│                      Tier 68 — Lo que no entra en la URL (1 extensión, capturada
│                      2026-10-24 del bloque de arreglos del CRM):
│                      lectura-cortada-por-max-rows suma el TERCER CASO (⭐
│                      cross-project). `.in()` también va en la URL en una ESCRITURA:
│                      «Seleccionar todo» + etiquetar con más de ~350 contactos
│                      fallaba entera —medido: 350 uuid pasan, 400 «fetch failed»,
│                      1.000 «Bad Request»—; se arregla con `enTandas` (200, EN ORDEN,
│                      corta en la primera falla y devuelve lo aplicado) y una prueba
│                      que exige tanda ≤ 350. Y un hilo se lee desde lo ÚLTIMO: el chat
│                      pedía los mensajes ascendentes sin techo y mostraba los 1.000
│                      más viejos; nadie lo vio hasta que una importación de historial
│                      llevó un chat a 4.841 de una vez y se abría en junio. Desc +
│                      techo + reverse, no `leerTodo`. Regla: antes de importar,
│                      revisá las lecturas por entidad que asumen «pocas filas».
│                      Tier 69 — La ronda del 15/10 del CRM de Josué (3 nuevas + 3
│                      extensiones, capturadas 2026-10-24/25, JRM-78 a JRM-84):
│                      paginar-lista-en-servidor (⭐ la continuación del tope de
│                      1000: la lista mandaba 4,2 MB por visita y el kanban pintaba
│                      111.074 elementos; medir peso, lectura y pintado por
│                      separado, vista SQL con security_invoker, UNA
│                      implementación de filtrar/ordenar, trampas de PostgREST y
│                      medir CON la RLS) + pantalla-se-actualiza-sola (el cliente
│                      recargaba «constantemente»: router.refresh() al volver a la
│                      pestaña y cada minuto con freno por inactividad, solo en
│                      pantallas auditadas; la alternativa barata a realtime) +
│                      historial-importaciones-deshacer (deshacer CUALQUIER
│                      importación, también lo que «completar» rellenó: el lote se
│                      registra antes de escribir y no se le cree al navegador,
│                      «completar» devuelve lo que cambió con un CTE `antes … for
│                      update`, y `reverted_at` para no vaciar lo que puso OTRO
│                      lote al deshacer dos veces). Extensiones:
│                      revocar-execute-incluye-public (2º caso: un RPC que ESCRIBE,
│                      invoker en vez de definer, rollback por rol y dos hallazgos
│                      falsos de revisión), boton-llamar-softphone-vs-telefono (2º
│                      caso: elegir Zoiper/WhatsApp/Zoom; `wa.me` sin código de país
│                      no abría para el 60 % de la base; en Windows `callto:` se
│                      asigna a mano) y refrescar-vista-server-tras-mutacion-cliente
│                      (matiz: router.refresh() sí lee lo último; para cambios de
│                      otros, realtime o refresco acotado). Y se ubicó en el índice
│                      comisiones-por-quincena-y-pagos-fijos, que había quedado fuera.
│                      Tier 70 — Cómo salió la cita (1, capturada 2026-10-25 del
│                      CRM de Josué): resultado-de-cita-y-asistencia (⭐ las citas
│                      pasadas no se veían en ninguna pantalla y el "Ya lo hice"
│                      escribía en el lead y no en la cita. 🔴 Un trigger viejo
│                      convertía CUALQUIER actividad en "último contacto = ahora":
│                      marcar "No asistió" habría dejado 49 leads "contactados
│                      hoy". "Sin marcar" se deriva; marcar es UNA transacción que
│                      no pisa lo que marcó otro, deshace con el contacto previo y
│                      hace upsert de la actividad; asistencia = realizadas ÷
│                      (realizadas + no asistió), "sin datos" y no 0 %; el no-show
│                      PROPONE reagendar; el mes en la zona del negocio).
│                      Tier 71 — La agenda que ofrece lo que de verdad está libre (1,
│                      capturada 2026-10-27 de la fase 1 de la agenda propia del CRM):
│                      motor-de-horarios-libres (⭐ cross-project: el motor tipo
│                      Calendly como función PURA que usan la página, el bot y la
│                      vista previa —listar y validar con la MISMA función, el error
│                      abierto de Cal.diy (#29729)—. Rangos con precedencia día
│                      especial > feriado > semana, franjas pegadas que cruzan la
│                      medianoche, días propios del servicio CRUZADOS con los de quien
│                      atiende, márgenes que agrandan lo ocupado y no el borde del
│                      horario, grilla alineada a la hora en punto en la zona del
│                      NEGOCIO, cupos que comparten el inicio y ocupan los que se le
│                      pisan, límite diario como bloque ocupado, ventana medida por el
│                      inicio y ±2 días de colchón para la zona del cliente. Feriados
│                      de Costa Rica en código (fijos + Pascua) y no en una tabla que
│                      hay que recargar cada diciembre. Base con FK compuestas por
│                      agency_id y `on delete set null (columna)`. Trae el motor, las
│                      52 pruebas (los casos que REA OS midió en Calendly) y el
│                      esquema en `assets/`, listos para copiar).
│                      **Apéndice 2026-11-04:** el aviso mínimo protege a quien
│                      atiende: aviso propio por persona, manda el más largo, y una
│                      regla pura para la hora escrita a mano —a uno mismo advierte,
│                      a otra persona no deja, validado en el servidor—. Suma 25
│                      pruebas y 5 gotchas, como el «Guardar» que reescribía la
│                      semana de otra persona.
│                      Tier 72 — Quién gana la hora (1, capturada 2026-10-27 de la
│                      fase 2 de la agenda propia del CRM):
│                      reservar-sin-pisarse-pagina-publica (⭐ cross-project: la
│                      página para que un cliente reserve solo, sin cuenta, y el
│                      link para mover o cancelar. El reparto que la hace robusta:
│                      el MOTOR decide qué se ofrece y vuelve a correr antes de
│                      reservar; la BASE decide quién gana, con candado por servicio
│                      y por cada candidato ORDENADO POR ID —dos reservas no se
│                      traban— y revisando bajo el candado choques, cupo y límite del
│                      día; lo que no cambia entre las dos no se repite en SQL. Token
│                      de 32 bytes guardado como sha256, respuestas con su pregunta
│                      copiada, márgenes congelados, antibot sin cuentas (trampa,
│                      tiempo mínimo, HMAC de la IP, tope por WhatsApp), contacto
│                      con y sin `+` sin pisar nada y avisos en `after` anotados en
│                      la cita. Probada con el bloque que aborta y una carrera real
│                      de 7 rondas —el ganador tiene que cambiar o no hubo carrera—.
│                      Los 5 gotchas que solo salieron probando: el CHECK de la
│                      campana sin el destino nuevo, el contacto que nacía sin
│                      estado, un alias de tabla igual a una variable %rowtype en
│                      plpgsql, la llave de Resend que no estaba en Vercel y los
│                      clics que no llegan con el panel del navegador oculto).
│                      Tier 73 — El aviso que no se cuelga de otro motor (1, capturada
│                      2026-10-27 de la fase 4 de la agenda propia del CRM):
│                      recordatorios-de-cita-sin-el-motor-de-seguimientos (⭐
│                      cross-project: avisarle a la persona antes de su cita, 1 día y 3
│                      horas antes o lo que el negocio elija, cuando el proyecto YA
│                      tiene un motor de mensajes programados. El plan decía colgarlos
│                      de `followups` con 3 excepciones; leyendo el barrido VIVO eran
│                      5, y una invisible: con flujo e inscripción en null,
│                      `coalesce(null,null) is not distinct from` daba TRUE y un
│                      recordatorio se cancelaba contra un seguimiento manual del mismo
│                      contacto. Regla: más de una excepción en el motor viejo = barrido
│                      propio que se VE igual en la pantalla. La decisión es pura con
│                      el reloj inyectado (nada antes de las 7:00, la reservada tarde
│                      no recibe el que ya pasó, más de 2 h de atraso no sale, uno por
│                      vez); se anota ANTES de mandar con UNIQUE (cita, minutos, hora
│                      de la cita) y al mandar se relee la cita viva. Un link por
│                      mensaje: el token solo existe al mandarlo, así que cada
│                      recordatorio lleva el suyo con la huella en una tabla aparte y
│                      el de la confirmación sigue andando. Gotchas reales: la fecha
│                      termina en «a. m.» y la plantilla sigue con «.» —«10:00 a. m..»—,
│                      se arregla sacándole el punto al parámetro sin pedir otra
│                      plantilla; un trigger que baja `nombre_confirmado` si cambia el
│                      nombre sin sesión pide dos updates; Postgres no acepta `{1,512}`
│                      en una regex. Probada de punta a punta sin esperar horas: cita a
│                      «ahora + 1 h 7 min» con una regla de 1 hora y la ruta llamada a
│                      mano con el secreto del Vault).
│                      Tier 74 — A quién le toca la cita (1 extensión, capturada
│                      2026-10-28 de las mejoras de la agenda propia del CRM):
│                      reservar-sin-pisarse-pagina-publica suma
│                      `link-por-persona-y-reparto.md` (⭐ cross-project: un link por
│                      persona como en Calendly —solo sus horarios, la cita queda
│                      pedida a ella y al moverla no puede pasar a otro— y el reparto
│                      «parejo» DENTRO de la función con candado, contando solo lo que
│                      repartió el sistema en 30 días: si el servidor cuenta, dos
│                      reservas a la vez eligen a la misma persona; carrera de 10 en
│                      paralelo → 5/5. Al mover, primero quien ya la tiene: la función
│                      vieja pasaba la cita al primero libre sin que nadie lo pidiera.
│                      Sumarle un parámetro a una función que ya llama producción crea
│                      una SEGUNDA firma y PostgREST no sabe a cuál llamar: drop de la
│                      vieja + default + revoke en la misma migración. La cita a mano
│                      que avisa con una columna de tres valores —true, false, null
│                      para lo viejo— porque backfillear en cualquiera de los dos
│                      rompía algo. Gotcha: la carrera con Google conectado invita a
│                      los correos de prueba).
│                      Tier 75 — Salir en Google (1, capturada 2026-10-28 en
│                      Mueblería Pérez Luna, todo en producción):
│                      seo-local-y-search-console (⭐ cross-project: cuando el
│                      dueño pregunta "¿cómo salimos primeros?", en la búsqueda
│                      local manda la ficha de Google Maps y las reseñas, no la
│                      web — decirlo en la primera respuesta. En el código: la
│                      copia vieja en *.vercel.app se declaraba canónica y
│                      competía con el dominio propio → 308 por host primero en
│                      redirects() (escape `\\.` en el .mjs; el deploy del proyecto
│                      viejo queda BLOCKED en Hobby si el commit no es del dueño →
│                      deploy por API con gitSource). Títulos con lo que se busca
│                      (tipo + material + ciudad, marca al final, ≤60) y el
│                      producto con su categoría solo si el nombre no dice qué es
│                      (singular por palabra: «Recibidores»→«recibidor»). "Un solo
│                      H1" es por página, no por sitio. Search Console con la
│                      cuenta del cliente, propiedad de Dominio, TXT NUEVO sin
│                      tocar el SPF, sitemap con URL completa —«Couldn't fetch»
│                      es normal al principio—, test en vivo y pedir indexar
│                      inicio y catálogo. Analytics mide, no posiciona, y usa
│                      cookies: va con el aviso de privacidad).
│                      Tier 76 — El formulario que escribe en el contacto (1, capturada
│                      2026-10-28 de los formularios por servicio de la agenda propia del CRM,
│                      PR #465, migración 0167):
│                      formulario-que-escribe-en-el-contacto (⭐ cross-project: formularios tipo
│                      Calendly por servicio —texto, párrafo, una opción, lista, varias opciones,
│                      número, correo, teléfono, fecha, sí o no— cuyas respuestas quedan en el
│                      contacto, en un campo fijo de la ficha (cumpleaños) o en un campo propio
│                      del negocio. Lo primero es buscar si ya existen campos por negocio: había
│                      DOS sistemas, uno heredado y vacío y el que llena el bot con 2.085 valores;
│                      se usó el que vive, un tercero habría dejado tres verdades. El destino lo
│                      decide la base y nunca el navegador: la página pública ni lo recibe, el
│                      servidor arma `answers` con `pregunta_id` + `valor` tipado y un trigger
│                      AFTER INSERT en la cita lee la pregunta por id dentro del negocio y del
│                      servicio, con FK compuesta `(field_def_id, agency_id)` que impide apuntar al
│                      campo de otro negocio. Misma transacción que la reserva, pero cada respuesta
│                      en su propio bloque con `raise warning`: lo que no encaja se saltea y la
│                      cita nunca falla por el dato; vacío no borra. El origen del dato lo pone la
│                      base: el bot hace `upsert on conflict` sin mandar `origen`, así que un
│                      'reserva' viejo quedaba pegado aunque el bot cambiara el valor; trigger
│                      BEFORE que fuerza 'bot' salvo la marca `set_config(..., true)` del trigger
│                      de la reserva, apagada también en el `exception`. Compatibilidad
│                      pregunta→campo como función pura compartida por editor y servidor —un enum
│                      solo si TODAS las opciones están en el campo— y el campo nuevo nace con
│                      `bot_extrae = false` para que crear una pregunta no cambie al bot. Las 4
│                      decisiones de producto se llevaron con un contacto con nombre y qué ve el
│                      equipo, no en abstracto. Una fecha es un día: `new Date('1990-03-15')` en
│                      UTC-6 mostraba el día anterior y rompía la hidratación; se formatea a mano.
│                      Probada con el bloque que aborta —21 comprobaciones y control negativo— y de
│                      punta a punta a 375 px, con `google_invitado=false` antes de borrar la cita
│                      de prueba).
│                      Tier 77 — El aviso que llega con el sistema cerrado (1, capturada
│                      2026-10-28 de los avisos push del CRM, PRs #467 y #471, migración
│                      0168): avisos-push-pwa-sin-app-de-tienda (⭐ cross-project: que el
│                      celular avise —un cliente escribió, un pase al equipo— con el sistema
│                      CERRADO y sin publicar una app: manifest + service worker que solo
│                      dibuja + Web Push con VAPID. Una tabla de dispositivos con RLS de
│                      lectura propia y alta/baja por server action con el usuario de la
│                      sesión; un trigger POR SENTENCIA sobre las notificaciones que junta
│                      los ids con dispositivo y hace UN `net.http_post` con `exception when
│                      others`, para que el push nunca tumbe la notificación; la ruta
│                      protegida con un secreto que la migración genera en el Vault; 404/410
│                      borra la suscripción. Lo que solo mostraron los celulares reales: el
│                      navegador de Xiaomi se anota y FCM responde 201, pero el aviso nunca
│                      aparece —con Chrome sí—; en iPhone solo instalado desde Safari en la
│                      pantalla de inicio, iOS 16.4+, y el permiso con un toque; el filtro de
│                      «ya lo está mirando» se comía el aviso de prueba —que se pide justo
│                      con el sistema abierto— y Safari revoca el permiso si no se muestra
│                      nada; cada suscripción es de la cuenta que inició sesión en ese
│                      navegador, así que salir la da de baja y otra cuenta la suelta;
│                      `/sw.js` y el manifest tienen que pasar sin sesión por el middleware,
│                      y `/sw.js` sin caché. "FCM respondió 201" no es "le llegó": la prueba
│                      que vale es con el sistema cerrado, tocando el aviso. Código real en
│                      `assets/`).
│                      Tier 78 — Dos personas, una sola cita (1, capturada 2026-10-28 de la
                      capacitación «Todos juntos» de la agenda propia del CRM, PR #474,
                      migración 0169): citas-colectivas-todos-juntos (⭐ cross-project: un
                      servicio que dan varias personas A LA VEZ y una clienta que suma
                      invitados por correo. Un tercer modo de reparto `'juntos'`: el primero
                      del equipo sigue en las columnas de siempre y una tabla aparte guarda
                      SOLO a los demás, así todo lo que ya lee la cita sigue andando y una
                      cita de una persona no tiene filas nuevas. «Libre» en UNA función
                      extraída sin cambios —comparada con la vieja en 11.524 medias horas, 0
                      diferencias—, candados en el mismo orden global, y la carrera probada
                      con salas: 10 en paralelo → 1. Trampas medidas: el límite del día
                      contaba la colectiva una vez por persona y la base una; en Google
                      `extendedProperties.private` no llega a la copia del invitado (hay
                      que poner `shared` también o el compañero cuenta la cita dos veces); y
                      la crítica que halló la revisión: si quien tiene el evento sale de la
                      cita, mudarlo de calendario le manda al cliente «Evento cancelado» con
                      la cita viva —el evento se queda con quien lo tiene—. Más: pedir el
                      Meet sobre un evento que ya tiene sala crea otra, la función de la CHECK
                      de invitados NO se revoca, tope de reservas con invitados por
                      dispositivo porque cada uno es una invitación desde la cuenta del
                      equipo, y «Sacar de la cita» guarda solo el equipo. Incluye «Cuándo NO
                      usar esto»: con un recurso por cita alcanza para el 95 % de los
                      negocios).
                      Tier 79 — Lo que se cae por partes (2 nuevas + 2 apéndices, capturadas
                      2026-11-02 de la caída del proveedor secundario de un CRM con bot de
                      WhatsApp y del orden de columnas que frenaba al analista):
                      dependencia-secundaria-que-cae-en-silencio (⭐ cross-project: el bot
                      conversa con un proveedor, pero el analista de cada mensaje, los
                      audios, las fotos, los PDF y el respaldo cuelgan de OTRO, y se acabó
                      su crédito (`429 insufficient_quota`). 848 de 848 análisis fallaron
                      4 días en 288 conversaciones de 4 negocios y lo avisaron los
                      clientes: el vigilante miraba los turnos del bot, que seguía
                      contestando, y el respaldo vivía en la misma cuenta, así que parecía
                      redundancia y no lo era; además el registro guardaba solo
                      `modelo_http` y el motivo real estaba en los logs de la plataforma.
                      Trae el inventario proveedor × proceso, la primera consulta
                      (`group by` día, estado y error en la tabla del proceso, antes de
                      tocar prompts), la alerta por proceso —ventana de una hora, 3 o más
                      fallados que superen a los buenos, «sin datos» es `null` y no cambia
                      el estado para no mandar un «ya volvió» falso de madrugada—, el
                      motivo guardado y traducido, y la recuperación: el cursor no avanza
                      si falla, así que las conversaciones que reciben otro mensaje se
                      ponen al día solas y las demás quedan viejas para siempre; plan sin
                      aplicar, 5 de prueba contra el historial y el resto con tope de
                      gasto y corte tras 3 fallos —279 bien, 0 fallados, US$1,38—, listar
                      antes qué dispara mover un estado y no correrla antes de arreglar lo
                      demás, o pisa un contacto marcado a mano) +
                      orden-visual-que-decide-el-motor (⭐ cross-project: en Configuración
                      el cliente ordena las columnas arrastrando, el código decía que
                      `position` era solo orden, y el analista solo mueve a posiciones
                      mayores con un estado reservado como barrera: tras arrastrar, desde
                      «Nuevo» solo se llegaba a «Cliente», sin ningún error. Medido: 606
                      contactos en «Nuevo» y 2 de 210 análisis movían un estado, contra 174
                      de 882 en un negocio con el orden normal. Se halló comparando la
                      tasa contra otro negocio y llamando a la función REAL que calcula
                      las opciones, no sospechando del prompt: el modelo decía «sin
                      cambio» porque de verdad no tenía opciones. Prueba en memoria con el
                      orden natural: 9 de 12; corrección con re-análisis que necesitó
                      `ignorarCursor` y `--solo-estado` para no duplicar notas —405
                      analizados, 0 fallados, US$1,72, «Nuevo» de 606 a 410—. Un campo
                      cosmético para el cliente y regla para el motor es un contrato
                      escondido: se avisa en pantalla con la misma regla del motor, o el
                      motor deja de depender de eso).
                      **Apéndices:** cargar-prompt-al-motor suma que al sacar una regla de
                      un prompt ya cargado se mide contra la versión anterior Y en el caso
                      contrario —sacar el corte de «hoy» a las 4 empeoró fuera de horario,
                      de 3 de 6 a 6 de 6 promesas, porque los ejemplos del prompt decían
                      «hoy mismo»—, la trampa del tope de 400 caracteres de
                      `instruccion_al_pasar` que el motor corta en silencio con `.slice`, y
                      que lo que funcionó fue una frase en `reglas_finales`; y
                      vigilancia-cruzada-dos-testigos aclara que dos testigos vigilan lo
                      que se cae entero y lo que se cae por partes necesita mirar el
                      resultado de cada proceso.
                      Tier 80 — El link que se gasta solo (1 nueva + 1 corrección, capturadas
                      2026-11-02 de una invitación que nadie pudo usar en un CRM):
                      link-gastado-por-antivirus (⭐ cross-project: el antivirus de un correo
                      corporativo abre los links antes que la persona. Medido con Safe Links de
                      Microsoft 365: la invitación salió, a los 53 s el antivirus la abrió y
                      canjeó el token, y 4 s después la persona vio «El enlace venció», y tres
                      veces más. Sin una línea roja. Lo que engaña: `token_hash` + `verifyOtp`
                      arregla los links entre dispositivos, no esto, porque un GET que canjea
                      se gasta igual. Y no termina en el link: la cuenta queda confirmada, con
                      «último acceso» y sin contraseña, así que el botón de reenviar
                      desaparece, y Supabase rechaza otra invitación porque la cuenta «ya
                      existe». Trae el diagnóstico en 2 minutos, el GET que redirige y el POST
                      de un botón que canjea —que se apaga al primer toque, sin auto-submit y
                      con 303—, la señal correcta de quién puede entrar (sin contraseña ni otro
                      proveedor, en una función cerrada también a PUBLIC), qué correo reenviarle
                      a cada uno y cómo probarlo imitando al antivirus con `curl`, con token
                      inventado en producción y con uno real como control negativo. Dice qué
                      quedó sin medir: la secuencia con el antivirus de verdad).
                      **Corrección:** setup-correo-auth-saas daba por resueltos los scanners con
                      `token_hash` y mandaba canjear en el GET: es lo que causó este caso. Ahora
                      manda el POST del botón y suma la prueba con `curl`.
                      Tier 81 — La guía que acompaña sobre la pantalla real (2
                      nuevas + 1 extensión, capturadas 2026-11-03 de la tanda 2
                      de la guía interactiva de un sistema de clínica):
                      guia-interactiva-sobre-pantallas-reales (⭐ cross-project:
                      un sistema que ACOMPAÑA —marca el botón real y avanza
                      cuando la persona lo toca— en vez de un manual que nadie
                      abre. El recorrido es un DATO (tarea, pasos, señal de
                      "listo") y el motor es puro; tres niveles: acompaña, lleva
                      —una pregunta, no se anota como hecha— y explica.
                      Prohibido avanzar porque "algo aparece en pantalla"
                      —miente con esqueletos de carga—: solo ruta, campo, hecho
                      o manual. Lo caro no fue el motor sino que un recorrido
                      MIENTE sin avisar: se renombra un botón y el anillo no se
                      dibuja; el texto promete "pasa a Llamado" y la fila
                      desaparece. Trae la batería que lee el código, cada regla
                      con su control negativo —ancla en su archivo Y en la
                      pantalla de la ruta siguiendo los imports de la page,
                      nombres entre « » que existen, roles que ven la pantalla,
                      hechos que se publican—, la revisión que ninguna prueba
                      hace (textos que afirman lo que la guía no vio, filtros
                      que «Siguiente» no aplica, pasos que se traban), dos
                      pasadas con la segunda SOLO sobre los arreglos, y el
                      barrido en navegador real con tres scripts: por rol y con
                      cuenta de PRUEBA, [n, visibles] por ancla —FALTA, OCULTA,
                      x2— y los gotchas que hacen mentir al informe) +
                      guia-pasos-dentro-de-ventanas (⭐ casi todas las tareas
                      que pasan por una ventana se rompían y ninguna prueba lo
                      veía: el panel quedaba DEBAJO del fondo y tocarlo cerraba
                      la ventana y borraba lo escrito, un paso `campo` adentro
                      se trababa si la persona cancelaba —no tiene «Siguiente»—
                      y el texto mandaba a mirar lo que la ventana tapa. El
                      patrón: la ventana se explica ANTES de abrirla —el paso
                      que la abre lleva todo lo de adentro y se cumple con
                      `alTocar` sobre el BOTÓN, no la tarjeta; el siguiente
                      describe lo que se ve con la ventana cerrada—. `volverSi`
                      dice "si el botón que abre esto está en la página, se
                      cerró": un modal o un editor que carga lo dejan a la
                      vista y la guía retrocede con la ventana abierta
                      —regresión real que metió el arreglo de la primera
                      revisión, confirmada en un navegador y no por opinión—.
                      Sí valen `campo` y `volverSi` en un formulario que
                      reemplaza al botón). **Extensión:**
                      worktree-para-no-pisar-el-checkout suma el apéndice de
                      repartir trabajo entre varios ayudantes: aflojar las
                      pruebas compartidas UNA vez antes de repartir, cada
                      ayudante en archivos propios, y borrar una copia enlazada
                      sin vaciar el `node_modules` de la principal
                      —`git worktree remove --force` entra por el enlace—:
                      primero se quita el enlace, se comprueba, y recién ahí
                      el remove.
                      Tier 82 — La cotización que no promete de más (1, capturada 2026-11-03
                      de dos cotizaciones reales del CRM hechas el mismo día):
                      cotizar-crm-desde-llamada (de la transcripción a un PDF con la marca, listo
                      para que el founder lo revise. El generador vive en el repo privado de PM;
                      esto es lo que no está ahí. "Es lo único que tenemos" suele ser falso: el
                      nombre sale del CRM, la razón social del pie del sitio y el número de líneas
                      del chat con el bot. El precio sale de lo que dijo el founder, nunca de otra
                      cotización: dos del mismo día trataban distinto el primer mes. Cada promesa
                      se cruza con el código vivo en cuatro estados —existe, a medias, espera a un
                      tercero, no existe—, porque una demo hace que todo parezca terminado, y a
                      veces el founder dice "eso no está" y ya existía. Incluye mirar el permiso,
                      nombrar en "No incluye" lo que se dejó para después, poner borde a las
                      adaptaciones y declarar lo que contradice a los Términos).
                      Tier 83 — El cliente que quedó a medias por el calendario de Meta (1
                      extensión, capturada 2026-11-04 de un alta por la solución de YCloud a fin
                      de mes): whatsapp-coexistencia-embedded-signup suma
                      bind-a-medias-cierre-de-meta.md (⭐ cross-project: el cliente termina el
                      flujo de Meta y falla solo el último paso del BSP, "cannot be moved onto a
                      credit line while the monthly billing close is running", subcode 1752358,
                      transitorio. Duró hasta el 2-4 del mes. Lo no obvio: los entrantes SÍ llegan
                      aunque el bind falle, y sin canal se descartan sin ningún error (111 en una
                      hora); se carga el canal con el bot apagado y `revisar_salud: false`, se
                      recupera lo perdido, y el bind se reintenta a mano sobre la misma WABA, SIN
                      un flujo nuevo. Antes del bind no hay ecos y enviar da "has not been
                      registered". Lo que no sirvió: reconectar durante el cierre, operar la WABA
                      con la app propia (Meta deja solo "Números de teléfono") y creerle a la
                      respuesta genérica de soporte: pedía IDR y reconectar, y el bind salió con la
                      cuenta en USD. Antes de pedirle a un cliente que borre su cuenta, se reintenta.
                      Se pierde lo que el negocio contestó desde el celular esos días, y
                      probablemente el historial viejo. Regla: no conectar por el BSP a fin de mes).
                      Tier 84 — El contenido que llega después (1 extensión, capturada 2026-11-05
                      del «Hola» de prueba que el CRM mostró como aviso de anuncio):
                      primer-contacto-sin-texto suma el apéndice (⭐ cross-project: desde el 27-10
                      YCloud reenvía el contenido de un 131060 segundos después, con el MISMO
                      wamid; la tabla única por wamid lo descartaba como reintento sin un error:
                      126 de 126 perdidos, mediana 7,7 s, 118 con el anuncio real. Convertir la
                      fila del aviso en vez de insertar —también en la carrera del 23505—, el
                      orden inverso no convierte nada, el preview a mano porque el trigger corre
                      solo en el INSERT, la atribución inferida reemplazada por la real, dos
                      turnos de un mensaje con una sola respuesta, la memoria del bot que tenía
                      el texto del aviso como si lo hubiera dicho el lead, y la recuperación
                      desde el crudo con el mismo extractor del webhook).
                      Tier 85 — La ayuda que se encuentra (1, capturada 2026-11-20 del
                      rediseño de la Ayuda del CRM, PR #614): ayuda-que-se-encuentra (⭐
                      cross-project: el manual ya estaba adentro del producto, 275
                      artículos, y la gente igual no encontraba nada. «Se va a perder…
                      buscar algo se vuelve complicado». Primero, maquetas que FUNCIONAN
                      con los datos reales, en celular y computadora y en una sola página;
                      el founder no elige una, combina piezas. Después, cuatro piezas puras
                      en `assets/`: un buscador que perdona (sin relleno salvo que sea todo,
                      «no» no es relleno, sinónimos de la gente, raíz tosca, distancia de
                      edición con tope, n-1 palabras desde 3, «lo más parecido» avisado, la
                      mejor respuesta abierta con sus pasos); temas que espejan el menú, con
                      el tema DERIVADO de la pantalla; subsecciones curadas con una prueba
                      que obliga a ubicar cada artículo en una sola; y el «Mirá también»
                      como grafo, con los backlinks calculados (como el cerebro de Nexus OS)
                      y dibujado en abanico, no como madeja. Cada respuesta tiene su
                      dirección; «Volver» trae lo escrito gracias a un `?volver=` con lista
                      blanca de llaves. Gotchas: en un shell scrollea `<main>` y no la
                      ventana; container queries porque la barra lateral miente al
                      breakpoint; input con estado local y no de `useSearchParams`;
                      `setState` solo desde el ResizeObserver).
                      Tier 86 — El founder que no se pierde (1, capturada 2026-11-24 del
                      día de 6 puntos urgentes del CRM): coordinar-sesiones-registro-unico
                      (⭐ cross-project: varias sesiones hijas en paralelo y un founder que
                      pierde el hilo cuando le llega una decisión antes de contestar la otra.
                      Un registro único `progreso-AAAA-MM-DD.md` excluido de git, con cada
                      punto y su estado; decisiones numeradas (D1, D2…) de a una, la más
                      vieja primero, repitiendo «D3: decidiste tal cosa» y guardando la cita;
                      lo menor lo decide el coordinador y lo anota; el reporte va en un
                      cuadrito con íconos + «Te toca» (una sola cosa) + «Hecho»; las hijas no
                      le escriben al founder. Gotchas: el mensaje a una hija que trabaja queda
                      en cola —si vuelve a pedir un OK ya dado, se reenvía con la cita—; mirar
                      el diff antes de pasar a la Cola, no el reporte; probar pantallas con el
                      usuario de prueba local en vez de pedir login. Hans: «así me encanta
                      trabajar»).
│                      Tier 87 — La IA que entra a tu sistema (3, capturadas 2026-12-10 del
│                      conector MCP del CRM, en producción): conector-mcp-para-tu-saas (⭐
│                      cross-project: que el equipo use tu SaaS desde Claude con OAuth de
│                      Supabase sin que el token sirva fuera del conector —tres anillos: app
│                      que lo rechaza, rol sin permisos puesto por un hook y políticas
│                      restrictivas—; consentimiento que nunca guarda el permiso, porque si
│                      no Supabase aprueba solo; revocar por la fecha de la SESIÓN y no por
│                      el iat; frenar las funciones definer; 36 pruebas de punta a punta
│                      cazaron lo que las unitarias no) · escritura-por-ia-sin-aprobaciones
│                      (⭐ la cola de aprobaciones resultó tediosa a los dos días: todo entra
│                      directo con historial, Deshacer, aviso y topes; md5 de origen bajo
│                      candado para no pisar; permisos por persona; secretos nunca) ·
│                      candado-revisado-que-apaga (una consulta que devuelve los huecos,
│                      corre cada hora y APAGA la función; la corre cada ensayo; «RLS sin
│                      políticas» no le alcanza —así apagó el conector 10 minutos después de
│                      un merge—).
│                      Tier 88 — El mensaje que se queda en «Enviando» (1):
│                      envios-que-sobreviven-al-deploy (⭐ cross-project: cada deploy cambia
│                      el id de las server actions y la pestaña vieja falla callada —135
│                      mensajes en cola en 7 negocios—; ruta estable, reclamo atómico,
│                      barrido por minuto, «Reintentar», aviso de versión nueva y Skew
│                      Protection).
│                      Tier 89 — Editar lo que está corriendo (1):
│                      cambiar-flujo-prendido-sin-mandar-atras (⭐ apagar «reiniciar si
│                      contesta» o alargar un retraso mandaba de golpe 71 mensajes; la marca
│                      de «ya salió» mira cualquier tanda, un trigger guarda el retraso
│                      anterior, la pantalla avisa y cada flujo puede excluir gente).
│                      Tier 90 — El robot que habla por el dueño (1):
│                      mensaje-automatico-no-es-persona (⭐ la bienvenida automática del
│                      celular callaba al bot en cientos de chats; se reconoce por hábito
│                      —texto repetido y pegado al cliente— y no por tiempo y largo; hábito
│                      a 10 s, reconocimiento hasta 60 s).
│                      Tier 91 — Lo que se calcula no se le pregunta al modelo (1):
│                      horario-lo-calcula-el-sistema (si el negocio está abierto sale del
│                      código; abierto no se le da la próxima apertura porque la copia;
│                      revisión de la burbuja que contradice, una sola vez y nunca mudo;
│                      medido abierto y cerrado: 6 de 13 antes, 0 de 26 después).
│                      Tier 92 — «Solo para uno», probado (1):
│                      cambio-opcional-que-no-toca-a-nadie (⭐ cross-project: foto antes y
│                      después byte a byte sobre todos los clientes, corrida A/A para lo que
│                      ya cambia solo y control negativo que debe dar muchas diferencias:
│                      3.467 de 3.467 idénticos, 824 con el filtro quitado).
│                      Tier 93 — Cuánto cuesta cada cliente (1):
│                      costo-real-de-ia-por-cliente (anotar el uso donde se llama, un trigger
│                      por mensaje cobrado en vez de sumar el crudo —de 4,6 s a 0,8 s—,
│                      precio solo del «entregado», crédito y servidores repartidos y lo
│                      estimado dicho como estimado).
│                      Tier 94 — A quién le toca (2): rutas-y-zonas-configurables-del-bot
│                      (según qué pide y de dónde es, a quién va, todo configurable; el
│                      modelo pasa el texto y el servidor resuelve sin adivinar nunca) ·
│                      bot-agenda-citas-en-el-chat (tres herramientas sobre la misma lectura
│                      y los mismos candados que la página pública; «por aprobar»; se subió
│                      apagado).
│                      Tier 95 — El rojo que se ignora (1): ci-sobre-deuda-que-no-se-ignora
│                      (bloquea tipos, pruebas y lint de lo tocado; la deuda vieja se cuenta
│                      en un job que no frena).
│                      Tier 96 — Probar el bot de verdad (1): probar-bot-con-escenarios (⭐
│                      un escenario inventado por regla dura del prompt, revisor automático de
│                      TODAS las respuestas con control negativo —trae el .py—, clasificar
│                      antes de arreglar y escalera config → prompt → código).
│                      Tier 97 — Marca y blindaje (2, en `.claude/skills/`, venían de las
│                      skills globales): marca-momentum (línea gráfica e isologo) y
│                      blindaje-cr (cláusulas de Costa Rica para propuestas y contratos).
│                      Extensiones de la cosecha 2026-12-10 (apéndices al final de cada una):
│                      coordinar-sesiones-registro-unico (reescrita con el método global),
│                      whatsapp-proactivo-a-staff, vigilar-proveedor-que-no-avisa,
│                      whatsapp-coexistencia-embedded-signup, coexistencia-leido-y-sin-leer,
│                      clasificar-por-lista-no-por-fallback, texto-literal-por-marcador,
│                      revisor-adversarial-para-decisiones-de-ia,
│                      dependencia-secundaria-que-cae-en-silencio,
│                      deploy-seguro-vercel-preview-prod, importacion-con-lote-deshacible,
│                      orden-visual-que-decide-el-motor, fuente-unica-derivar-de-hijos,
│                      distinguir-detenido-a-proposito-de-roto,
│                      bot-handoff-system-end-to-end, bot-multibubble-output-flow,
│                      manual-de-ayuda-dentro-del-producto,
│                      catalogo-multifuncional-por-preset, salida-a-crm-externo,
│                      setup-correo-auth-saas, worktree-para-no-pisar-el-checkout,
│                      git-footguns-de-sesion, ventana-con-direccion-propia.
                      Sin tier (estaban en disco y NO figuraban en el índice — detectadas
│                      2026-08-24 con el grep carpeta-por-carpeta que manda
│                      cosechas-en-paralelo-sin-pisarse): borrar-entidad-con-fk-no-action
│                      (borrar una entidad con FKs `NO ACTION`) ·
│                      firma-electronica-simple-con-validez-legal (sin comprar DocuSign) ·
│                      portar-el-diseno-no-interpretarlo ·
│                      rate-limit-en-memoria-no-existe-en-serverless ·
│                      service-role-con-cookies-fuga-de-pii (el cliente "admin" que filtra
│                      datos sin login) · supabase-storage-borra-en-silencio (y el índice
│                      único parcial que rompe a mitad) · elegir-la-cuenta-no-conectar-todas
│                      (2026-09-24; detectada fuera del índice el 2026-10-19 con el
│                      mismo grep: conectar por OAuth TODAS las cuentas que la persona
│                      administra metió 16 canales de cuatro clientes en un negocio).
│                      Tier 34 — Lo que el cliente nunca llenó (3 nuevas + 1
│                      extensión, capturadas 2026-08-28 construyendo y probando
│                      EN PRODUCCIÓN el onboarding del CRM):
│                      onboarding-cliente-en-el-producto (⭐ cross-project:
│                      mover el cuestionario que le pedís al cliente DESDE un
│                      Word mandado al grupo de WhatsApp HACIA adentro del
│                      producto. El síntoma que confirma que aplica: las
│                      carpetas de onboarding de tus clientes están VACÍAS —3
│                      de 3 en este proyecto— y el material que terminó
│                      cambiando el bot llegó meses después y suelto. Trae: el
│                      corte de 32 preguntas a 8 bloques por la regla "una
│                      pregunta que no tiene destino en el sistema sobra", las
│                      4 que nadie contesta si no se preguntan —precios y si el
│                      bot puede decirlos, qué NUNCA puede prometer, quién
│                      sigue cuando el bot corta CON su teléfono, y qué pasa
│                      DESPUÉS de que el cliente dice que sí—, una sola forma
│                      de respuesta para todo tipo de pregunta, y por qué
│                      SALTAR cuenta como contestar. Lo no obvio: el grabador
│                      del chat NO se reusa —exige Ogg/Opus porque lo pide Meta
│                      y por eso no se ofrece en iPhone, justo el cliente que
│                      más va a contestar por audio—; el aterrizaje necesita un
│                      `opened_at` propio porque "pendiente" significa "no
│                      contestó", no "no lo vio", y va en la base y no en el
│                      navegador o el que arrancó en el celular vuelve a ser
│                      recién llegado en la laptop; y la regla que decide a
│                      quién se le pide es SIN FILA = no se le muestra nada, sin
│                      backfill, para que los clientes viejos no vean un
│                      recordatorio de algo que nadie les pidió. Más los 4 bugs
│                      que salen sí o sí —los 4 aparecieron PROBANDO, ninguno
│                      compilando—: el cliente que YA tenía cuenta se queda sin
│                      ningún aviso porque el mensaje cuelga de "fijó la
│                      contraseña" y ese evento NO OCURRE; borrar deja los
│                      archivos; la fecha del cliente pisada por quien la mira;
│                      y guardar bloques que nadie tocó) +
│                      borrar-entidad-deja-sus-archivos (⭐ cross-project: las
│                      FK cascadean, el almacenamiento NO tiene FK. El DELETE
│                      limpia toda la base en un movimiento y se siente
│                      completo, pero los audios, las capturas y el logo del
│                      cliente quedan para siempre —y no es basura acumulada,
│                      es material privado de alguien a quien le dijiste que
│                      borraste su cuenta—. No se detecta porque la
│                      verificación natural es contar filas y da TODO EN CERO:
│                      medido borrando el cliente de prueba, base impecable y
│                      768 KB vivos en la carpeta de una agencia que ya no
│                      existía. Trae el recorrido de 2 niveles —en un
│                      almacenamiento de objetos las carpetas son prefijos y se
│                      distinguen por si traen id—, por qué va ANTES del DELETE
│                      —después no tenés de dónde sacar el id—, por qué es
│                      best-effort con conteo devuelto —un tercer nivel de
│                      carpetas no lo alcanza y el número es lo único que lo
│                      delata—, y el paso que casi nadie hace: probar el
│                      recorrido SIN borrar) +
│                      aviso-derivado-que-se-apaga-solo (⭐ cross-project:
│                      cuando piden "notificaciones para estar al tanto", NO
│                      crear una tabla con una columna `leido`: derivar el aviso
│                      de la señal que YA dice si el asunto está atendido. Con
│                      tabla propia, el estado del trabajo y el de la
│                      notificación son dos verdades que hay que sincronizar, y
│                      el día que alguien resuelva algo sin tocar su
│                      notificación la campana muestra trabajo ya hecho. El
│                      costo asumido: no hay historial. Lo no obvio y caro: el
│                      TRIGGER GENÉRICO de `updated_at` rompe la regla, porque
│                      esa fecha significa "el cliente tocó esto" y el trigger
│                      se dispara también con el sello de "yo lo miré" —o sea
│                      que mirar las respuestas quedaba registrado como si el
│                      cliente acabara de escribir—: cuando DOS ACTORES
│                      escriben la misma fila, `updated_at` automático deja de
│                      significar algo. Más: sellar "ya lo vi" donde de verdad
│                      se miró —una ficha que renderiza todas las pestañas lo
│                      apagaría sin que nadie lea—, y ponerlo donde la persona
│                      YA entra, textual del founder: "al panel admin casi no
│                      entro").
│                      **Extensión:** verificar-funcionamiento-end-to-end suma
│                      **cuando el que miente es TU CHEQUEO** — tres casos del
│                      mismo día, los tres con el código bien y la verificación
│                      mal: una función que devuelve FILAS dentro del `select`
│                      hace desaparecer la fila entera (reporté que no existía y
│                      existía); `now()` está CONGELADO dentro de una
│                      transacción, así que un test de ORDEN temporal no puede
│                      dar verdadero jamás; y —el peligroso, falso POSITIVO—
│                      medir una UI que nunca se hidrató: 8 bloques "sin
│                      desbordes" cuando en realidad los clics no hacían nada y
│                      se estaba midiendo solo el bloque ya abierto, con el
│                      delator de que los 8 daban resultados IDÉNTICOS y el
│                      control de abrir el login del propio proyecto para ver
│                      que tampoco reaccionaba. La regla: antes de creerle a una
│                      verificación, preguntá qué tendría que pasar para que
│                      FALLE — y hacé esa pregunta también cuando el resultado
│                      es el que esperabas.
│                      Las leen los agentes vía Read tool.
├── memory/
│   ├── orquestacion.md       Patrón de routing en lenguaje natural
│   └── frameworks/
│       └── hormozi.md        Síntesis de $100M Offers + Money Models + GOATed Ads.
│                             Biblia operativa de hormozi-strategist, saas-strategist,
│                             pain-discovery y las skills construir-oferta + evaluar-icp.
├── clients/                   UN cliente = UNA carpeta (comercial + técnico juntos).
│                              ⚠️ **Las carpetas de clientes NO se versionan** — este
│                              repo es público. Del árbol solo se commitean `README.md`
│                              (la convención) y `_plantilla/`; `clients/*` está en
│                              `.gitignore` desde 2026-08-22. Las carpetas reales viven
│                              solo en tu disco, con respaldo íntegro en el vault
│                              privado (`projects/_clientes-privado/`, 98 archivos).
│                              Por cliente: lo comercial (00-perfil, llamadas/,
│                              propuesta-y-contrato/, planning/, onboarding/,
│                              entregables/, marca-y-assets/) y lo técnico
│                              (architecture.md, prompts/ con sus `_compiled/`,
│                              test-prompts/ versionados v1→v4.x). No todas las
│                              subcarpetas son obligatorias: un lead puede tener solo
│                              la ficha, y un bot solo los prompts.
│                              ⚠️ Antes de tocar acá, LEER `clients/README.md` — el
│                              proceso de alta, la leyenda de estados y qué hacer si
│                              tu `clients/` desaparece tras un pull están ahí.
│                              El registro maestro (la tabla con sector, estado, valor,
│                              mant./mes) se mantiene LOCAL, no en el repo.
│                              (Hasta 2026-07-16 esto vivía partido en dos árboles por
│                              idioma —`clientes/` comercial y `clients/` técnico—; se
│                              unificaron. Si ves `clientes/` en algún lado, es viejo.)
├── inputs/repos-referencia/   10 repos de calidad como referencia para los agentes
├── templates/                 Plantillas reusables:
│   ├── onboarding/            el proceso de onboarding genérico que se le manda a
│   │                          CUALQUIER cliente (.docx + texto extraído). Reusable ⇒
│   │                          NO va bajo un cliente.
│   └── supabase-email-templates/  4 HTML de Auth parametrizados (confirm, magic-link,
│                                  reset-password, change-email). Reemplazar placeholders
│                                  {{PRODUCT_NAME}}, {{PRODUCT_TAGLINE}}, etc.
├── outputs/                   Entregables del template (vacío por defecto)
├── proyectos/                 ← Aquí viven los proyectos concretos (gitignored)
│   └── hookly/                  primer proyecto (repo independiente)
├── crm-v2/                    ← Momentum AI CRM (repo independiente, gitignored).
│                              Es el proyecto que produjo la mayoría de las skills
│                              de los Tiers 8→24. Su `memory/backlog.md` es la
│                              fuente de verdad de ESE proyecto, no de este.
├── .githooks/
│   └── pre-commit             Bloquea commits directos en main/master. NO viaja
│                              solo: cada clon corre UNA VEZ
│                              `git config core.hooksPath .githooks`.
│                              Ver skill `enforcement-con-hook-no-con-regla`.
├── CLAUDE.md                  Este archivo
├── README.md
└── .gitignore                 Incluye `proyectos/` y `crm-v2/` (subproyectos no se
                               versionan aquí)
```

## Versionado / GitHub

Este repo es la **plantilla**. Tiene su propio repo en GitHub: `claude-saas-template`.

**Cada subproyecto en `proyectos/`** es **otro repo independiente** de GitHub. El madre los IGNORA (vía `.gitignore`).

Esto permite:
- Versionar el template separado de los proyectos (mejoras al template no contaminan proyectos)
- Cada proyecto cliente/SaaS tiene su propio historial, permisos, deploys
- Si mañana clonas el madre en otra máquina, los subproyectos se clonan por separado

## Cómo trabajamos (filosofía aplicable a TODOS los proyectos)

### Modo de trabajo: orquestación en lenguaje natural

El usuario **NO usa slash commands**. Habla en lenguaje natural sobre lo que quiere lograr. El **orquestador** (`.claude/agents/orquestador.md` del template, o el específico del subproyecto si existe) detecta intención y enruta al recurso correcto.

Detalles en `memory/orquestacion.md`.

### Directriz permanente: capturar todo proceso como skill (regla del founder, 2026-05-21)

**Cada vez que logramos un proceso nuevo en este proyecto** (conectar dos sistemas, resolver una clase de bug, armar un pipeline end-to-end, definir una mecánica de UI), **inmediatamente capturarlo como skill** en `.claude/skills/` (si es slash command usable por Claude Code) o `.agent/skills/` (si es proceso que leen los agentes vía Read).

**Cuándo capturar (regla del 3 + regla del "primera vez no trivial"):**
- Lo hicimos ≥2 veces y se ve venir la tercera → capturar.
- Fue la primera vez pero el aprendizaje es no-obvio o cross-project → capturar igual.
- Resolvimos un bug en cascada y hay learning técnico replicable → capturar.

**Qué capturar:**
- Pasos repetibles (con variables claras), no narrativas.
- Gotchas y errores que ya cometimos (para no repetirlos).
- Output esperado y formato.
- Ejemplo concreto de input → output.

**Por qué importa (cita literal del founder):**
> "Va a ser muy importante para más adelante, todo eso replicarlo también en otros proyectos. Quedando bien en este, podemos documentarlo, crear skills para, en otros proyectos, nada más reutilizar esas skills y volver a recrear todo con mucha más facilidad."

**Meta-skill que rige el formato:** `.agent/skills/creador-de-skills/SKILL.md`.

**Cómo se invoca en sesión:** El founder NO escribe `/crear-skill`. Detectar proactivamente cuando un proceso califica y proponerle: *"esto ya califica para skill — la armo ahora?"*. Si dice sí, crear inmediatamente sin pedir más detalles (el contexto ya está en la sesión).

### El modelo se elige por tarea (regla del founder, 2026-10-28)

La regla completa, con su tabla, está en el `CLAUDE.md` global de Hans: «El modelo se elige por tarea».
Motivo: el 27-10 se fue el 19 % del límite semanal en un solo día. **La calidad que tenemos hoy no se
negocia:** se ahorra donde el modelo caro no suma, nunca entregando algo peor.

En este proyecto queda así:
- **Opus, esfuerzo alto:**
  - las migraciones con RLS, candados, `SECURITY DEFINER` o concurrencia, y su bloque que siempre aborta;
  - cargar o tocar el prompt del bot de un cliente, y su medición;
  - la seguridad;
  - un bug sin causa clara;
  - diseñar una fase;
  - la revisión final antes de mergear algo que llega a clientes.
- **Sonnet, esfuerzo medio o alto:**
  - pantallas sobre el diseño que ya existe;
  - scripts y pruebas;
  - verificar en el navegador a 375 px;
  - el backlog, los handoffs, las decisiones y las skills;
  - una migración que calca un patrón ya probado.
- **Haiku, esfuerzo bajo:**
  - mirar el estado de un PR, de Vercel o de la base;
  - contar filas;
  - leer y resumir la transcripción de otra sesión;
  - buscar en el repo.
- **Las sesiones de una fase grande:** la sesión que diseña y migra va en Opus con esfuerzo `high`, no
  `xhigh`. Lo mecánico que aparece adentro (verificar, memoria, la skill) lo delega a Sonnet o a Haiku.
- **Los agentes del template traen su modelo en el frontmatter cuando la tarea es siempre la misma:**
  - `frontend-builder`, `n8n-builder` y `pain-discovery` → Sonnet;
  - `penetration-tester` y `security-auditor` → Opus;
  - el resto hereda el de quien los llama.

### Reglas inviolables

- Nunca commits directos a `main`/`master` (en cualquier proyecto). **Esto no depende de acordarse:** el template trae `.githooks/pre-commit` que lo bloquea. Instalarlo **una vez por clon** — `.git/hooks/` no se versiona, así que sin esto el hook existe pero no corre:
  ```bash
  git config core.hooksPath .githooks
  ```
  Verificar con `git config core.hooksPath` (debe decir `.githooks`). Escapes a propósito: los merges pasan solos, y `ALLOW_MAIN_COMMIT=1 git commit ...` para una emergencia real. Ver skill `enforcement-con-hook-no-con-regla`.
- Nunca instalar global sin OK explícito del usuario
- `.env` siempre en `.gitignore`, secretos nunca hardcodeados
- Antes de instalar un repo nuevo: investigar a fondo, verificar qué instala el CLI vs qué hay en el repo
- Auditoría de saturación cada 5 nuevas instalaciones

## Subproyectos activos

| Proyecto | Path | Repo GitHub | Descripción |
|---|---|---|---|
| **Momentum AI CRM** | `crm-v2/` | `momentum-ai-crm` | CRM SaaS multi-tenant + bot de WhatsApp. **En producción con clientes reales.** Es la fuente de los Tiers 8→24 de skills. ⚠️ **Regla del founder (2026-09-25): todo cambio que el usuario del CRM note se anuncia en Novedades EN EL MISMO PR** (`src/lib/novedades/entradas.ts`; paso a paso en la skill `crm-v2/.claude/skills/novedades-en-cada-cambio`; candado en `.githooks/pre-push` que frena el push sin novedad; escape `Sin-Novedad: <motivo>`). |
| Hookly | `proyectos/hookly/` | `hookly` | SaaS análisis viral de reels (Instagram MVP, TikTok V1) |

> Los clientes que corren sobre el CRM (fichas comerciales + prompts) viven en `clients/` — ver `clients/README.md`, que es el registro maestro.

## Convenciones

- Idioma: el usuario habla español → respuestas en español. Código en inglés.
- UI: mobile-first sin excepción. Tailwind CSS. Animaciones con `motion` (primaria) o GSAP (secundaria, casos específicos).
- Branches: `feat/<nombre>`, `fix/<nombre>`, `docs/<nombre>`.
- Archivos > 300 líneas: dividir en módulos.

## Memoria global del usuario

Persistente entre sesiones (en `~/.claude/projects/.../memory/`):
- Modo orquestador en lenguaje natural
- Nunca instalar global sin permiso
- Protocolo para instalar repos pasados por el usuario
- Auditoría de saturación de skills

## Generacion de Prompts y Agentes de Chatbot (Momentum AI)

Este proyecto usa la metodologia Momentum AI para crear prompts y entrenar los agentes de IA
que responden en los flujos de chatbot. La calidad depende de seguir estas reglas SIEMPRE.

### Antes de generar u optimizar CUALQUIER prompt (obligatorio)

1. Leer `memory/metodologia-core.md` — reglas no-negociables (fuente de verdad)
2. Leer `memory/feedback-prompting.md` — correcciones ganadas en produccion
3. Consultar los prompts reales en `knowledge/workflows-reference/` como ancla de calidad
   (no inventar patrones — seguir lo que ya funciona)

### Cuando llega un prompt YA ESCRITO para el bot de un cliente (regla del founder, 2026-10-17)

El equipo comercial escribe los prompts de los clientes. Lo que entrega **se carga tal cual**:
no se mueve, no se recorta y no se reescribe ninguna línea, aunque esta sección diga "cambios
quirúrgicos" o "límite de 5.000". El proceso completo está en la skill
`.agent/skills/cargar-prompt-al-motor/`. En corto:

1. **El texto del autor no se toca.** El principal y las reglas de pase van letra por letra
   (md5 de la base = md5 del archivo). Si traen una trampa (la hora dentro del prompt cuesta
   ~2,5 veces más por respuesta, o su revisión final queda en el medio), **no se arregla**: va en
   el mensaje para el autor, que la corrige en su próxima versión.
2. **La configuración sí es nuestra** y se ajusta para que su texto funcione:
   `modelo: claude-sonnet-5` + `callar_tras_cierre: true` (**todos los bots van en Sonnet**);
   `aviso_al_pasar: avisar` si el prompt escribe su propio puente (en silencioso el código lo
   borra, aunque el LEEME pida apagarlo), con `instruccion_al_pasar` remitiendo a su sección del
   puente y con la hora; las piezas viejas nuestras que lo contradicen se vacían. **Los topes
   salen del TEXTO, no del LEEME:** si el texto dice 1 o 2 burbujas, `tope_burbujas` es 2; el
   largo no baja de lo que el texto necesita, porque el recortador del sistema rompe frases.
3. **Se guarda bien:** respaldo, principal por `guardar_prompt_del_bot` (queda en el historial
   de Master), resto en una escritura con filtro por `updated_at`, md5 y cero `\r`,
   `bot_enabled` sin tocar. Prenderlo es otro paso, con OK.
4. **Cargado no es listo: se mide** (2026-10-19). Después de guardar, `crm-v2/scripts/medir-estilo.ts
   <negocio>` cuenta las fallas contra las reglas del mismo prompt (~US$0,40), y se lee la
   transcripción. Si el estilo falla, se prueban perillas de configuración, nunca su texto. Lo
   que ninguna perilla arregla, como las frases que el texto prohíbe y el bot igual usa, va al
   autor con los números.
5. **Se reporta corto:** qué quedó cargado, lo único que no siguió el LEEME y por qué, los
   números de la medición y el mensaje para el autor en un bloque aparte.

### Skills y agente disponibles

| Recurso | Cuando se usa |
|---|---|
| skill `momentum-architect` | decidir cuantos agentes, modelo LLM, estructura del flujo |
| skill `momentum-prompt-gen` | generar prompts (agente principal, router, especialistas, objeciones, formateador, etc.) |
| skill `momentum-prompt-optimizer` | mejorar un prompt existente con cambios quirurgicos |
| agente `prompt-reviewer` | validar un prompt contra el checklist pre-deploy |

El flujo de calidad completo es: **architect (estructura) -> prompt-gen (genera) ->
prompt-reviewer (valida) -> prompt-optimizer (arregla quirurgicamente lo que falle).**

### Reglas de prompting NO negociables (resumen — el detalle esta en metodologia-core.md)

- **Arquitectura modular** — 1-3 agentes especializados, nunca un mega-prompt
- **Limites de chars:** agente principal 3,000-5,000 · especializado 1,000-2,000 · classifier 1,500-3,000
- **Cambios quirurgicos** — si funciona al 70%, arreglar el 30%. NUNCA reescribir desde cero
- **No inventar** — "Deja verifico eso" en vez de inventar datos
- **Valor primero, datos despues** — nunca pedir email/tel antes de dar valor
- **Puntuacion humana** — sin punto final, sin dos puntos, sin ; sin ¿ sin em-dash (—). Default SIEMPRE
- **Variar mensajes repetidos** — nunca el mismo texto literal dos veces
- **No prometer lo que el bot no puede enviar** — solo links y texto
- **SIEMPRE reportar el conteo de caracteres** de cada prompt generado
- **Formateador:** copiar verbatim el canonico (`.claude/skills/momentum-prompt-gen/assets/template-formateador.md`), no improvisar

### Regla de oro

Si el mensaje del bot suena a articulo de periodico, es bot. Si suena a un mensaje de WhatsApp
a un amigo, es humano. Ese es el filtro de calidad final.

### Decisiones de prompting (memoria heredada)

`memory/prompting-decisions.md` contiene decisiones arquitectónicas del proyecto Momentum AI
Chatbot Arquitect (Jacó, Dr. Carlos, El Canal, Level, etc.). Es contexto histórico — NO se
mezcla con `memory/decisions.md` (que es del CRM SaaS).

---

## Construcción de Workflows n8n (Momentum AI) — kit hermano del de prompts

Para construir **cualquier flujo de n8n** o **chatbot multi-agente** de Momentum, seguí el
entrenamiento. La **regla madre**: **el template base se DUPLICA, NUNCA se construye desde cero.**

### Antes de construir CUALQUIER workflow n8n (obligatorio)

1. Leer `knowledge/00_CURRICULUM_CONSTRUCCION_N8N.md` — el camino de aprendizaje completo (11 módulos)
2. Leer `memory/metodologia-core.md` — reglas no-negociables (compartido con prompting-kit)
3. Leer `memory/feedback-n8n-build.md` — **los 14 errores reales y su fix** (checklist OBLIGATORIO
   antes de declarar un workflow terminado — revisar SIEMPRE)
4. **DUPLICAR** el template más parecido de `knowledge/workflows-reference/` (template-base /
   dr-carlos / el-canal) — **NO improvisar nodos**, NO crear "Router" desde memoria

### Skills de construcción disponibles

| Skill | Cuándo se usa |
|---|---|
| `momentum-architect` | decidir cuántos agentes, router, post-processing, stack |
| `momentum-n8n-builder` ⭐ | configurar el workflow nodo por nodo sobre el template duplicado |
| `momentum-workflow-variants` | generar variantes TEST (chat interno n8n) / Telegram / YCloud |
| `n8n-langchain-prompts-rules` | evitar que las llaves `{}` rompan el Information Extractor |
| `n8n-postgres-prepared-statements` | queries Postgres robustas (JSON deconstruction, 5+ params) |
| `chatbot-db-schema-supabase` | schema multi-canal + multi-nicho (versión canónica del kit en `.claude/skills/`) |
| `chatbot-manychat-supabase-multicanal` | patrón multi-canal WA + IG + errores comunes |

### Reglas de construcción NO negociables (resumen — detalle en feedback-n8n-build.md)

- **Duplicar el template, no construir de cero** — solo cambian prompts, agentes, tools,
  post-procesamiento, credenciales. Mantener nodos comunes intactos.
- **Router = Information Extractor bien configurado** — SIN llaves `{}` en el prompt, schema
  repetido dentro del prompt en prosa, 3-4 destinos + backup al principal, Switch leyendo el
  campo real (`destino` u otro nombre corto). **NUNCA inventar un nodo tipo "Router"**.
- **Llaves `{}` en nodos LangChain rompen silencioso** — describir formatos en prosa, schema en
  el campo `inputSchema` (que sí acepta JSON literal)
- **Postgres 5+ params/nullables → JSON deconstruction** (`$1::jsonb` + `d->>'campo'`)
- **Nodos de persistencia EN PARALELO, no en serie** (si no, sobrescriben `$json.output`)
- **"Leer estado" en multi-canal → UPSERT, no SELECT** (auto-curativo)
- **Usar `.first()` no `.item`** después de Code/Agent/IE/Loop
- **Webhook externo → `responseMode: onReceived`** (evita timeout y duplicados)
- **Nombres de nodos representativos + sticky notes** por zona del flujo
- **VALIDAR antes de entregar** — verificar el output real de cada nodo (sobre todo el router)
  contra un Information Extractor que ya funcione en el proyecto, NO contra memoria

### Herramientas externas recomendadas (instalar aparte)

- **n8n-mcp** (czlonkowski/n8n-mcp) — crear/validar workflows en vivo. **La validación es lo que
  mata el router improvisado.**
- **Skills globales de n8n** (czlonkowski/n8n-skills) — sintaxis exacta de nodos y expresiones.
  Algunas YA están disponibles globalmente: `n8n-expression-syntax`, `n8n-node-configuration`,
  `n8n-code-javascript`, `n8n-validation-expert`, `n8n-mcp-tools-expert`, `n8n-workflow-patterns`.

### Causa raíz que este kit ataca (cita textual del README)

> *"El error #1 al construir estos bots es armar el workflow desde cero e improvisar los nodos
> (sobre todo improvisar el 'router' en vez de un Information Extractor bien configurado).
> La regla madre de Momentum: el template base se DUPLICA, nunca se construye de cero."*

Esto es **operativo**. Si Claude construye un workflow sin haber duplicado un template y sin
leer `feedback-n8n-build.md` primero, está violando una regla explícita del proyecto.
