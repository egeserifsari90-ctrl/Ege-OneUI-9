#!/usr/bin/env python3
"""Build sistem/ulke-verileri.json from ulkeler/*.md country records.

The Markdown is treated as a catalog of country records, not as proof that
all Galaxy models in a country have received One UI 9.0.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNTRY_DIR = ROOT / "ulkeler"
OUTPUT = ROOT / "sistem" / "ulke-verileri.json"
INDEX = COUNTRY_DIR / "README.md"


def extract_bullet_links(text: str) -> list[dict[str, str]]:
    rows = []
    for label, href in re.findall(r"^- \[([^\]]+)\]\(([^)]+\.md)\)", text, re.M):
        path = (COUNTRY_DIR / href).resolve()
        if path.parent != COUNTRY_DIR.resolve() or not path.is_file():
            continue
        rows.append({"name": label.strip(), "file": path.name, "slug": path.stem})
    return rows


def extract_field(text: str, label: str) -> str:
    match = re.search(rf"^- \*\*{re.escape(label)}:\*\*\s*(.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def main() -> None:
    if not INDEX.exists():
        raise SystemExit("ulkeler/README.md is missing; refusing to generate an empty index.")

    index_text = INDEX.read_text(encoding="utf-8")
    entries = extract_bullet_links(index_text)
    countries = []

    for entry in entries:
        content = (COUNTRY_DIR / entry["file"]).read_text(encoding="utf-8")
        name = extract_field(content, "Ülke/bölge") or entry["name"]
        iso = extract_field(content, "ISO kodu")
        csc = extract_field(content, "İzlenen CSC")
        summary = extract_field(content, "Kanıt özeti")
        countries.append({
            **entry,
            "name": name,
            "iso_code": iso or None,
            "csc": csc or None,
            "evidence_summary": summary or None,
            "status": "needs_model_csc_verification",
            "verification_policy": "A country page does not confirm every model; require exact model + CSC + Samsung official release evidence."
        })

    payload = {
        "schema_version": 2,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": "Ege One UI 9.0",
        "source": "ulkeler/*.md plus ulkeler/README.md",
        "country_count": len(countries),
        "note": "Country catalog only. This does not imply all Samsung devices in a country are updated.",
        "countries": countries,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {OUTPUT.relative_to(ROOT)} with {len(countries)} country records.")


if __name__ == "__main__":
    main()
