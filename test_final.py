import os, pathlib, runpy, tempfile, unittest
from unittest.mock import patch
G=runpy.run_path(str(pathlib.Path(__file__).with_name('flutter-turbo')))['dispatch'].__globals__
class FinalCache(unittest.TestCase):
 def test_android_reuse_and_invalidation(self):
  with tempfile.TemporaryDirectory() as t:
   root=pathlib.Path(t); home=root/'home'; proj=root/'project'; proj.mkdir(); old=os.getcwd(); os.chdir(proj)
   try:
    (proj/'pubspec.lock').write_text('packages: {}'); source=proj/'main.dart'; source.write_text('a'); calls=[]
    def build(kind,flags):
     calls.append(kind); out=proj/'build/app/outputs/flutter-apk'; out.mkdir(parents=True,exist_ok=True); (out/'app-release.apk').write_bytes(b'apk'); return 0
    with patch.dict(G,{'HOME':home,'project':lambda:None,'capture':lambda _: 'sdk','run_build':build,'post_build':lambda *a:0}):
     self.assertEqual(G['cache_target']('apk',[]),0); self.assertEqual(G['cache_target']('apk',['--reuse']),0); self.assertEqual(len(calls),1)
     source.write_text('b'); G['cache_target']('apk',['--reuse']); self.assertEqual(len(calls),2)
     (proj/'build/app/outputs/flutter-apk/app-release.apk').write_bytes(b'changed'); G['cache_target']('apk',['--reuse']); self.assertEqual(len(calls),3)
     with patch.dict(G,{'run_build':lambda *a:1}): self.assertEqual(G['cache_target']('apk',[]),1)
     G['cache_target']('apk',['--reuse']); self.assertEqual(len(calls),4)
   finally: os.chdir(old)
 def test_ipa_rejected(self):
  with patch.dict(G,{'project':lambda:None}):
   with self.assertRaises(RuntimeError): G['cache_target']('ipa',['--reuse'])
