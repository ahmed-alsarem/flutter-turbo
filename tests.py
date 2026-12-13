import unittest, tempfile, pathlib, os, subprocess, sys
CLI=pathlib.Path(__file__).resolve().parent/'flutter-turbo'
class Smoke(unittest.TestCase):
 def test_workflow(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=pathlib.Path(tmp); (root/'pubspec.yaml').write_text('name: demo\nversion: 1.2.3+4\n'); (root/'web').mkdir(); (root/'bin').mkdir()
   f=root/'bin/flutter'; f.write_text('#!/bin/sh\ncase "$1" in\n build) mkdir -p build/web; echo hello > build/web/index.html; echo "Built web";;\n clean) rm -rf build;;\n analyze) echo "Error: mock diagnostic"; exit 2;;\n *) echo OK;;\nesac\n'); f.chmod(0o755)
   if os.name=='nt':
    f.unlink()
    (root/'bin/flutter.bat').write_text('@echo off\nif "%1"=="build" (\n mkdir build\\web 2>nul\n echo hello>build\\web\\index.html\n echo Built web\n)\nif "%1"=="clean" rmdir /s /q build\nif "%1"=="analyze" (\n echo Error: mock diagnostic\n exit /b 2\n)\nexit /b 0\n')
   env=dict(os.environ,PATH=str(root/'bin')+os.pathsep+os.environ['PATH'],FLUTTER_TURBO_HOME=str(root/'state'))
   def run(*args,stdin=None): return subprocess.run([sys.executable,str(CLI),*args],cwd=root,env=env,text=True,input=stdin,capture_output=True)
   self.assertEqual(run('--version').returncode,0)
   self.assertEqual(run('web').returncode,0)
   self.assertIn('PASS',run('history').stdout)
   self.assertEqual(run('all').returncode,0)
   self.assertEqual(run('projects','add','.').returncode,0)
   self.assertEqual(run('release-version',stdin='1\nweb\ny\n').returncode,0)
   self.assertEqual(run('smart-clean',stdin='1\ny\n').returncode,0)
   self.assertFalse((root/'build/web').exists())
   r=run('analyze'); self.assertEqual(r.returncode,2); self.assertIn('mock diagnostic',r.stderr)
   self.assertEqual(run('clean',stdin='y\n').returncode,0)
   self.assertEqual(run('build','web').returncode,0)
   self.assertIn('SDK & Update Center',run(stdin='0\n').stdout)
   self.assertIn('Install NDK version',run('sdk',stdin='0\n').stdout)
   self.assertEqual(run('upgrade','flutter',stdin='n\n').returncode,0)
   self.assertEqual(run('upgrade','flutter',stdin='y\n').returncode,0)
if __name__=='__main__': unittest.main()
