# Verificar la app de Google (permiso sensible `calendar.events`)

Capturado el 2026-10-28, al abrir la agenda del CRM a todos los negocios. Se envió con Hans
pantalla por pantalla. Lo que sigue son los pasos que funcionaron y los tropiezos que costaron
una vuelta.

## Cuándo hace falta

- **Mientras la app tenga solo a la gente del equipo conectada,** alcanza con dejarla «En producción» sin
  verificar. El token NO vence por no estar verificada; vence por estar en «Testing» (ver `SKILL.md`).
- **Cuando la conectan clientes,** hace falta verificarla. Sin verificar, cada persona ve:
  - «Google no verificó esta app» y tiene que entrar por «Avanzado» → «Ir a … (no seguro)»;
  - no se ve el nombre ni el logo de la app;
  - hay un tope de 100 personas.

  Ese cartel asusta justo en el momento en que el cliente está conectando.

## Antes de enviar: 4 cosas que Google revisa y el panel no avisa

1. **La política de privacidad tiene que nombrar a Google.** Lleva una sección que diga qué datos del
   calendario se leen, qué se guarda y qué no, cómo se desconecta y la declaración de **Uso Limitado**
   («…adheres to the Google API Services User Data Policy, including the Limited Use requirements»).
   En el CRM fue una sección «5. Datos de Google Calendar» en `/privacy` (PR #469).
2. **La página principal declarada tiene que enlazar a ESA misma política.** La página principal era la
   del sitio (`momentum-lab-ai.com/crm`) y su pie enlazaba a `/privacidad`, que es la política del sitio
   y no la del CRM. Hubo que cambiar ese enlace en el repo del sitio.
3. **El dominio tiene que estar verificado en Search Console con la misma cuenta.**
   - Se agrega como propiedad de tipo **«Dominio»** (no «Prefijo de la URL»).
   - Google da un registro TXT `google-site-verification=…`.
   - **Antes de mandar a nadie a Cloudflare, mirá quién sirve el DNS:** `nslookup -type=NS dominio`.
     Acá eran `ns1.vercel-dns.com`, así que el TXT va en Vercel › Domains › DNS Records, con
     Name vacío, Type TXT y el valor.
   - La API de Vercel puede dar 403 al crear el registro si el dominio es de otra cuenta. En ese caso
     lo carga el dueño desde el panel. Es un minuto.
   - Se verifica al toque. La pantalla vuelve con `after_verification_success` en la URL.
4. **En «Acceso a los datos» van solo los permisos que se usan.** Quedaba cargado
   `calendar.events.freebusy` de un diseño anterior. Cada permiso que sobra es una pregunta más
   del revisor, así que se saca.

## En Google Cloud (todo en Google Auth Platform)

- **Dónde está:** el menú izquierdo tiene Descripción general, Información de la marca, Público, Clientes,
  Acceso a los datos, Centro de verificación y Configuración. Link directo a la marca:
  `console.cloud.google.com/auth/branding`. Desde el menú ☰ se llega por APIs y servicios › Pantalla
  de consentimiento de OAuth. Quien no lo conoce se pierde en el primer paso, así que dale el link.
- **Información de la marca:** la página principal, la privacidad, las condiciones, el dominio
  autorizado, el correo de asistencia y el contacto del desarrollador. **Sin logo:** con logo, Google
  suma la verificación de la marca y tarda más. El logo se agrega después.
- **Acceso a los datos › «¿Cómo se usarán los permisos?»:** el campo tiene un **tope de 1.000
  caracteres**. El texto del revisor va en inglés y dice:
  - qué es el producto;
  - las dos cosas para las que se usa el permiso (leer inicio y fin para no ofrecer horas ocupadas, y
    crear, actualizar y borrar el evento de cada cita invitando al cliente);
  - por qué freeBusy no alcanza (hay que saber si el evento lo creó la propia app y si fue rechazado);
  - qué NO se guarda (títulos, descripciones, asistentes);
  - que desconectar revoca y borra;
  - la frase de Uso Limitado.

  La versión que entró tenía 824 caracteres.

## El video (lo exige el permiso sensible)

De 2 a 3 minutos, subido a YouTube como «No listado». La regla que más se olvida: **en la pantalla de
permiso de Google tiene que verse la barra de direcciones con el `client_id`.**

Guion:
1. Desconectar antes de grabar.
2. Conectar el calendario, mostrando el `client_id` en la barra.
3. Aceptar el permiso.
4. Mostrar «Conectado como …».
5. Crear un evento «Busy» en Google.
6. Mostrar que la página de reservas no ofrece esa hora.
7. Reservar otra hora con un correo distinto del conectado y mostrar el evento con el invitado en Google.
8. Desconectar y mostrar que quedó desconectado.
9. Al final, reconectar y borrar lo de prueba.

Textos cortos en inglés en pantalla para el revisor: «Busy times from Google are not offered»,
«Disconnecting revokes access and deletes stored data».

## Estado en el CRM (2026-10-28)

- **Hecho:**
  - la política con la sección de Google (#469);
  - el enlace del sitio (`momentum-ai` #3);
  - el dominio verificado en Search Console (TXT en el DNS de Vercel);
  - la información de la marca guardada;
  - `freebusy` sacado y la justificación guardada.
- **Falta:** grabar el video y enviar desde el Centro de verificación. Google responde por correo en días o
  semanas.

---

## Apéndice 2026-12-16: el envío, y lo que de verdad lo bloquea

Capturado al volver a esto mes y medio después, en el mismo CRM. El pendiente decía «falta grabar el
video y enviar desde el Centro de verificación». **El video no era el bloqueo.** Lo que sigue es lo que
costó la vuelta, en el orden en que apareció.

### 1. «Prepare for verification» está apagado hasta que la marca esté verificada Y publicada

La tarjeta «Data access status» del Centro de verificación dice que falta verificar el acceso a los
datos, y el botón para enviar aparece **gris, sin explicar por qué**. El motivo está en la línea de
abajo: *«Debes verificar y publicar la información de tu marca antes de solicitar la verificación»*.

Son **dos pasos**, y tener los campos guardados no es ninguno de los dos:

1. En **Información de la marca**, botón **«Verificar la marca»**. Google revisa los enlaces en el
   momento (acá contestó al instante, sin persona del otro lado).
2. Después, **«Publicar desarrollo de la marca»**. El resultado verificado **vence a los 7 días** si no
   se publica, y hasta publicarlo la marca sigue sin mostrarse a los usuarios.

### 2. La página principal declarada tiene que enlazar la política declarada, y eso se mide

Es el punto 2 de «Antes de enviar», y volvió a pasar: el campo había vuelto de
`momentum-lab-ai.com/crm` a la raíz `www.momentum-lab-ai.com`, y **la raíz enlaza la política del
sitio** (`/privacidad`), no la del producto (`crm.momentum-lab-ai.com/privacy`), que es la declarada.

Se comprueba en diez segundos, sin abrir el navegador:

```bash
curl -s -L https://TU-PAGINA-PRINCIPAL | grep -o -iE 'href="[^"]*(privac|terms)[^"]*"' | sort -u
```

Dos cosas más, en la misma pasada:

- que la política y las condiciones respondan **200 sin sesión** — si viven dentro del producto es fácil
  que queden detrás del login;
- que la política enlace la *Google API Services User Data Policy*.

Acá se corrigió el campo **antes** de pedir la verificación de la marca, y la marca verificó al
instante. **No se probó con el valor viejo**, así que no está medido que fuera eso lo que la habría
frenado: se corrigió porque es un motivo de rechazo documentado, no porque Google lo hubiera
rechazado.

### 3. Un permiso agregado después NO se entera solo, y puede no ser sensible

`calendar.calendarlist.readonly` entró al código en noviembre y en Google Cloud seguía sin declarar.
Al declararlo, Google lo puso en **«Tus permisos no sensibles»**: un permiso no sensible no necesita
justificación ni video. O sea que **no todo permiso de Calendar es sensible** — conviene mirar en qué
tabla cae antes de dar por hecho que suma trabajo. En «Acceso a los datos» hay tres tablas: no
sensibles, sensibles (con un triángulo de aviso) y restringidos.

La justificación es **un solo campo de 1.000 caracteres para todos los permisos**, no uno por permiso.

### 4. El cuestionario final

Cuatro preguntas, y para un producto que usan clientes externos las cuatro van en **No**: no es de uso
personal, no es interna, no es de desarrollo o pruebas, no es un complemento SMTP de Gmail para
WordPress. Después hay **dos casillas** que se marcan; la de la **evaluación CASA** habla de permisos
**restringidos**, así que no aplica cuando el único delicado es sensible.

### 5. El video: no hay duración mínima, y el campo es uno solo

El «2 a 3 minutos» de arriba es un techo, no un piso: si en un minuto se ve todo, sirve. Lo que se
revisa es que se lea el `client_id` en la barra de direcciones y que se vean los pasos. **El formulario
tiene un único campo de link de YouTube**, así que todo tiene que entrar en un video. Va como **«No
listado»**: en «Privado» el revisor no lo puede abrir.

### 6. Qué pasa al enviar

- Primer correo del equipo de Confianza y Seguridad: **3 a 5 días**. Revisión completa: **4 a 6 semanas**.
- **No se rompe nada mientras dura:** Google avisa que la pantalla de consentimiento aprobada sigue en
  uso.
- Mientras esté en revisión, **no tocar permisos, marca ni estado de publicación** — el propio
  formulario avisa que cambiarlos atrasa el proceso.
- Las etapas que Google va marcando: página principal, política de privacidad, funciones de la app,
  lineamientos de marca, acceso a los datos adecuado, permisos mínimos y requisitos adicionales.
