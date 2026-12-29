from venom.core.system_info import system_snapshot, to_gb


def test_to_gb_conversion():
    assert to_gb(1024 ** 3) == 1


def test_system_snapshot_has_expected_metrics():
    data = system_snapshot()
    for key in ("os", "machine", "hostname", "cpu", "ram", "disk",
                "ram_used_gb", "ram_total_gb", "disk_used_gb", "disk_total_gb"):
        assert key in data
    assert 0 <= data["cpu"] <= 100
    assert 0 <= data["ram"] <= 100
    assert 0 <= data["disk"] <= 100
