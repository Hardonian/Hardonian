import importlib.util
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "generate_live_telemetry",
    Path(__file__).parents[1] / "scripts/generate_live_telemetry.py",
)
telemetry = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(telemetry)


def sample_data():
    return {
        "verified_utc": "2026-12-26 22:00 UTC",
        "verified_date": "2026-12-26",
        "pinned_ci": {
            "passing": 6,
            "total": 6,
            "workflows": [],
        },
        "lean": {
            "toolchain": "4.36.0",
            "cardozo_modules": 19,
            "cardozo_theorems": 572,
            "total_non_frontier_files": 43,
            "total_non_frontier_theorems": 1052,
            "sorry_count": 0,
        },
        "releases": {
            "XLAxiom": "v3.3.0",
            "pjrt-xdna2-rs": "v0.2.0",
            "Settler": "v1.6.0",
        },
        "pypi": {
            "xlaxiom": "3.2.0",
            "agentaxiom": "1.0.0",
        },
    }


class LiveTelemetryTests(unittest.TestCase):
    def test_renders_dark_and_light_svgs(self):
        data = sample_data()
        dark = telemetry.render_telemetry_svg(data, theme="dark")
        light = telemetry.render_telemetry_svg(data, theme="light")
        self.assertTrue(dark.startswith("<svg"))
        self.assertTrue(light.startswith("<svg"))
        self.assertIn("Lean 4.36.0 · 0 sorry", dark)
        self.assertIn("1,052 thms", dark)
        self.assertIn("PINNED CI 6/6 PASSING", light)
        self.assertIn("XLAxiom v3.3", light)
        self.assertIn("#070b12", dark)
        self.assertIn("#ffffff", light)

    def test_escapes_xml_characters(self):
        data = sample_data()
        dark = telemetry.render_telemetry_svg(data, theme="dark")
        self.assertIn("&lt; 1 ms Go stream", dark)
        self.assertIn("PROOF &amp; CI TELEMETRY", dark)


if __name__ == "__main__":
    unittest.main()
