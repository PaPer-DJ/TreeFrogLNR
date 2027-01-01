#!/usr/bin/env python3
"""Validación compartida de la traducción española de FrogUI y PicoArch.

Tras revisar cambios de idioma, actualiza la referencia desde la raíz del proyecto
con python3 tools/clean-base/idioma.py --ui /ruta/a/TreeFrogLNR-UI --actualizar
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

REFERENCE = Path(__file__).with_name('idioma.json')
SPANISH = 'frogui/lang/lnr/es_ES.json'
# Un % final en una etiqueta de volumen no representa un argumento de printf.
FORMAT = re.compile(r"%(?:%|(?:\d+\$)?[-+ #0']*(?:\*(?:\d+\$)?|\d*)"
                    r"(?:\.(?:\*(?:\d+\$)?|\d*))?(?:hh|ll|[hljztL])?[diuoxXfFeEgGaAcspn])")


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Clave de idioma duplicada «{key}»')
        result[key] = value
    return result


def read_pack(data, name):
    """Respetar las restricciones del lector common/i18n.c de ambos menús."""
    if not 0 < len(data) < 32767:
        raise ValueError(f'Tamaño de {name} incompatible con la consola')
    if any(c not in b'"/\\nrt' for c in re.findall(rb'\\(.)', data)):
        raise ValueError(f'{name} contiene escapes incompatibles. Usa UTF-8 literal')
    obj = json.loads(data.decode('utf-8-sig'), object_pairs_hook=unique)
    if not isinstance(obj, dict) or not 0 < len(obj) <= 320:
        raise ValueError(f'{name} debe ser un objeto JSON de hasta 320 entradas')
    for key, text in obj.items():
        if not key.strip() or len(key.encode()) >= 80 or not isinstance(text, str) or not text.strip():
            raise ValueError(f'{name} contiene una clave o un texto no válido «{key}»')
    return obj


def contract(english):
    return {key: FORMAT.findall(english[key]) for key in sorted(english)}


def digest(pack):
    # No penalizar cambios de sangría, orden, BOM o finales de línea.
    canonical = json.dumps(pack, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    return hashlib.sha256(canonical.encode()).hexdigest()


def compare(spanish, formats):
    missing = formats.keys() - spanish.keys()
    if missing:
        raise ValueError('Faltan claves en es_ES.json · ' + ', '.join(sorted(missing)))
    for key, expected in formats.items():
        value = spanish[key]
        if FORMAT.findall(value) != expected or (expected and '%' in FORMAT.sub('', value)):
            raise ValueError(f'Marcadores distintos de en_US.json en «{key}»')


def validate(data):
    """Validar los bytes que irán en la distribución sin acceder al checkout de UI."""
    ref = json.loads(REFERENCE.read_text(encoding='utf-8'), object_pairs_hook=unique)
    spanish = read_pack(data, 'es_ES.json')
    compare(spanish, ref['en_US'])
    if digest(spanish) != ref['es_ES_sha256']:
        raise ValueError('es_ES.json no coincide con la traducción revisada de esta versión')
    return ref['en_US']


def check_ui(ui, *, update=False, copy=None):
    folder = ui/'lang/builtin'
    english = read_pack((folder/'en_US.json').read_bytes(), 'en_US.json')
    data = (folder/'es_ES.json').read_bytes()
    spanish = read_pack(data, 'es_ES.json')
    formats = contract(english)
    compare(spanish, formats)
    if update:
        for key in ('_default.font_name', 'legend.select', 'pico.menu.resume', 'remap.press'):
            if key not in spanish:
                raise ValueError(f'Falta la clave «{key}» en el perfil LNR')
        for key, text in english.items():
            if key.startswith('pico.') and key not in ('pico.control.start', 'pico.control.select') and spanish[key] == text:
                raise ValueError(f'Traducción de pausa pendiente en «{key}»')
        ref = {'es_ES_sha256': digest(spanish), 'en_US': formats}
        REFERENCE.write_text(json.dumps(ref, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    if formats != validate(data):
        raise ValueError('Han cambiado las claves o los marcadores de en_US.json. Revisa idioma.json')
    if copy is not None and copy.read_bytes() != data:
        raise ValueError(f'La copia de es_ES.json no coincide con el original en {copy}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ui', type=Path, required=True)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--actualizar', action='store_true', help='Regenerar idioma.json después de revisar los textos')
    mode.add_argument('--copia', type=Path, help='Comprobar el fichero instalado')
    args = parser.parse_args()
    try:
        check_ui(args.ui, update=args.actualizar, copy=args.copia)
    except (OSError, ValueError) as error:
        parser.exit(1, f'Error de idioma · {error}\n')
