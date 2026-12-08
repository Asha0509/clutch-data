import base64
import json
import pathlib
import sys

import pytest
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import sign_catalogue as s  # noqa: E402


def test_signature_covers_the_exact_text():
    key = Ed25519PrivateKey.generate()
    sealed = json.loads(s.seal('{"a": "₹1"}', key))
    pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(s.public(key)))
    sig = base64.b64decode(sealed["sig"])
    pub.verify(sig, sealed["catalogue"].encode())
    with pytest.raises(InvalidSignature):
        pub.verify(sig, sealed["catalogue"].replace("1", "2").encode())


def test_differences_name_each_change():
    old = {"version": "1", "cards": [{"id": "a", "fee": 1}, {"id": "b"}]}
    new = {"version": "2", "cards": [{"id": "a", "fee": 2}], "updates": [{"id": "u"}]}
    assert s.differences(old, new) == ["cards a: changed fee", "cards b: removed", "updates u: new"]
