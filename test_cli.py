import json
import subprocess
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).parent
class TestCLI(unittest.TestCase):
 def test_example(self):
  r=subprocess.run([sys.executable,str(ROOT/"cli.py"),str(ROOT/"examples"/"input.json")],cwd=ROOT,capture_output=True,text=True,encoding="utf-8")
  self.assertEqual(r.returncode,0,r.stderr)
  self.assertIsNotNone(json.loads(r.stdout))
 def test_missing_file(self):
  r=subprocess.run([sys.executable,str(ROOT/"cli.py"),str(ROOT/"examples"/"not-present.json")],cwd=ROOT,capture_output=True,text=True,encoding="utf-8")
  self.assertEqual(r.returncode,2)
