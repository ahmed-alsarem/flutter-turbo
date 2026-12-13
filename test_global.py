import unittest, runpy, pathlib, tempfile, hashlib, zipfile, io, contextlib
from unittest.mock import patch
G=runpy.run_path(str(pathlib.Path(__file__).with_name('flutter-turbo')))['dispatch'].__globals__
class Global(unittest.TestCase):
 def test_database_preview_failure_stops(self):
  with patch.dict(G,{'project':lambda:None}), patch.dict(G,{'external':lambda *a,**k: calls.append(a) or 2}):
   calls=[]; self.assertEqual(G['supabase_action']('push'),2); self.assertEqual(calls,[('supabase',['db','push','--dry-run','--remote'])])
 def test_database_preview_then_confirmed_adapter(self):
  calls=[]
  with patch.dict(G,{'project':lambda:None,'external':lambda *a,**k: calls.append(a) or 0}):
   self.assertEqual(G['supabase_action']('push'),0)
  self.assertEqual(calls[1],('supabase',['db','push','--remote'],True))
 def test_firebase_account_switch(self):
  with patch.dict(G,{'external':lambda *a,**k:a}), patch('builtins.input',return_value='demo@example.com'):
   self.assertEqual(G['firebase_action']('switch'),('firebase',['login:use','demo@example.com']))
 def test_checksum_and_artifact(self):
  with tempfile.TemporaryDirectory() as temp:
   p=pathlib.Path(temp)/'sample.apk'
   with zipfile.ZipFile(p,'w') as z: z.writestr('assets/demo','hello')
   with contextlib.redirect_stdout(io.StringIO()) as out:
    self.assertEqual(G['artifact_report']([str(p)]),0)
    self.assertEqual(G['checksum']([str(p),hashlib.sha256(p.read_bytes()).hexdigest()]),0)
    self.assertEqual(G['checksum']([str(p),'0'*64]),1)
   self.assertIn('assets',out.getvalue())
 def test_scan_hides_values(self):
  import os
  cwd=os.getcwd()
  with tempfile.TemporaryDirectory() as temp:
   try:
    os.chdir(temp); pathlib.Path('x.txt').write_text('sb_secret_abcdefghijklmnop123456')
    with patch.dict(G,{'project':lambda:None,'capture':lambda a:'x.txt\0'}), contextlib.redirect_stdout(io.StringIO()) as out:
     self.assertEqual(G['security_scan'](),1)
    self.assertNotIn('abcdefghijklmnop123456',out.getvalue())
   finally: os.chdir(cwd)
 def test_cancel_mutation(self):
  with patch('builtins.input',return_value='n'), patch.dict(G,{'call':lambda *a,**k:self.fail('must not execute')}), patch.object(G['shutil'],'which',return_value='/mock/tool'):
   self.assertEqual(G['confirm_run'](['supabase','db','push'],'test',True),0)
if __name__=='__main__': unittest.main()
