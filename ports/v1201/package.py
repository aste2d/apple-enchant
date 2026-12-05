"""Package the verified 1.20.1 full mods. No 1.20.1 datapack is published."""
import hashlib,json,sys,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def package(tests):
 results=[];manifest=[]
 for loader in ['fabric','quilt','forge']:
  folder=tests/loader/'1.20.1';r=json.loads((folder/'result.json').read_text());log=(folder/'gameplay.log').read_text()
  assert r['startup'] and r.get('gameplay') and not r['errors'] and all(r['cooking_outputs'].values()),r
  assert 'APPLE_NATIVE_EXTENDED_PASS' in log and 'APPLE_ASSERT_resource_pack_http_sha1' in log
  for lang in ['zh_cn','zh_tw','ja_jp','en_us']:assert 'APPLE_ASSERT_menu_language_'+lang in log
  r.pop('log',None);r.update(java=17,extended_gameplay=True,menu_languages=['en_us','zh_cn','zh_tw','ja_jp']);results.append(r)
  if loader=='quilt':continue
  base='apple-enchant-1.3.0+1.20.1-fabric-quilt.jar' if loader=='fabric' else 'apple-enchant-1.3.3+1.20.1-forge.jar'
  source=ROOT/'build/releases'/base;assert source.read_bytes()==(folder/'mods'/base).read_bytes(),'Artifact changed since testing'
  target=source.with_name(base.replace('1.3.0+','1.3.3+'))
  if target!=source:
   with zipfile.ZipFile(source) as old,zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as new:
    for entry in old.infolist():
     data=old.read(entry.filename)
     if entry.filename=='fabric.mod.json':
      meta=json.loads(data);meta['version']='1.3.3+1.20.1';data=json.dumps(meta,indent=2).encode()
     new.writestr(entry,data)
  manifest.append(dict(version='1.3.3+mc1.20.1-'+('fabric-quilt' if loader=='fabric' else 'forge'),games=['1.20.1'],loaders=['fabric','quilt'] if loader=='fabric' else ['forge'],file=target.name,size=target.stat().st_size,sha512=hashlib.sha512(target.read_bytes()).hexdigest()))
 (ROOT/'docs/release-manifest-1.3.3.json').write_text(json.dumps(manifest,indent=2)+'\n')
 (ROOT/'docs/compatibility-1.20.1.json').write_text(json.dumps(results,indent=2)+'\n')
 print('Verified 3 loader runs; packaged 2 full-mod artifacts.')
if __name__=='__main__':package(Path(sys.argv[1]))
