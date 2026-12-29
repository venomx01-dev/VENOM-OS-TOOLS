import pytest

from venom.core.network import _validate_host, dns_lookup


@pytest.mark.parametrize("host", ["", "bad host", "-c", "a" * 254, "bad\x00host"])
def test_validate_host_rejects_invalid_input(host):
    with pytest.raises(ValueError):
        _validate_host(host)


def test_validate_host_trims_outer_whitespace():
    assert _validate_host("  localhost  ") == "localhost"


def test_dns_lookup_resolves_localhost():
    results = dns_lookup("localhost")
    assert results
    assert all(isinstance(item, str) for item in results)
