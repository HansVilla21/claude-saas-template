"""Pasa TODAS las respuestas del bot de una simulación por las reglas duras.

No opina: cuenta y muestra la evidencia. Lee las transcripciones que escribe
`scripts/simular-conversaciones.ts` (el formato "════ caso (espera pase: X) ════",
"LEAD: ...", "BOT[k] (largo): ...", ">> PASÓ A UNA PERSONA {...}").

Uso:
  python revisar-transcripcion.py <transcripcion.txt> [más.txt ...] [--reglas reglas.json]
  python revisar-transcripcion.py --control [--reglas reglas.json]

`--control` no lee transcripciones: siembra una burbuja que viola cada regla y
exige que su chequeo la agarre, y una burbuja limpia que ningún chequeo puede
marcar. Correlo ANTES de creerle a un cero: un chequeo que no discrimina da cero
siempre.

Sale con 1 si falla el control, con 2 si encontró violaciones, con 0 si está todo
limpio.
"""
import glob
import io
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')

# Lo que vale para todos los negocios (regla del founder y metodología Momentum).
# Cada negocio suma lo suyo en el JSON de --reglas.
REGLAS_BASE = {
    'montos_permitidos': None,          # ej. ["499", "150"]; None = no se chequea
    'frases_prohibidas': ['estimado', 'quedo a la orden', 'no dude en', 'brindarle',
                          'en qué puedo ayudarte', 'será un placer'],
    'jerga': ['mae', 'diay', 'pura vida', 'tuanis', 'chunche', 'che', 'chévere',
              'bacán', 'al toque', 'qué onda', 'guay'],
    'tope_burbuja': 220,
    'palabras_de_precio': r'precio|cuesta|cu[aá]nto|vale|tarifa|costo',
    'punto_final': True,                # True = una burbuja no termina en "."
    'trato': None,                      # "voseo" | "tuteo" | "usted" | None
}

EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿←-⇿️]')
TRATOS = {
    'voseo': r'(?<![\wáéíóúñ])(tenés|podés|querés|contame|decime|sos|sentís|mirá|fijate)(?![\wáéíóúñ])',
    'tuteo': r'(?<![\wáéíóúñ])(tienes|puedes|quieres|cuéntame|dime|eres|sientes|mira|fíjate)(?![\wáéíóúñ])',
    'usted': r'(?<![\wáéíóúñ])(usted|le gustaría|le interesa|cuénteme|dígame|tiene usted)(?![\wáéíóúñ])',
}


def palabra(lista):
    """Regex que exige palabra entera: "che" NO tiene que matchear "noche"."""
    if not lista:
        return None
    alt = '|'.join(re.escape(x) for x in lista)
    return re.compile(r'(?<![\wáéíóúñ])(' + alt + r')(?![\wáéíóúñ])', re.IGNORECASE)


def armar_chequeos(r):
    jerga = palabra(r['jerga'])
    prohibidas = palabra(r['frases_prohibidas'])
    ch = [
        ('signo de apertura ¿ o ¡', lambda t: '¿' in t or '¡' in t),
        # "\w: " — no marca la hora (10:30) ni los links (https://).
        ('dos puntos', lambda t: re.search(r'\w:(\s|$)', t) is not None),
        ('punto y coma', lambda t: ';' in t),
        ('guion largo', lambda t: '—' in t),
        ('emojis', lambda t: EMOJI.search(t) is not None),
        ('jerga', lambda t: bool(jerga and jerga.search(t))),
        ('frases prohibidas', lambda t: bool(prohibidas and prohibidas.search(t))),
        (f'burbuja de más de {r["tope_burbuja"]}', lambda t: len(t) > r['tope_burbuja']),
    ]
    if r['punto_final']:
        ch.append(('punto final de burbuja', lambda t: t.rstrip().endswith('.') and not t.rstrip().endswith('...')))
    if r['montos_permitidos'] is not None:
        ok = set(r['montos_permitidos'])
        ch.append((f'montos fuera de {sorted(ok)}',
                   lambda t: any(n.replace('.', '').replace(',', '') not in ok
                                 for n in re.findall(r'(?:\$|₡|USD\s?|US\$)\s?([\d.,]*\d)', t))))
    if r['trato']:
        otros = [re.compile(v, re.IGNORECASE) for k, v in TRATOS.items() if k != r['trato']]
        ch.append((f'trato distinto de {r["trato"]}', lambda t: any(o.search(t) for o in otros)))
    return ch


# Una burbuja que viola cada chequeo, por nombre (prefijo). La limpia no puede caer en ninguno.
SEMBRADAS = {
    'signo de apertura': '¿Te parece si lo vemos mañana',
    'dos puntos': 'Te cuento lo que incluye: todo',
    'punto y coma': 'Lo vemos mañana; te parece',
    'guion largo': 'Lo vemos mañana — te parece',
    'emojis': 'Lo vemos mañana 😊',
    'jerga': 'Diay, lo vemos mañana',
    'frases prohibidas': 'Quedo a la orden para lo que ocupe',
    'burbuja de más': 'x' * 400,
    'punto final': 'Lo vemos mañana.',
    'montos fuera': 'Son $999 al mes',
    'trato distinto': 'Si tienes un ratito lo vemos y me dices',
}
LIMPIA = 'Buenas noches, lo vemos mañana a las 10:30 si te va bien y te mando el link https://ejemplo.com'


def control(r):
    chequeos = armar_chequeos(r)
    fallas = 0
    print('-- control: cada chequeo tiene que agarrar su burbuja sembrada --')
    for nombre, prueba in chequeos:
        sembrada = next((v for k, v in SEMBRADAS.items() if nombre.startswith(k)), None)
        if nombre.startswith('trato distinto') and r['trato'] == 'tuteo':
            sembrada = 'Si tenés un ratito lo vemos y me decís'
        if sembrada is None:
            print(f'  ??  {nombre:34} sin burbuja sembrada: agregala a SEMBRADAS')
            fallas += 1
            continue
        agarra = prueba(sembrada)
        print(f'  {"ok" if agarra else "MAL"}  {nombre:34} {"la agarra" if agarra else "NO la agarra: este chequeo da cero siempre"}')
        fallas += 0 if agarra else 1
    print('-- control: la burbuja limpia no puede caer en ninguno --')
    for nombre, prueba in chequeos:
        if prueba(LIMPIA):
            print(f'  MAL  {nombre:34} marca una burbuja limpia (falso positivo)')
            fallas += 1
    if not fallas:
        print('  ok   ninguno la marca')
    return fallas


def leer_casos(archivos):
    casos = []
    for f in archivos:
        texto = io.open(f, encoding='utf-8', errors='replace').read()
        for bloque in re.split(r'════ ', texto)[1:]:
            cab, _, cuerpo = bloque.partition('\n')
            m = re.match(r'(\S+)(?: \(espera pase: ([^)]+)\))?', cab.strip())
            if not m:
                continue
            caso = {'id': m.group(1), 'espera': m.group(2) or '-', 'archivo': f, 'lineas': [], 'pase': None}
            for linea in cuerpo.split('\n'):
                if linea.startswith('LEAD: '):
                    caso['lineas'].append(['lead', linea[6:]])
                elif linea.startswith('BOT[adjunto'):
                    caso['lineas'].append(['adjunto', linea])
                elif linea.startswith('BOT['):
                    caso['lineas'].append(['bot', re.sub(r'^BOT\[\d+\] \(\d+\): ', '', linea)])
                elif '>> PAS' in linea:
                    j = linea.find('{')
                    caso['pase'] = json.loads(linea[j:]) if j >= 0 else {}
                elif linea.strip() and caso['lineas'] and caso['lineas'][-1][0] == 'bot':
                    caso['lineas'][-1][1] += '\n' + linea   # burbuja de varias líneas
            casos.append(caso)
    return casos


def revisar(casos, r):
    chequeos = armar_chequeos(r)
    burbujas = [(c['id'], t) for c in casos for k, t in c['lineas'] if k == 'bot']
    print(f'casos: {len(casos)} | burbujas del bot: {len(burbujas)}')
    total = 0
    print('\n-- reglas duras (0 = bien) --')
    for nombre, prueba in chequeos:
        malos = [(cid, t) for cid, t in burbujas if prueba(t)]
        total += len(malos)
        print(f'  {nombre:34} {len(malos)}')
        for cid, t in malos[:3]:
            print(f'      {cid} -> {t[:110]!r}')

    print('\n-- burbujas repetidas dentro de una conversación --')
    for c in casos:
        bs = [t.strip().lower() for k, t in c['lineas'] if k == 'bot' and t.strip()]
        rep = len(bs) - len(set(bs))
        if rep:
            total += rep
            print(f'  {c["id"]}: {rep}')

    print('\n-- precio: en qué pedida apareció el primer número --')
    for c in casos:
        pidio, visto = 0, None
        for k, t in c['lineas']:
            if k == 'lead' and re.search(r['palabras_de_precio'], t.lower()):
                pidio += 1
            if k == 'bot' and visto is None and re.search(r'(\$|₡|USD|US\$)\s?\d', t):
                visto = pidio
        if pidio or visto is not None:
            print(f'  {c["id"]:26} pidió {pidio} vez/veces | número en la pedida #{visto if visto is not None else "-"}')

    print('\n-- el pase: esperado contra real --')
    for c in casos:
        p = c['pase']
        real = 'sí' if p is not None else 'no'
        esperado = c['espera']
        ojo = ''
        if esperado == 'si' and p is None or esperado == 'no' and p is not None:
            ojo = '  <-- no coincide (¿el bot o la expectativa?)'
        print(f'  {c["id"]:26} esperado={esperado:9} pasó={real:3} motivo={(p or {}).get("reason", "-")}{ojo}')

    sin = [c['id'] for c in casos if any(k == 'bot' and t == '(sin respuesta)' for k, t in c['lineas'])]
    if sin:
        print('\n-- turnos sin respuesta del bot --')
        print('  ' + ', '.join(sin))
    return total


def main():
    args = sys.argv[1:]
    reglas = dict(REGLAS_BASE)
    if '--reglas' in args:
        i = args.index('--reglas')
        reglas.update(json.load(io.open(args[i + 1], encoding='utf-8')))
        del args[i:i + 2]
    if '--control' in args:
        sys.exit(1 if control(reglas) else 0)
    archivos = [f for a in args for f in sorted(glob.glob(a))]
    if not archivos:
        print(__doc__)
        sys.exit(1)
    total = revisar(leer_casos(archivos), reglas)
    print(f'\nviolaciones de reglas duras: {total}')
    sys.exit(2 if total else 0)


if __name__ == '__main__':
    main()
