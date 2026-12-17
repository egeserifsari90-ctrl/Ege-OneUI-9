import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CatalogSchemaTests(unittest.TestCase):
    def load_json(self, relative_path):
        with (ROOT / relative_path).open(encoding="utf-8") as handle:
            return json.load(handle)

    def test_country_catalog_shape(self):
        data = self.load_json("sistem/ulke-verileri.json")
        self.assertIsInstance(data.get("countries"), list)
        self.assertEqual(data.get("country_count"), len(data["countries"]))
        self.assertGreater(len(data["countries"]), 0)
        for row in data["countries"]:
            self.assertTrue(row.get("slug"))
            self.assertTrue(row.get("file"))
            self.assertEqual(
                row.get("status"),
                "needs_model_csc_verification",
                "Country presence must not be treated as model-level support."
            )

    def test_device_catalog_shape_and_evidence(self):
        data = self.load_json("sistem/cihaz-verileri.json")
        self.assertIsInstance(data.get("devices"), list)
        self.assertEqual(data.get("device_count"), len(data["devices"]))
        for row in data["devices"]:
            for field in (
                "model_code", "csc", "one_ui_version", "status",
                "official_source_url", "source_date", "checked_at"
            ):
                self.assertTrue(row.get(field), f"Missing {field}: {row}")
            self.assertTrue(row["official_source_url"].startswith("https://"))

    def test_country_device_sources_are_well_formed(self):
        country_dirs = [
            path.parent for path in (ROOT / "ulkeler").glob("*/cihazlar.json")
        ]
        for directory in country_dirs:
            with (directory / "cihazlar.json").open(encoding="utf-8") as handle:
                data = json.load(handle)
            self.assertIsInstance(data.get("devices", []), list)
            for row in data.get("devices", []):
                self.assertTrue(row.get("model_code"))
                self.assertTrue(row.get("csc"))
                self.assertTrue(row.get("official_source_url", "").startswith("https://"))


if __name__ == "__main__":
    unittest.main()
