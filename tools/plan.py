# -*- coding: utf-8 -*-
"""Construye el plan de imagenes: portada + galeria de cada producto.

SOLO LECTURA. Correr esto antes de build_all para ver que saldria.

Portada = PACKAGE si existe, si no 01.

Dos clases de producto:
  · CARPETA  -> producto con subcarpeta propia y varias fotos numeradas.
  · SUELTO   -> producto de una sola imagen, en la raiz de su categoria.
                (En Myth estos NO pasaban por las herramientas y sus .webp se
                generaban a mano. Aqui van incluidos.)

Un producto cruzado (`alsoIn`) tiene carpeta espejo en la otra categoria, pero
se lista SOLO por su categoria primaria: la copia espejo no recibe .webp, igual
que en Myth con el Ridewatter.
"""
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(BASE, 'index.html')

# id de PRODUCTS -> carpeta relativa
CARPETA = {
 'dx-trigger':                  'DX GAVARION/DX GAVARION TRIGGER',
 'dx-saber':                    'DX GAVARION/DX GAVARION SABER',
 'dx-drill':                    'DX GAVARION/DX GAVARION DRILL',

 'dx-narikiri-set':             'DX SETS/DX GAVARION TRIGGER SUPER NARIKIRI SET',

 'dx-emolgear-set-01':          'DX EMOLGEAR SETS/DX EMOLGEAR SET 01',
 'dx-emolgear-set-02':          'DX EMOLGEAR SETS/DX EMOLGEAR SET 02',
 'dx-emolgear-set-03':          'DX EMOLGEAR SETS/DX EMOLGEAR SET 03',

 'pd-gcr':                      'PLA DELUXE NEO/PLA DELUXE NEO COSMO GAVARION GC-R',

 'msf-infinity':                'MEGA SCALE FIGURE/MEGA SCALE FIGURE GAVAN INFINITY',
 'msf-bushido':                 'MEGA SCALE FIGURE/MEGA SCALE FIGURE GAVAN BUSHIDO',

 'sv-infinity':                 'SOFTVINYL/SOFT VINYL GAVAN INFINITY',
 'sv-bushido':                  'SOFTVINYL/SOFT VINYL GAVAN BUSHIDO',
 'sv-luminous':                 'SOFTVINYL/SOFT VINYL GAVAN LUMINOUS',

 'promo-get-campaign':          'EMOLGEAR PROMOCIONALES/EMOLGEAR SUPERDIMENSIONAL GAVAN INFINITY',
 'promo-blue-beet':             'EMOLGEAR PROMOCIONALES/EMOLGEAR SUPERDIMENSIONAL BLUE BEET',
 'promo-kabuto':                'EMOLGEAR PROMOCIONALES/EMOLGEAR SUPERDIMENSIONAL KABUTO',

 'cg-emolgear-01':              'CG/CG EMOLGEAR 01',

 'sg-minipla-first':            'SG MINIPLA/MINIPLA GAVAN INFINITY FIRST KIT',

 'dx-crane':                    'DX GAVARION/DX GAVARION CRANE',

 'dx-blade':                    'ARMAS/DX GAVARION BLADE',

 'dx-emolgear-set-04':          'DX EMOLGEAR SETS/DX EMOLGEAR SET 04',
 'dx-emolgear-set-05':          'DX EMOLGEAR SETS/DX EMOLGEAR SET 05',

 'taf-infinity':                'TAF/TAF GAVAN INFINITY',
 'taf-bushido':                 'TAF/TAF GAVAN BUSHIDO',
 'taf-luminous':                'TAF/TAF GAVAN LUMINOUS',

 'promo-choco':                 'EMOLGEAR PROMOCIONALES/PROJECT RED CHOCO',

 'dx-laser':                    'DX GAVARION/DX GAVARION LASER',

 'dx-emolgear-set-06':          'DX EMOLGEAR SETS/DX EMOLGEAR SET 06',
 'dx-emolgear-daizer':          'DX EMOLGEAR SETS/DX EMOLGEAR DAIZER',

 'gp-random-box-01':            'GP RANDOM BOX/GP RANDOM BOX 01',

 'gp-narikiri-trigger':         'GP GAVARION/GP NARIKIRI GAVAN INFINITY 01 GAVARION TRIGGER',
 'gp-narikiri-saber':           'GP GAVARION/GP NARIKIRI GAVAN INFINITY 01 GAVARION SABER',
 'gp-narikiri-drill':           'GP GAVARION/GP NARIKIRI GAVAN INFINITY 01 GAVARION DRILL',
 'gp-narikiri-blade':           'GP GAVARION/GP NARIKIRI GAVAN INFINITY 01 GAVARION BLADE',

 'sg-minipla-kit01':            'SG MINIPLA/MINIPLA GAVAN INFINITY KIT 01',
 'sg-minipla-kit01-set':        'SG MINIPLA/MINIPLA GAVAN INFINITY KIT 01 SET',

 'sv-death-gavan':              'SOFTVINYL/SOFT VINYL DEATH GAVAN',

 'promo-lets-play':             'EMOLGEAR PROMOCIONALES/LETS PLAY GAVAN INFINITY HISOO EMOLGEAR SPECIAL VER',

 'dx-dornado':                  'DX GAVARION/DX GAVARION DORNADO',

 'dx-trigger-dornado-set':      'DX SETS/DX GAVARION TRIGGER ＆ GAVARION DORNADO SET',

 'dx-emolgear-set-07':          'DX EMOLGEAR SETS/DX EMOLGEAR SET 07',
 'dx-emolgear-raiya-set':       'DX EMOLGEAR SETS/DX EMOLGEAR GAVAN RAIYA SET',

 'dx-random-box-01':            'DX RANDOM BOX/DX RANDOM BOX 01',
 'dx-random-box-02':            'DX RANDOM BOX/DX RANDOM BOX 02',

 'pd-saber-laser':              'PLA DELUXE NEO/PLA DELUXE NEO COSMO GAVARION SABER ＆ GAVARION LASER',

 'sv-raiya':                    'SOFTVINYL/SOFT VINYL GAVAN RAIYA',

 'taf-raiya':                   'TAF/TAF GAVAN RAIYA',

 'gp-random-box-02':            'GP RANDOM BOX/GP RANDOM BOX 02',

 'gp-keychain-01':              'GP GASHAPON/GP KEYCHAIN SET 01',

 'sg-random-box-01':            'SG RANDOM BOX/SG RANDOM BOX 01',

 'sg-yudo-01-infinity':         'SG YU-DO/YU-DO GAVAN INFINITY 01 GAVAN INFINITY',
 'sg-yudo-01-bushido':          'SG YU-DO/YU-DO GAVAN INFINITY 01 GAVAN BUSHIDO',
 'sg-yudo-01-luminous':         'SG YU-DO/YU-DO GAVAN INFINITY 01 GAVAN LUMINOUS',
 'sg-yudo-01-raiya':            'SG YU-DO/YU-DO GAVAN INFINITY 01 GAVAN RAIYA',

 'dx-rifle':                    'DX GAVARION/DX GAVARION RIFLE',
 'dx-saber-dark':               'DX GAVARION/DX GAVARION SABER (DARK VER.)',
 'dx-drill-dark':               'DX GAVARION/DX GAVARION DRILL (DARK VER.)',

 'dx-random-box-03':            'DX RANDOM BOX/DX RANDOM BOX 03',
 'dx-random-box-04':            'DX RANDOM BOX/DX RANDOM BOX 04',

 'pd-drill-crane':              'PLA DELUXE NEO/PLA DELUXE NEO COSMO GAVARION DRILL ＆ GAVARION CRANE',

 'taf-death-gavan':             'TAF/TAF DEATH GAVAN',

 'pd-dornado':                  'PLA DELUXE NEO/PLA DELUXE NEO GAVARION DORNADO',

 'dx-express':                  'DX GAVARION/DX EXPRESS GAVARION',

 'dx-random-box-05':            'DX RANDOM BOX/DX RANDOM BOX 05',
 'dx-random-box-06':            'DX RANDOM BOX/DX RANDOM BOX 06',

 'promo-terebikun':             'EMOLGEAR PROMOCIONALES/TEREBIKUN 2026-06 YAKKAMIN EMOLGEAR SPECIAL VER',

 'memorial-blade':              'MEMORIAL EDITION/GAVARION BLADE MEMORIAL EDITION',

 'dx-random-box-07':            'DX RANDOM BOX/DX RANDOM BOX 07',

 'dx-crane-dark':               'DX GAVARION/DX GAVARION CRANE (DARK VER.)',

 'promo-tv-magazine':           'EMOLGEAR PROMOCIONALES/TV MAGAZINE 2026-07 KIGU EMOLGEAR SPECIAL VER',
 'promo-zeztz':                 'EMOLGEAR PROMOCIONALES/DX SUPERDIMENSIONAL EMOLGEAR GAVAN INFINITY ＆ KAMEN RIDER ZEZTZ SET',

 'sg-minipla-kit02':            'SG MINIPLA/MINIPLA GAVAN INFINITY KIT 02',

 'pd-express':                  'PLA DELUXE NEO/PLA DELUXE NEO EXPRESS GAVARION',

 'sg-minipla-kit03':            'SG MINIPLA/MINIPLA GAVAN INFINITY KIT 03',

 'shf-infinity':                'SHF/SHF GAVAN INFINITY',
 'shf-bushido':                 'SHF/SHF GAVAN BUSHIDO',
 'shf-luminous':                'SHF/SHF GAVAN LUMINOUS',

 'sg-minipla-pb':               'SG MINIPLA/MINIPLA GAVAN INFINITY KIT PB ARC GAVARION',

 'promo-limited-special-color': 'EMOLGEAR PROMOCIONALES/EMOLGEAR LIMITED SPECIAL COLOR',

 'dx-laser-dark':               'DX GAVARION/DX GAVARION LASER (DARK VER.)',

 'dx-blade-dark':               'ARMAS/DX GAVARION BLADE (DARK VER.)',
 'blade-eternity':              'ARMAS/DX GAVARION BLADE (ETERNITY VER.)',
}

# id -> archivo suelto. Ninguno de momento: todos los productos del catalogo
# tienen carpeta propia con varias fotos.
SUELTO = {}

IMG_EXT = ('.jpg', '.jpeg', '.png')


def orden(nombre):
    """PACKAGE primero, luego 01, 02, 03..."""
    stem = os.path.splitext(nombre)[0]
    if stem.upper() == 'PACKAGE':
        return (0, 0)
    return (1, int(stem)) if stem.isdigit() else (2, 0)


def plan():
    """[(pid, ruta, portada, [archivos], es_suelto, error)]

    Para un producto suelto, `ruta` es el archivo y `portada` su nombre.
    """
    filas = []
    for pid, carpeta in sorted(CARPETA.items()):
        full = os.path.join(BASE, carpeta)
        if not os.path.isdir(full):
            filas.append((pid, carpeta, None, [], False, 'CARPETA NO EXISTE'))
            continue
        # Solo originales: los .webp son derivados y contarlos duplicaria cada
        # numero, ademas de arrastrar el -thumb de la portada.
        files = [f for f in os.listdir(full) if f.lower().endswith(IMG_EXT)]
        if not files:
            filas.append((pid, carpeta, None, [], False, 'VACIA'))
            continue
        files.sort(key=orden)
        filas.append((pid, carpeta, files[0], files, False, ''))

    for pid, ruta in sorted(SUELTO.items()):
        full = os.path.join(BASE, ruta)
        if not os.path.isfile(full):
            filas.append((pid, ruta, None, [], True, 'ARCHIVO NO EXISTE'))
            continue
        filas.append((pid, ruta, os.path.basename(ruta), [os.path.basename(ruta)], True, ''))

    return filas


if __name__ == '__main__':
    filas = plan()
    print('%-24s %-50s %-11s %s' % ('PRODUCTO', 'RUTA', 'PORTADA', 'GALERIA'))
    print('-' * 108)
    pkg = uno = total = 0
    peso = 0
    for pid, ruta, portada, files, suelto, err in filas:
        if err:
            print('%-24s %-50s  !! %s' % (pid, ruta[:50], err))
            continue
        if portada.upper().startswith('PACKAGE'):
            pkg += 1
        else:
            uno += 1
        total += len(files)
        base = os.path.dirname(ruta) if suelto else ruta
        peso += os.path.getsize(os.path.join(BASE, base, portada))
        etiqueta = ' (suelto)' if suelto else ''
        print('%-24s %-50s %-11s %d img%s'
              % (pid, ruta[:50], portada[:11], len(files), etiqueta))
    print('-' * 108)
    print('%d productos   portada PACKAGE: %d   portada 01/suelto: %d   imagenes: %d'
          % (len(filas), pkg, uno, total))
    print('Peso de las %d portadas hoy: %.1f MB  ->  se convertiran a WebP'
          % (len(filas), peso / 1048576.0))
