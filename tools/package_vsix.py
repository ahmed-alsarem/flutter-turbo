import json, zipfile, pathlib, xml.etree.ElementTree as E
root=pathlib.Path(__file__).resolve().parents[1]; src=root/'vscode'; p=json.loads((src/'package.json').read_text()); ns='http://schemas.microsoft.com/developer/vsx-schema/2011'; E.register_namespace('',ns)
def tag(n): return '{'+ns+'}'+n
m=E.Element(tag('PackageManifest'),Version='2.0.0'); meta=E.SubElement(m,tag('Metadata')); E.SubElement(meta,tag('Identity'),Id=p['name'],Version=p['version'],Publisher=p['publisher'],Language='en-US'); E.SubElement(meta,tag('DisplayName')).text=p['displayName']; E.SubElement(meta,tag('Description')).text=p['description']; props=E.SubElement(meta,tag('Properties')); E.SubElement(props,tag('Property'),Id='Microsoft.VisualStudio.Code.Engine',Value=p['engines']['vscode']); ins=E.SubElement(m,tag('Installation')); E.SubElement(ins,tag('InstallationTarget'),Id='Microsoft.VisualStudio.Code'); E.SubElement(m,tag('Dependencies')); assets=E.SubElement(m,tag('Assets')); E.SubElement(assets,tag('Asset'),Type='Microsoft.VisualStudio.Code.Manifest',Path='extension/package.json',Addressable='true'); E.SubElement(assets,tag('Asset'),Type='Microsoft.VisualStudio.Services.Content.Details',Path='extension/README.md',Addressable='true')
ct=E.Element('Types',xmlns='http://schemas.openxmlformats.org/package/2006/content-types');
for ext,typ in [('vsixmanifest','text/xml'),('json','application/json'),('js','application/javascript'),('md','text/markdown'),('svg','image/svg+xml')]: E.SubElement(ct,'Default',Extension='.'+ext,ContentType=typ)
output=root/'flutter-turbo-3.0.0.vsix'
with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('extension.vsixmanifest',E.tostring(m,encoding='utf-8',xml_declaration=True)); z.writestr('[Content_Types].xml',E.tostring(ct,encoding='utf-8',xml_declaration=True))
 for f in sorted(src.iterdir()):
  if f.is_file() and f.suffix in ('.json','.js','.md','.svg'): z.write(f,'extension/'+f.name)
with zipfile.ZipFile(output) as z: assert z.testzip() is None; assert json.loads(z.read('extension/package.json'))['version']==p['version']; E.fromstring(z.read('extension.vsixmanifest'))
print(output)
