"""Package the fixed-rule datapack for loaders, without claiming mod UI support."""
import fcntl
import json
import sys
import zipfile
from datapack import ROOT, TARGETS, _build

def _build_wrapper(game):
    _build(game)
    src=ROOT/'build/releases'/f'apple-enchant-1.3.0+{game}-datapack.zip'
    dest=src.with_name(f'apple-enchant-1.3.0+{game}-datapack-mod.jar')
    description='Fixed-rule datapack edition. Enchant golden apples and recover experience. No custom settings menu or resource pack.'
    meta={'schemaVersion':1,'id':'mr_apple_enchant','version':'1.3.0+'+game,
          'name':'Apple Enchant','description':description,'authors':['aste','KituneFox'],
          'license':'LicenseRef-All-Rights-Reserved','icon':'pack.png','environment':'server',
          'contact':{'homepage':'https://modrinth.com/datapack/apple-enchant'},
          'depends':{'minecraft':game,'fabric-resource-loader-v0':'*'},
          'breaks':{'apple_enchant':'*'}}
    quilt={'schema_version':1,'quilt_loader':{'group':'uk.aste','id':'mr_apple_enchant',
       'version':'1.3.0+'+game,'metadata':{'name':'Apple Enchant','description':description,
       'contributors':{'aste':'Author','KituneFox':'Original contributor'},'icon':'pack.png',
       'license':'LicenseRef-All-Rights-Reserved'},'intermediate_mappings':'net.fabricmc:intermediary',
       'depends':[{'id':'minecraft','versions':game},{'id':'quilt_resource_loader','versions':'*','unless':'fabric-resource-loader-v0'}]}}
    with zipfile.ZipFile(src) as srcz,zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
        for info in srcz.infolist():z.writestr(info,srcz.read(info.filename))
        z.writestr('fabric.mod.json',json.dumps(meta,indent=2))
        z.writestr('quilt.mod.json',json.dumps(quilt,indent=2))
        for name,loader,minimum in [('mods.toml','lowcodefml','40'),('neoforge.mods.toml','javafml','1')]:
            z.writestr('META-INF/'+name,f'''modLoader = "{loader}"
loaderVersion = "[{minimum},)"
license = "LicenseRef-All-Rights-Reserved"
showAsResourcePack = false
[[mods]]
modId = "mr_apple_enchant"
version = "1.3.0+{game}"
displayName = "Apple Enchant"
description = "{description}"
logoFile = "pack.png"
authors = "aste, KituneFox"
displayURL = "https://modrinth.com/datapack/apple-enchant"
[[dependencies.mr_apple_enchant]]
modId = "minecraft"
mandatory = true
type = "required"
versionRange = "[{game}]"
ordering = "NONE"
side = "SERVER"
''')
    print(dest)
    return dest

def build_wrapper(game):
    locks=ROOT/'build/locks';locks.mkdir(parents=True,exist_ok=True)
    with (locks/(game+'.lock')).open('w') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        return _build_wrapper(game)

if __name__=='__main__':
    for game in sys.argv[1:] or TARGETS:build_wrapper(game)
