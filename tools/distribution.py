"""Generate Homebrew/Scoop recipes for a specific immutable published release asset."""
import argparse, hashlib, pathlib, re, zipfile
p=argparse.ArgumentParser(); p.add_argument('archive',type=pathlib.Path); p.add_argument('--tag',required=True); p.add_argument('--output',type=pathlib.Path,required=True); a=p.parse_args()
if not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+(?:[-.][A-Za-z0-9.-]+)?',a.tag): p.error('Invalid release tag')
if not re.fullmatch(r'[A-Za-z0-9._-]+\.zip',a.archive.name): p.error('Invalid asset name')
with zipfile.ZipFile(a.archive) as z:
    names=z.namelist(); roots={x.split('/')[0] for x in names if x}
    if len(roots)!=1 or not any(x==next(iter(roots))+'/flutter-turbo' for x in names): p.error('Expected single top-level project folder')
    root=next(iter(roots))
    if not re.fullmatch(r'[A-Za-z0-9._-]+',root): p.error('Invalid archive root')
digest=hashlib.sha256(a.archive.read_bytes()).hexdigest(); url=f'https://github.com/ahmed-alsarem/flutter-turbo/releases/download/{a.tag}/{a.archive.name}'
base=pathlib.Path(__file__).resolve().parents[1]/'packaging'; a.output.mkdir(parents=True,exist_ok=True)
for name in ('flutter-turbo.rb','flutter-turbo.json'):
    text=(base/(name+'.template')).read_text().replace('RELEASE_ASSET_URL',url).replace('RELEASE_ASSET_SHA256',digest).replace('"extract_dir": "flutter-turbo-complete"',f'"extract_dir": "{root}"')
    (a.output/name).write_text(text,encoding='utf-8')
print('Recipes generated for',url,'SHA256',digest)
