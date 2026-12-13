import unittest, runpy, pathlib, tempfile, os
from unittest.mock import patch
from contextlib import contextmanager
CLI=pathlib.Path(__file__).with_name('flutter-turbo')
@contextmanager
def cwd(path):
    old=os.getcwd(); os.chdir(path)
    try: yield
    finally: os.chdir(old)
class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.d=runpy.run_path(str(CLI)); self.g=self.d['dispatch'].__globals__
    def test_archive(self):
        with tempfile.TemporaryDirectory() as t, cwd(t):
            pathlib.Path('ios').mkdir()
            with patch.dict(self.g,apple_host=lambda:None,project=lambda:None,record=lambda *a:None), patch.dict(self.g,quiet=lambda args,label: self.assertEqual(args,['flutter','build','ipa','--release','--build-number=70']) or 0):
                self.assertEqual(self.g['archive_build'](['--build-number=70']),0)
    def test_upload_confirmation(self):
        with tempfile.TemporaryDirectory() as t:
            ipa=pathlib.Path(t)/'test.ipa'; ipa.touch()
            with patch.dict(self.g,apple_host=lambda:None,project=lambda:None), patch.dict(os.environ,ASC_KEY_ID='ABC123',ASC_ISSUER_ID='12345678-1234-1234-1234-123456789abc'), patch('builtins.input',return_value='NO'), patch.dict(self.g,quiet=lambda *a:self.fail('Upload must not execute')):
                self.assertEqual(self.g['apple_upload']([str(ipa)]),0)
            calls=[]
            with patch.dict(self.g,apple_host=lambda:None,project=lambda:None,quiet=lambda args,label:calls.append(args) or 0), patch.dict(os.environ,ASC_KEY_ID='ABC123',ASC_ISSUER_ID='12345678-1234-1234-1234-123456789abc'), patch('builtins.input',return_value='UPLOAD'):
                self.assertEqual(self.g['apple_upload']([str(ipa)]),0); self.assertIn('--upload-app',calls[0])
    def test_play_draft(self):
        with tempfile.TemporaryDirectory() as t:
            aab=pathlib.Path(t)/'test.aab'; aab.touch(); key=pathlib.Path(t)/'key.json'; key.touch(); calls=[]
            with patch.dict(self.g,project=lambda:None,quiet=lambda args,label:calls.append(args) or 0), patch('shutil.which',return_value='/fake/fastlane'), patch.dict(os.environ,PLAY_JSON_KEY=str(key)), patch('builtins.input',side_effect=['com.example.app','UPLOAD']):
                self.assertEqual(self.g['play_upload'](['production',str(aab)]),0); self.assertEqual(calls[0][calls[0].index('--release_status')+1],'draft')
    def test_no_stale_ipa(self):
        with tempfile.TemporaryDirectory() as t,cwd(t):
            p=pathlib.Path('build/ios/ipa'); p.mkdir(parents=True); (p/'old.ipa').touch()
            with patch.dict(self.g,apple_host=lambda:None,project=lambda:None,run_build=lambda *a:0,apple_upload=lambda *a:self.fail('Old IPA must not upload')),patch('builtins.input',return_value='y'):
                with self.assertRaises(RuntimeError): self.g['testflight']([])
if __name__=='__main__': unittest.main()
