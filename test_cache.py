import unittest,runpy,tempfile,pathlib
G=runpy.run_path(str(pathlib.Path(__file__).with_name('flutter-turbo')))['dispatch'].__globals__
class Cache(unittest.TestCase):
 def test_content_and_names(self):
  with tempfile.TemporaryDirectory() as t:
   p=pathlib.Path(t); f=p/'a'; f.write_text('a'); a=G['cache_digest'](p,[f]); f.write_text('b'); self.assertNotEqual(a,G['cache_digest'](p,[f])); f.write_text('a'); f.rename(p/'b'); self.assertNotEqual(a,G['cache_digest'](p,[p/'b']))
 def test_generated_excluded(self):
  with tempfile.TemporaryDirectory() as t:
   p=pathlib.Path(t); (p/'build').mkdir(); (p/'build/x').write_text('x'); (p/'pubspec.yaml').write_text('x'); self.assertEqual(G['cache_inputs'](p),[p/'pubspec.yaml'])
