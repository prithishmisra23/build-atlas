import json
import tempfile
import unittest
from pathlib import Path
from app import load_config
class ConfigTests(unittest.TestCase):
 def test_defaults(self): self.assertEqual(load_config(environ={})["port"],8000)
 def test_precedence(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp)/"c.json"; p.write_text(json.dumps({"port":9000}),encoding="utf-8")
   self.assertEqual(load_config(p,{"APP_PORT":"7000"})["port"],7000)
 def test_unknown_keys(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp)/"c.json"; p.write_text('{"debug":true}',encoding="utf-8")
   with self.assertRaises(ValueError): load_config(p,{})
 def test_invalid_port(self):
  with self.assertRaises(ValueError): load_config(environ={"APP_PORT":"99999"})
if __name__=="__main__": unittest.main()
