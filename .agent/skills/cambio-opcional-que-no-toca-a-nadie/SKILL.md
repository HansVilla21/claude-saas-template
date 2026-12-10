# Skill: Probar que un cambio opcional no le cambia nada a los demás

> Capturada 2026-12-10, de los cambios «solo para un negocio» del bot de un CRM multi-tenant (fotos marcadas, inventario, búsqueda, horario).

## Cuándo usar esta skill

- Agregás una opción que prende **un** cliente sobre código o SQL que usan **todos**.
- La frase «sin la opción queda igual» está por escribirse en el PR.
- Se reemplaza una función de la base que alimenta al bot, la búsqueda o un reporte.

## Proceso

### 1. Foto antes, foto después, sobre datos reales
Dentro de un bloque que **siempre aborta**: guardar lo que ve el consumidor (el JSON exacto de cada producto, el resultado de búsquedas reales de todos los negocios), aplicar la función nueva, volver a guardar y comparar **byte a byte**.

Para el prompt del bot: una prueba que arma el prompt sin la opción y exige que sea idéntico, con los mismos cortes de caché, y que la base **reviente** si el código la lee con la opción apagada.

### 2. Correr A/A antes de culpar al cambio
La misma foto dos veces **sin cambiar nada**. En el caso real, 15 búsquedas salían distintas solas (títulos repetidos que empatan en el orden). Sin el A/A, esas 15 parecen una regresión.

### 3. Control negativo
La misma comparación con el filtro de la opción quitado tiene que dar **muchas** diferencias. Si da cero, la prueba no está mirando nada. Medido: 824 productos y 99 búsquedas cambiaban; una coma de más, 23 diferencias.

### 4. Después de aplicar, otra vez
- La función viva es el archivo (md5 del cuerpo y **cero `\r`**).
- Una sola firma, sin `EXECUTE` para `anon` ni `authenticated` cuando no corresponde.
- La foto se repite; la única diferencia permitida es la del dato de prueba que se marcó.

### 5. Escribir los números en el PR
«3.467 de 3.467 productos idénticos; 315 búsquedas, 0 diferencias en las estables; A/A igual; control negativo 824». Es lo que se puede creer sin leer el código.

## Gotchas

| Pasó | Cómo se evita |
|---|---|
| Las diferencias venían de un negocio de pruebas con un producto en 0 | Mirar **cuáles** son, no solo cuántas |
| El código sale antes que la migración | Que el código siga andando sin ella: reintentar sin el parámetro **solo** si la función no existe (nunca ante un timeout) |
| Se copió el cuerpo de la función desde un archivo viejo | Se parte de `pg_get_functiondef` de la base viva |

## Output esperado

- El script o bloque de comparación, el resultado con A/A y control negativo, y los números en el PR.

## Ejemplo

**Input:** «Que el bot de un solo cliente pueda mandar la segunda foto».

**Output:** la función devuelve `otras_fotos` solo si hay alguna marcada. Con ninguna marcada, 3.467/3.467 iguales; con el filtro quitado, 824 distintos.
