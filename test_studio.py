import unittest, runpy, pathlib, tempfile, hashlib, io
from unittest.mock import patch
G=runpy.run_path(str(pathlib.Path(__file__).with_name('flutter-turbo')))['dispatch'].__globals__
class Studio(unittest.TestCase):
 def test_ssh_rejects_injection(self):
  with self.assertRaises(RuntimeError): G['studio_ssh'](['user@host','/tmp/x;bad','web'])
 def test_ssh_confirmation_adapter(self):
  with patch.dict(G,{'confirm_run':lambda *a:a}):
   r=G['studio_ssh'](['user@host','/tmp/project','apk']); self.assertIn('StrictHostKeyChecking=yes',r[0]); self.assertIn('--no-install',r[0][-1])
 def test_supabase_profile_preview_failure(self):
  with patch.dict(G,{'project':lambda:None,'external':lambda *a:3}): self.assertEqual(G['studio_supabase'](['push','work']),3)
 def test_preferences(self):
  with tempfile.TemporaryDirectory() as t, patch.dict(G,{'settings_path':lambda:pathlib.Path(t)/'settings.json'}):
   G['studio_preferences'](['language','ar']); self.assertEqual(G['studio_settings']()['language'],'ar')
 def test_update_rejects_bad_hash(self):
  with self.assertRaises(RuntimeError): G['studio_update'](['v3.0.0','bad'])
 def test_plugin_requires_absolute_path(self):
  with self.assertRaises(RuntimeError): G['studio_plugin'](['some-tool'])
