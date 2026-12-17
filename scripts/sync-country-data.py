#!/usr/bin/env python3
"""Build combined country and device data from country Markdown/JSON sources.

Country presence does not prove that every Galaxy model in that market has
received One UI 9.0. Only explicit, source-backed model records are included.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNTRY_DIR = ROOT / "ulkeler"
SYSTEM_DIR = ROOT / "sistem"
COUNTRY_OUTPUT = SYSTEM_DIR / "ulke-verileri.json"
DEVICE_OUTPUT = SYSTEM_DIR / "cihaz-verileri.json"
INDEX = COUNTRY_DIR / "README.md"


def read_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}") from exc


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


def find_structured_country(slug: str, name: str, iso: str) -> tuple[Path | None, dict]:
    candidates = []
    if iso:
        candidates.append(COUNTRY_DIR / iso.upper())
    candidates.append(COUNTRY_DIR / slug.upper())
    candidates.append(COUNTRY_DIR / slug)
    for directory in candidates:
        if directory.is_dir():
            csc_data = read_json(directory / "csc.json")
            device_data = read_json(directory / "cihazlar.json")
            source_data = read_json(directory / "kaynaklar.json")
            return directory, {
                "csc_data": csc_data,
                "device_data": device_data,
                "source_data": source_data,
            }
    return None, {}


def main() -> None:
    if not INDEX.exists():
        raise SystemExit("ulkeler/README.md is missing; refusing to generate an empty index.")

    index_text = INDEX.read_text(encoding="utf-8")
    entries = extract_bullet_links(index_text)
    if not entries:
        raise SystemExit("No country links found in ulkeler/README.md; refusing to overwrite outputs.")

    countries = []
    merged_devices = []
    generated_at = datetime.now(timezone.utc).isoformat()

    for entry in entries:
        content = (COUNTRY_DIR / entry["file"]).read_text(encoding="utf-8")
        name = extract_field(content, "Ülke/bölge") or entry["name"]
        iso = extract_field(content, "ISO kodu")
        csc = extract_field(content, "İzlenen CSC")
        summary = extract_field(content, "Kanıt özeti")
        directory, structured = find_structured_country(entry["slug"], name, iso)

        row = {
            **entry,
            "name": name,
            "iso_code": iso or None,
            "csc": csc or None,
            "evidence_summary": summary or None,
            "status": "needs_model_csc_verification",
            "verification_policy": "Require exact model + active CSC + Samsung official release evidence."
        }

        if directory:
            row["structured_data_path"] = directory.relative_to(ROOT).as_posix()
            csc_items = structured.get("csc_data", {}).get("csc_codes", [])
            if csc_items:
                row["structured_csc_codes"] = csc_items
            sources = structured.get("source_data", {}).get("sources", [])
            if sources:
                row["official_sources"] = sources

            device_items = structured.get("device_data", {}).get("devices", [])
            for device in device_items:
                if not isinstance(device, dict):
                    continue
                merged_devices.append({
                    **device,
                    "country_slug": entry["slug"],
                    "country_name": name,
                    "country_code": iso or None,
                    "data_source_file": (directory / "cihazlar.json").relative_to(ROOT).as_posix(),
                })

        countries.append(row)

    country_payload = {
        "schema_version": 3,
        "generated_at": generated_at,
        "project": "Ege One UI 9.0",
        "source": "ulkeler/*.md, ulkeler/*/cihazlar.json, csc.json and kaynaklar.json",
        "country_count": len(countries),
        "note": "Country catalog only. This does not imply all Samsung devices in a country are updated.",
        "countries": countries,
    }
    device_payload = {
        "schema_version": 2,
        "generated_at": generated_at,
        "source": "Structured country cihazlar.json files",
        "device_count": len(merged_devices),
        "note": "Only explicit device entries are merged. Empty country device files do not imply compatibility.",
        "devices": merged_devices,
    }

    SYSTEM_DIR.mkdir(parents=True, exist_ok=True)
    COUNTRY_OUTPUT.write_text(json.dumps(country_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    DEVICE_OUTPUT.write_text(json.dumps(device_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {COUNTRY_OUTPUT.relative_to(ROOT)} with {len(countries)} countries.")
    print(f"Generated {DEVICE_OUTPUT.relative_to(ROOT)} with {len(merged_devices)} device records.")


if __name__ == "__main__":
    main()
