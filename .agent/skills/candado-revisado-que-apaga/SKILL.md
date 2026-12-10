# Skill: Un candado que se revisa solo y apaga la función si se rompe

> Capturada 2026-12-10, del conector MCP del CRM. El 05-12 apagó el conector 10 minutos después de un merge correcto en apariencia.

## Cuándo usar esta skill

- Una función de riesgo (acceso de terceros, un token de IA, un modo de soporte) depende de que **todas** las tablas, vistas y funciones cumplan una regla.
- La regla se rompe sola con el tiempo: cada tabla nueva nace sin ella.
- Preferís la función apagada a la función con un agujero.

## Proceso

1. **Escribí la regla como una consulta que devuelve los problemas** (`mcp_revisar_candado()` devuelve 0 filas si todo está bien). Para un token restringido, en este orden:
   - toda tabla de `public` **con RLS** tiene las cuatro políticas `as restrictive` (insertar, actualizar, borrar, leer) que lo frenan;
   - ninguna vista sin `security_invoker`;
   - ninguna función `security definer` ejecutable por `authenticated` fuera de una lista conocida;
   - el rol restringido no tiene permisos.
2. **Corréla cada hora** (cron). Si encuentra algo, **apaga el interruptor** y avisa. Solo apaga: prender es siempre de una persona.
3. **Metela en cada ensayo de migración:** `select count(*) from revisar_candado()` antes y después, y se espera 0. Pedile a la revisión independiente que la corra contra la base viva.
4. **Una prueba de código** que lea las migraciones y falle si una tabla nueva no trae las políticas.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| Una tabla nueva con RLS y **sin ninguna política** (deny-all) parecía cerrada | Para la revisión no alcanza: exige las cuatro restrictivas, igual que en las demás. Copiarlas de una tabla hermana |
| Ni quien la escribió ni la revisión de código lo vieron | La que lo ve es la consulta contra la base viva; está en el ensayo, no en la memoria de nadie |
| El conector apareció apagado y no se sabía por qué | La función devuelve el motivo por fila; se arregla con una migración y se vuelve a prender a mano |
| Las políticas permisivas se pueden reescribir sin querer | `as restrictive` se suma con AND a lo que ya hay: cierra sin reescribir nada y se deshace con `drop policy` |

## Output esperado

- La función de revisión, el cron que apaga y avisa, el chequeo dentro de los ensayos y la prueba de código.

## Ejemplo

**Input:** una migración crea `mcp_permisos` con RLS y sin políticas.

**Output:** a la hora siguiente el conector queda apagado y llega el aviso con la tabla. Una migración le agrega las cuatro políticas (`using (not (select es_token_de_conector()))`) y se vuelve a prender.
