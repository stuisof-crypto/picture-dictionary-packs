# Picture Dictionary — voice & language packs

Downloadable packs used by the Picture Dictionary Android app.

- `packs.json` — catalogue read by the app (file name, size, version, optional registry entry for new languages)
- `<id>.zip` — voices (`aud/<id>/*.js`) and, for new languages, the text pack (`lang/<id>.js`)

The app downloads from `https://raw.githubusercontent.com/stuisof-crypto/picture-dictionary-packs/main/`.

## Signing

`packs.json` gives every file its SHA-256 (`h`, and `g` for the glossaries in `gl/`), and `packs.sig` is an
Ed25519 signature over the exact bytes of `packs.json`. The app ignores a catalogue whose signature does not
match its built-in public key, and refuses any download whose hash differs from the catalogue.

After changing, adding or removing any pack or glossary, sign again and commit both files together:

    python3 tool/sign.py /path/to/packs_ed25519.pem

The private key is kept by the publisher and is never committed. Without it, no new catalogue can be published;
a new key needs an app update.
