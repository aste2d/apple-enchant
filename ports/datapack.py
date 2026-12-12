"""Build version-specific fixed-rule datapacks; never broaden tags blindly."""
import fcntl
import copy
import io
import json
from pathlib import Path
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {'1.20.5':41, '1.20.6':41, '1.21':48, '1.21.1':48, '1.21.2':57, '1.21.3':57, '1.21.4':61, '1.21.5':71,
           '1.21.6':80, '1.21.7':81, '1.21.8':81, '1.21.9':88,
           '1.21.10':88, '1.21.11':94, '26.1':101, '26.1.1':101,
           '26.1.2':101, '26.2':107, '26.3':121, '26.4':129}

def text_legacy(value):
    if isinstance(value, list): return [text_legacy(x) for x in value]
    if not isinstance(value, dict): return value
    out = {k:text_legacy(v) for k,v in value.items()}
    if 'hover_event' in out:
        e=out.pop('hover_event'); e['contents']=e.pop('value'); out['hoverEvent']=e
    if 'click_event' in out:
        e=out.pop('click_event'); e['value']=e.pop('url'); out['clickEvent']=e
    return out

def transform(value, fmt):
    if isinstance(value,list): return [transform(v,fmt) for v in value]
    if not isinstance(value,dict): return value
    out={k:transform(v,fmt) for k,v in value.items()}
    if fmt<121 and out.get('type') in ('minecraft:filtered','minecraft:sequence','minecraft:set_item','minecraft:set_components'):
        out['function']=out.pop('type')
        if 'on_pass' in out:out['modifier']=out.pop('on_pass')
    if fmt<121 and out.get('type')=='minecraft:entity_properties':
        out['condition']=out.pop('type')
    if fmt<57:
        if 'minecraft:consumable' in out:
            effects=out.pop('minecraft:consumable')['on_consume_effects'][0]['effects']
            out['minecraft:food']['effects']=[{'effect':e,'probability':1.0} for e in effects]
        out.pop('minecraft:item_model',None)
        if out.get('id')=='minecraft:poisonous_potato':out['id']='minecraft:glistering_melon_slice'
        if isinstance(out.get('ingredient'),str):out['ingredient']={'item':out['ingredient']}
    if fmt<61 and isinstance(out.get('minecraft:item_model'),str):
        namespace,model=out['minecraft:item_model'].split(':',1)
        if not model.startswith('item/'):out['minecraft:item_model']=namespace+':item/'+model
    if fmt<71:
        out=text_legacy(out)
        for key in ['minecraft:custom_name','minecraft:item_name']:
            if key in out and not isinstance(out[key],str):
                out[key]=json.dumps(out[key],ensure_ascii=False,separators=(',',':'))
    return out

def _build(game):
    fmt=TARGETS[game]
    dest=ROOT/'build/datapacks'/game
    if dest.exists(): shutil.rmtree(dest)
    shutil.copytree(ROOT/'datapack/template',dest)
    shutil.copy(ROOT/'pack.png',dest/'pack.png')
    shutil.copy(ROOT/'LICENSE',dest/'LICENSE')
    pack={'description':'Apple Enchant 1.3.0 · Datapack edition'}
    if fmt>=88: pack.update(min_format=fmt,max_format=[fmt,1])
    else: pack['pack_format']=fmt
    (dest/'pack.mcmeta').write_text(json.dumps({'pack':pack},indent=2)+'\n')
    for p in dest.rglob('*.json'):
        data=transform(json.loads(p.read_text()),fmt)
        if fmt<121 and data.get('type') in ('minecraft:smoking','minecraft:blasting'):
            data['cookingtime']//=2
        if p.name=='root.json' and 'display' in data:
            data['display']['background']=('minecraft:textures/block/moss_block.png'
                if fmt<71 else 'minecraft:block/moss_block')
        # The plural recipe predicate was added after the original single-ID form.
        if p.name=='recover.json' and 'criteria' in data and fmt<121:
            data['criteria']={k:{'trigger':'minecraft:recipe_crafted',
                'conditions':{'recipe_id':'aste:apple_'+k}}
                for k in ('furnace','smoker','blast_furnace')}
            data['requirements']=[list(data['criteria'])]
        p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    if fmt<121:
        migration=dest/'data/aste/function/apple_enchant/migrate.mcfunction'
        body=migration.read_text()
        for group,count in [('inventory',27),('hotbar',9)]:
            body=body.replace(f'item modify entity @s {group}.* aste:apple_enchant/migrate',
                '\n'.join(f'item modify entity @s {group}.{i} aste:apple_enchant/migrate' for i in range(count)))
        migration.write_text(body)
    if fmt<57:
        # Old datapacks already use melon carriers; do not create a self-migrating loop.
        for relative in ['advancement/apple_enchant/internal/legacy_item.json',
                         'item_modifier/apple_enchant/migrate.json','function/apple_enchant/migrate.mcfunction']:
            (dest/'data/aste'/relative).unlink()
    if fmt<48:
        for namespace in (dest/'data').iterdir():
            for singular in ['advancement','recipe','function','predicate','item_modifier']:
                folder=namespace/singular
                if folder.exists():folder.rename(folder.with_name(singular+'s'))
            folder=namespace/'tags/function'
            if folder.exists():folder.rename(folder.with_name('functions'))
    release=ROOT/'build/releases'/f'apple-enchant-1.3.0+{game}-datapack.zip'
    release.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(release,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(dest.rglob('*')):
            if p.is_file(): z.write(p,p.relative_to(dest))
    print(release)
    return dest

def build(game):
    locks=ROOT/'build/locks';locks.mkdir(parents=True,exist_ok=True)
    with (locks/(game+'.lock')).open('w') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        return _build(game)

if __name__=='__main__':
    for game in sys.argv[1:] or TARGETS: build(game)
