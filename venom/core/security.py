"""Defensive, non-network security and developer utilities."""
import base64
import binascii
import hashlib
import uuid
from pathlib import Path


def sha256_file(file_path):
    path = Path(file_path).expanduser()
    if not path.is_file():
        raise FileNotFoundError("Selected file does not exist.")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def encode_base64(value):
    if not isinstance(value, str):
        raise TypeError("Value must be text.")
    return base64.b64encode(value.encode("utf-8")).decode("ascii")


def decode_base64(value):
    if not isinstance(value, str):
        raise TypeError("Value must be text.")
    try:
        decoded = base64.b64decode(value.encode("ascii"), validate=True)
        return decoded.decode("utf-8")
    except (UnicodeEncodeError, binascii.Error, UnicodeDecodeError) as exc:
        raise ValueError("Input must be valid Base64 containing UTF-8 text.") from exc


def new_uuid():
    return str(uuid.uuid4())
