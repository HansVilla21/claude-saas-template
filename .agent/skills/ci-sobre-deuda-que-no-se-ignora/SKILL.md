# Skill: Poner CI en un repo con deuda vieja sin que quede siempre en rojo

> Capturada 2026-12-10, de la primera verificación en cada PR de un CRM con 231 errores de lint viejos.

## Cuándo usar esta skill

- El repo no tiene CI y se quiere que cada PR se revise solo.
- Al correr el linter entero salen cientos de errores que no son del PR.
- «Un control siempre en rojo enseña a ignorar el rojo.»

## Proceso

### 1. Lo que bloquea
- `tsc` (en Next, con `next typegen` antes);
- las pruebas;
- el linter sobre la carpeta del código;
- el linter sobre **los archivos que cambió el PR** (todas las carpetas):
  `git diff -z --name-only --diff-filter=d HEAD^1 HEAD` con `fetch-depth: 2`.

### 2. Lo que no bloquea
Un job aparte que cuenta los errores del repo entero y lo muestra. Si el linter sale con código mayor que 1 (falló él, no los archivos), ese job sí falla.

### 3. Candados locales antes del push
`.githooks/pre-push` que frena lo que el CI no puede ver: que un cambio de pantallas traiga su anuncio y su artículo de ayuda, con escape declarado en el commit (`Sin-Novedad: motivo`) y variable de emergencia. Ver [`manual-de-ayuda-dentro-del-producto`] y [`novedades-dentro-del-producto`].

### 4. Probar que de verdad corre
El primer PR que «pasa» en 20 segundos probablemente no corrió nada: en el caso real faltaba `allowBuilds` del gestor de paquetes y el CI no arrancaba. Se rompe algo a propósito en una rama y se confirma que se pone rojo.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| Las pruebas fallaban solo en Windows por CRLF en migraciones viejas | Saber cuáles fallaban antes; en git están en LF |
| `git diff` sin `-z` rompía con nombres raros | `-z` y `xargs -0` |
| El CI se quedaba mirando `main` viejo | `fetch-depth: 2` sobre el merge commit del PR |

## Output esperado

- El workflow con lo que bloquea, el job informativo y la prueba de que un error nuevo lo pone en rojo.

## Ejemplo

**Input:** «Quiero que no se mergee nada que rompa tipos».

**Output:** verde en el PR limpio, rojo en la rama con un error de tipo, y el conteo de la deuda a la vista sin bloquear.
