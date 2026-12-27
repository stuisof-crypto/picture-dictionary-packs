#!/usr/bin/env python3
"""Adds a SHA-256 to every file in packs.json and signs the catalog.

The app checks packs.sig against packs.json with its built-in public key, and
each downloaded file against its hash, so a changed file is refused.
Run after any change to a pack:  python3 tool/sign.py /path/to/packs_ed25519.pem
The private key must never be committed.
"""
import base64, glob, hashlib, json, os, sys
from cryptography.hazmat.primitives import serialization

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
if len(sys.argv) != 2:
    sys.exit(__doc__)
key = serialization.load_pem_private_key(open(sys.argv[1], 'rb').read(), password=None)


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


cat = json.load(open('packs.json', encoding='utf-8'))
n = 0
for sec in ('p', 'x'):
    for v in cat.get(sec, {}).values():
        for e in (v, v.get('t')):
            if isinstance(e, dict) and 'file' in e:
                e['h'] = sha(e['file'])
                e['s'] = os.path.getsize(e['file'])
                n += 1
cat['g'] = {os.path.basename(f)[:-5]: sha(f) for f in sorted(glob.glob('gl/*.json'))}
body = json.dumps(cat, ensure_ascii=False, separators=(',', ':')).encode()
open('packs.json', 'wb').write(body)
open('packs.sig', 'w').write(base64.b64encode(key.sign(body)).decode() + '\n')
print(f'signed: {n} packs, {len(cat["g"])} glossaries')
