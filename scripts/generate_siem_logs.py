#!/usr/bin/env python3
"""Deterministic synthetic SIEM log generator for Week 1 Security Lab."""

import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

SEED = 42
OUTPUT_PATH = Path("logs/synthetic_siem.jsonl")


def generate_logs(seed: int = SEED) -> list[dict]:
    rng = random.Random(seed)
    base_time = datetime(2026, 12, 28, 9, 0, 0, tzinfo=timezone.utc)
    events = []

    # 1. Normal baseline traffic (15 events)
    endpoints = ["/api/v1/health", "/api/v1/profile", "/api/v1/dashboard"]
    for i in range(15):
        ts = base_time + timedelta(seconds=i * 20)
        events.append({
            "timestamp": ts.isoformat(),
            "event_type": "http_request",
            "severity": "INFO",
            "src_ip": f"10.0.1.{rng.randint(10, 40)}",
            "user_id": f"usr_{rng.randint(100, 105)}",
            "method": "GET",
            "path": rng.choice(endpoints),
            "status_code": 200,
            "user_agent": "Mozilla/5.0 (compatible; AppClient/1.0)",
        })

    # 2. Auth failure burst / brute-force simulation (6 events)
    attacker_ip = "203.0.113.45"
    for i in range(6):
        ts = base_time + timedelta(minutes=6, seconds=i * 5)
        events.append({
            "timestamp": ts.isoformat(),
            "event_type": "auth_failure",
            "severity": "HIGH",
            "src_ip": attacker_ip,
            "user_id": "usr_admin",
            "method": "POST",
            "path": "/api/v1/auth/login",
            "status_code": 401,
            "reason": "invalid_credentials",
            "attempt": i + 1,
        })

    # 3. IDOR probe simulation (5 events)
    idor_ip = "198.51.100.77"
    for idx, target_id in enumerate(range(1010, 1015)):
        ts = base_time + timedelta(minutes=10, seconds=idx * 4)
        events.append({
            "timestamp": ts.isoformat(),
            "event_type": "idor_probe",
            "severity": "MEDIUM",
            "src_ip": idor_ip,
            "user_id": "usr_102",
            "method": "GET",
            "path": f"/api/v1/invoices/{target_id}",
            "status_code": 403,
            "reason": "unauthorized_resource_access",
        })

    return sorted(events, key=lambda e: e["timestamp"])


def main() -> None:
    events = generate_logs()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        for event in events:
            f.write(json.dumps(event) + "\n")
    print(f"Generated {len(events)} deterministic SIEM events at {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
