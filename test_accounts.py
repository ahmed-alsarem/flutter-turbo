import unittest, runpy, pathlib, tempfile, os
from unittest.mock import patch
class AccountsTests(unittest.TestCase):
    @unittest.skipIf(os.name=='nt','Windows saved account ACL support not implemented')
    def test_storage_and_environment(self):
        g=runpy.run_path(str(pathlib.Path(__file__).with_name('flutter-turbo')))['dispatch'].__globals__
        with tempfile.TemporaryDirectory() as t, patch.dict(g,HOME=pathlib.Path(t)):
            p=pathlib.Path(t)/'key.json'; p.write_text('{}'); p.chmod(0o600)
            d=g['account_db'](); d['play']['work']={'path':str(p)}; g['save_accounts'](d)
            self.assertEqual(g['account_db'](),d)
            self.assertEqual((pathlib.Path(t)/'.config/flutter-turbo/accounts.json').stat().st_mode & 0o777,0o600)
            with patch.dict(os.environ,PLAY_JSON_KEY='old'):
                with g['account_environment']('play',d['play']['work']): self.assertEqual(os.environ['PLAY_JSON_KEY'],str(p))
                self.assertEqual(os.environ['PLAY_JSON_KEY'],'old')
            with patch('builtins.input',side_effect=['1','n']): self.assertEqual(g['upload_with_account']('play',lambda *a:self.fail('unexpected upload'),[]),0)
if __name__=='__main__': unittest.main()
