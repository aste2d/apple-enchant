"""Promote tested legacy ports to 1.3.2 without changing their compiled gameplay."""
import hashlib,json,re,sys,zipfile
from pathlib import Path
from datapack import ROOT
GAMES=['1.20.5','1.20.6','1.21','1.21.1','1.21.2','1.21.3']
VERSION='1.3.2'

def package(tests):
    manifests=[];results=[]
    for game in GAMES:
        for loader in ['fabric','quilt','forge','neoforge','datapack']:
            if loader=='forge' and game in ['1.20.5','1.21.2']:continue
            result=json.loads((tests/loader/game/'result.json').read_text())
            assert result['startup'] and not result['errors'] and all(result['cooking_outputs'].values()),(game,loader,result)
            if loader in ['fabric','quilt','datapack']:assert result.get('gameplay'),(game,loader,'gameplay')
            result.pop('log',None);results.append(result)
            if loader=='quilt':continue
            native=loader in ['forge','neoforge'];base='1.3.1' if native else '1.3.0'
            suffix='fabric-quilt' if loader=='fabric' else loader;ext='zip' if loader=='datapack' else 'jar'
            name=f'apple-enchant-{VERSION}+{game}-{suffix}.{ext}'
            src=ROOT/'build/releases'/f'apple-enchant-{base}+{game}-{suffix}.{ext}'
            dst=ROOT/'build/releases'/name
            if loader!='datapack':
                installed=tests/loader/game/'mods'/src.name
                assert installed.read_bytes()==src.read_bytes(),f'{game} {loader}: changed since test'
            with zipfile.ZipFile(src) as old,zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as new:
                for entry in old.infolist():
                    data=old.read(entry.filename)
                    if entry.filename=='LICENSE':data=(ROOT/'LICENSE').read_bytes()
                    elif entry.filename=='fabric.mod.json':
                        meta=json.loads(data);meta['version']=VERSION+'+'+game;data=json.dumps(meta,indent=2).encode()
                    elif entry.filename in ['META-INF/mods.toml','META-INF/neoforge.mods.toml']:
                        data=re.sub(rb'version="1\.3\.1\+',b'version="'+VERSION.encode()+b'+',data)
                    elif entry.filename=='pack.mcmeta':data=data.replace(b'Apple Enchant 1.3.0',b'Apple Enchant '+VERSION.encode())
                    new.writestr(entry,data)
            manifests.append(dict(version=VERSION+'+mc'+game+'-'+suffix,games=[game],loaders=['fabric','quilt'] if loader=='fabric' else [loader],file=name,size=dst.stat().st_size,sha512=hashlib.sha512(dst.read_bytes()).hexdigest()))
    (ROOT/'docs/release-manifest-1.3.2.json').write_text(json.dumps(manifests,indent=2)+'\n')
    (ROOT/'docs/legacy-compatibility-results.json').write_text(json.dumps(results,indent=2)+'\n')
    print(f'{len(manifests)} artifacts; {len(results)} loader/version checks')
if __name__=='__main__':package(Path(sys.argv[1]))
