from pathlib import Path
import json
import re
from collections import Counter


def get_expected_stats():
    paths, ips, total = Counter(), set(), 0
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_total_requests():
    """Verifies success criterion 1: total_requests corresponds to the total requests count in the log."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    with open(report_path) as f:
        data = json.load(f)
    expected = get_expected_stats()
    assert "total_requests" in data, "Key 'total_requests' is missing from report.json"
    assert data["total_requests"] == expected["total_requests"], (
        f"Incorrect total_requests: expected {expected['total_requests']}, got {data['total_requests']}"
    )


def test_unique_ips():
    """Verifies success criterion 2: unique_ips corresponds to the number of unique IP addresses."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    with open(report_path) as f:
        data = json.load(f)
    expected = get_expected_stats()
    assert "unique_ips" in data, "Key 'unique_ips' is missing from report.json"
    assert data["unique_ips"] == expected["unique_ips"], (
        f"Incorrect unique_ips: expected {expected['unique_ips']}, got {data['unique_ips']}"
    )


def test_top_path():
    """Verifies success criterion 3: top_path corresponds to the most requested URL path."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    with open(report_path) as f:
        data = json.load(f)
    expected = get_expected_stats()
    assert "top_path" in data, "Key 'top_path' is missing from report.json"
    assert data["top_path"] == expected["top_path"], (
        f"Incorrect top_path: expected '{expected['top_path']}', got '{data['top_path']}'"
    )
