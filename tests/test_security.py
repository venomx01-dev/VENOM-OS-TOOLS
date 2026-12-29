import hashlib

import pytest

from venom.core.security import decode_base64, encode_base64, new_uuid, sha256_file


def test_base64_round_trip_unicode():
    value = "VENOM OS TOOLS — नमस्ते"
    assert decode_base64(encode_base64(value)) == value


@pytest.mark.parametrize("value", ["%%%", "YWJj$", "////"])
def test_decode_base64_rejects_invalid_or_non_utf8(value):
    with pytest.raises(ValueError):
        decode_base64(value)


def test_sha256_file(tmp_path):
    target = tmp_path / "sample.txt"
    target.write_bytes(b"venom-test")
    assert sha256_file(target) == hashlib.sha256(b"venom-test").hexdigest()


def test_sha256_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        sha256_file(tmp_path / "missing.txt")


def test_uuid_is_valid_and_unique():
    import uuid

    first = new_uuid()
    second = new_uuid()
    assert str(uuid.UUID(first)) == first
    assert first != second
