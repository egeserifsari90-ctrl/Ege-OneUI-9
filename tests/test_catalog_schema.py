import json
import unittest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
HOSTS = {"samsung.com", "samsungmobilepress.com", "news.samsung.com"}
STATES = {"announced", "rolling_out", "completed", "not_supported"}

def official_url(value):
    try:
        parsed = urlparse(value)
    except (TypeError, ValueError):
        return False
    host = (parsed.hostname or "").lower()
    return parsed.scheme == "https" and any(
        host == allowed or host.endswith("." + allowed) for allowed in HOSTS
    )

class CatalogSchemaTests(unittest.TestCase):
    def load(self, path):
        return json.loads((ROOT / path).read_text(encoding="utf-8"))

    def test_country_catalog_and_source_files(self):
        data = self.load("sistem/ulke-verileri.json")
        self.assertEqual(data["country_count"], len(data["countries"]))
        self.assertEqual(len(data["countries"]), 22)
        seen = set()
        for row in data["countries"]:
            self.assertTrue(row.get("slug"))
            self.assertNotIn(row["slug"], seen)
            seen.add(row["slug"])
            self.assertTrue((ROOT / "ulkeler" / row["file"]).is_file())
            folder = ROOT / row["structured_data_path"]
            for name in ("cihazlar.json", "csc.json", "kaynaklar.json"):
                self.assertTrue((folder / name).is_file())

    def test_central_device_evidence_and_duplicates(self):
        data = self.load("sistem/cihaz-verileri.json")
        self.assertEqual(data["device_count"], len(data["devices"]))
        seen = set()
        for row in data["devices"]:
            for field in ("model_code", "csc", "one_ui_version", "status",
                          "official_source_url", "source_date", "checked_at",
                          "country_code", "country_slug"):
                self.assertTrue(row.get(field), f"Missing {field}: {row}")
            self.assertIn(row["status"], STATES)
            self.assertTrue(official_url(row["official_source_url"]))
            self.assertRegex(row["model_code"], r"^SM-[A-Z0-9]+$")
            self.assertRegex(row["csc"], r"^[A-Z0-9]{3}$")
            key = (row["country_code"], row["csc"], row["model_code"], row["one_ui_version"])
            self.assertNotIn(key, seen, f"Duplicate key: {key}")
            seen.add(key)

    def test_all_country_device_json_files(self):
        files = sorted((ROOT / "ulkeler").glob("*/cihazlar.json"))
        self.assertEqual(len(files), 22)
        for file in files:
            data = json.loads(file.read_text(encoding="utf-8"))
            self.assertIsInstance(data.get("devices", []), list)
            for row in data.get("devices", []):
                self.assertTrue(row.get("model_code"))
                self.assertTrue(row.get("csc"))
                self.assertTrue(official_url(row.get("official_source_url")))

    def test_hong_kong_completed_table(self):
        data = self.load("ulkeler/HK/cihazlar.json")
        rows = data["devices"]
        self.assertEqual(len(rows), 64)
        self.assertEqual(len({row["model_code"] for row in rows}), 64)
        self.assertTrue(all(row["csc"] == "TGY" for row in rows))
        url = "https://www.samsung.com/hk_en/support/newsalert/129982/"
        self.assertTrue(all(row["official_source_url"] == url for row in rows))
        self.assertTrue(all(row["verification_status"] == "verified_against_official_notice" for row in rows))

if __name__ == "__main__":
    unittest.main()
