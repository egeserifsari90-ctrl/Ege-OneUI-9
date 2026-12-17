#!/usr/bin/env python3
"""Aggregate verified device rows from country JSON files.

Only explicit model/CSC records with an official source URL are copied.
Country presence or a marketing announcement never implies device support.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNTRY_ROOT = ROOT / "ulkeler"
OUTPUT = ROOT / "sistem" / "cihaz-verileri.json"
REQUIRED = ("device_name", "model_code", "csc", "one_ui_version", "status", "official_source_url")
ALLOWED = {"announced", "rolling_out", "completed", "not_supported"}


def main() -> None:
    records = []
    sources = []
    for file in sorted(COUNTRY_ROOT.glob("*/cihazlar.json")):
        data = json.loads(file.read_text(encoding="utf-8"))
        country = data.get("country") or file.parent.name
        country_code = data.get("country_code") or file.parent.name.upper()
        for row in data.get("devices", []):
            missing = [key for key in REQUIRED if not row.get(key)]
            if missing:
                raise SystemExit(f"{file}: device row missing required fields: {', '.join(missing)}")
            if row["status"] not in ALLOWED:
                raise SystemExit(f"{file}: unsupported status {row['status']!r}")
            if not str(row["official_source_url"]).startswith("https://"):
                raise SystemExit(f"{file}: official_source_url must be HTTPS")
            records.append({"country": country, "country_code": country_code, **row})
        sources.append({"country": country, "country_code": country_code, "file": str(file.relative_to(ROOT))})

    payload = {
        "schema_version": 2,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": "Ege One UI 9.0",
        "source": "ulkeler/*/cihazlar.json",
        "country_files_scanned": sources,
        "device_count": len(records),
        "note": "Only explicit model/CSC records with an HTTPS official source are included. Empty country files do not imply device support.",
        "devices": records,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    print(f"Aggregated {len(records)} verified device records from {len(sources)} country files.")


if __name__ == "__main__":
    main()
