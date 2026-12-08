"""Sign catalogue.json so phones accept it. This is the approval step: 0.2.0+ only
reads catalogue.signed.json, and only with a signature from the offline key.

    uv run python tools/sign_catalogue.py            # show what would change on phones
    uv run python tools/sign_catalogue.py --approve  # sign it
    uv run python tools/sign_catalogue.py --new-key  # once: make the key, print the public half

The key lives outside every repo, in ~/.clutch/catalogue.key. Never commit, upload or
send it. Lost = phones keep their last card data until they install a new app.
"""

import argparse
import base64
import json
import os
import pathlib
import sys

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_catalogue import OUT, validate  # noqa: E402

KEY = pathlib.Path.home() / ".clutch/catalogue.key"
SIGNED = OUT.with_name("catalogue.signed.json")


def public(key):
    return base64.b64encode(key.public_key().public_bytes_raw()).decode()


def seal(text, key):
    sig = base64.b64encode(key.sign(text.encode("utf-8"))).decode()
    return json.dumps({"sig": sig, "catalogue": text}, ensure_ascii=False)


def differences(old, new):
    """What phones would see change, one line each."""
    out = []
    for part in sorted((old.keys() | new.keys()) - {"version", "generated_at"}):
        a, b = old.get(part), new.get(part)
        if a == b:
            continue
        if not (isinstance(b or a, list) and all("id" in x for x in (a or []) + (b or []))):
            out.append(f"{part}: changed")
            continue
        ids = lambda xs: {(x["id"], x.get("effective_from")): x for x in xs or []}
        x, y = ids(a), ids(b)
        for k in sorted(x.keys() | y.keys(), key=str):
            if x.get(k) == y.get(k):
                continue
            what = "new" if k not in x else "removed" if k not in y else "changed"
            fields = [f for f in sorted(x[k].keys() | y[k].keys()) if x[k].get(f) != y[k].get(f)] if what == "changed" else []
            out.append(f"{part} {k[0]}: {what} {', '.join(fields)}".rstrip())
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--approve", action="store_true")
    ap.add_argument("--new-key", action="store_true")
    a = ap.parse_args()
    if a.new_key:
        KEY.parent.mkdir(mode=0o700, exist_ok=True)
        # O_EXCL: never overwrite a key phones already trust.
        fd = os.open(KEY, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        key = Ed25519PrivateKey.generate()
        with os.fdopen(fd, "w") as f:
            f.write(base64.b64encode(key.private_bytes_raw()).decode() + "\n")
        print("public key for the app:", public(key))
        return
    text = OUT.read_text(encoding="utf-8")
    new = json.loads(text)
    errs = validate(new)
    if errs:
        sys.exit("\n".join(["ERROR: not signing a broken catalogue", *errs]))
    old = json.loads(json.loads(SIGNED.read_text(encoding="utf-8"))["catalogue"]) if SIGNED.exists() else {}
    print(f"{old.get('version', 'nothing signed yet')} -> {new['version']}")
    print("\n".join(differences(old, new)) if old else "first signature: everything is new")
    if not a.approve:
        print("\nNot signed. Run again with --approve to send this to phones.")
        return
    key = Ed25519PrivateKey.from_private_bytes(base64.b64decode(KEY.read_text()))
    SIGNED.write_text(seal(text, key), encoding="utf-8")
    print("signed:", SIGNED.name, "· commit and push it")


if __name__ == "__main__":
    main()
