import json
import subprocess
import sys
import unittest


class CliTests(unittest.TestCase):
    def test_json(self):
        result = subprocess.run([sys.executable, "-m", "lattice_lab", "10", "--backend", "scalar", "--json"], check=True, capture_output=True, text=True)
        self.assertEqual(json.loads(result.stdout)["count"], 317)

    def test_invalid_radius(self):
        result = subprocess.run([sys.executable, "-m", "lattice_lab", "-1"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("radius must be", result.stderr)
