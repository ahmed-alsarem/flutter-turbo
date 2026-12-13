import unittest, runpy, pathlib, tempfile, sys, contextlib, io
G=runpy.run_path(str(pathlib.Path(__file__).with_name('flutter-turbo')))['dispatch'].__globals__
class Universal(unittest.TestCase):
 def test_stream_and_error(self):
  out=io.StringIO(); err=io.StringIO()
  with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
   self.assertEqual(G['quiet']([sys.executable,'-c','print("normal output")'],'test'),0)
   self.assertEqual(G['quiet']([sys.executable,'-c','print("Error: sample"); raise SystemExit(2)'],'test'),2)
  self.assertNotIn('normal output',out.getvalue()); self.assertIn('Error: sample',err.getvalue())
 def test_discovery_size(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=pathlib.Path(tmp); p=root/'sample'; p.mkdir(); (p/'lib').mkdir(); (p/'pubspec.yaml').write_text('dependencies:\n flutter:\n  sdk: flutter\n')
   self.assertEqual(G['discover_projects'](root),[p.resolve()]); self.assertGreater(G['tree_size'](root),0)
if __name__=='__main__': unittest.main()
