"""Isolated native-loader recipe/load/reload and optional vanilla-client checks."""
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import urllib.request
import uuid
import zipfile
from datapack import ROOT, TARGETS, build

TEST=Path(os.getenv('APPLE_NATIVE_TEST_ROOT',str(ROOT.parent/'native-tests')))/'datapack'
CACHE=Path(os.getenv('APPLE_TEST_CACHE',str(Path.home()/'Downloads/mooshroom-test')))
JAVA21=next((CACHE/'tools').glob('jdk-*/Contents/Home/bin/java'))
JAVA25=Path('/Library/Java/JavaVirtualMachines/zulu-25.jdk/Contents/Home/bin/java')

def download_server(game,path):
    manifest=json.load(urllib.request.urlopen('https://piston-meta.mojang.com/mc/game/version_manifest_v2.json'))
    v=next(v for v in manifest['versions'] if v['id']==game)
    metadata=json.load(urllib.request.urlopen(v['url']))
    artifact=metadata['downloads']['server']
    content=urllib.request.urlopen(artifact['url']).read()
    assert hashlib.sha1(content).hexdigest()==artifact['sha1']
    path.write_bytes(content)

def test(arg):
    i,spec=arg
    mode,game=spec.split(':',1) if ':' in spec else ('datapack',spec)
    port=int(os.getenv('APPLE_PORT_BASE','26100'))+i
    world=TEST.parent/mode/game; world.mkdir(parents=True,exist_ok=True)
    if os.getenv('APPLE_NATIVE_EXTENDED')=='1':
        (world/'world/aste-apple.properties').unlink(missing_ok=True)
    jar=world/'server.jar'
    if not jar.exists():
        cached=CACHE/f'quilt-{game}/server.jar'
        if cached.exists(): jar.symlink_to(cached)
        else: download_server(game,jar)
    java=JAVA21 if game.startswith('1.') else JAVA25
    if game=='1.20.1':java=Path(os.environ['APPLE_JAVA17_HOME'])/'bin/java' if os.getenv('APPLE_JAVA17_HOME') else next((CACHE/'tools/java17').glob('*/Contents/Home/bin/java'))
    launch=[str(java),'-Xmx850M','-jar',str(jar),'nogui']
    env=dict(os.environ)
    if mode=='datapack':
        dp=world/'world/datapacks/apple-enchant'; dp.parent.mkdir(parents=True,exist_ok=True)
        if dp.exists(): shutil.rmtree(dp)
        shutil.copytree(build(game),dp)
    else:
        mods=world/'mods';mods.mkdir(exist_ok=True)
        if mode in ('fabric','quilt'):
            compiled=ROOT/'build/releases'/f'apple-enchant-1.3.0+{game}-fabric-quilt.jar'
            for previous in mods.glob('apple-enchant-*.jar'):previous.unlink()
            installed=mods/compiled.name
            if mode=='quilt':
                with zipfile.ZipFile(compiled) as src,zipfile.ZipFile(installed,'w',zipfile.ZIP_DEFLATED) as dst:
                    for entry in src.infolist():
                        data=src.read(entry.filename)
                        if entry.filename=='fabric.mod.json':
                            m=json.loads(data);m['depends'].update(fabricloader='>=0.19.5');data=json.dumps(m).encode()
                        dst.writestr(entry,data)
                for name in ('libraries','quilt-server-launch.jar','quilt-server-launcher.properties'):
                    if not (world/name).exists():(world/name).symlink_to(CACHE/f'quilt-{game}'/name)
                launch=[str(java),'-Xmx850M','-jar','quilt-server-launch.jar','nogui']
            else:
                shutil.copy2(compiled,installed)
                launcher=world/'launcher.jar'
                if not launcher.exists():launcher.write_bytes(urllib.request.urlopen(f'https://meta.fabricmc.net/v2/versions/loader/{game}/0.20.1/1.1.2/server/jar').read())
                cached_server=world/'.fabric/server'/f'{game}-server.jar'
                cached_server.parent.mkdir(parents=True,exist_ok=True)
                if not cached_server.exists():cached_server.symlink_to(jar.resolve())
                launch=[str(java),'-Xmx850M','-jar','launcher.jar','nogui']
            api=next((CACHE/f'quilt-{game}/mods').glob('fabric-api-*.jar'))
            shutil.copy2(api,mods/api.name)
        elif mode in ('forge','neoforge'):
            
            compiled=ROOT/'build/releases'/f'apple-enchant-{"1.3.3" if game=="1.20.1" else "1.3.1"}+{game}-{mode}.jar'
            for previous in mods.glob('apple-enchant-*.jar'):previous.unlink()
            shutil.copy2(compiled,mods/compiled.name)
            base=CACHE/(mode+'-'+game)
            for name in ('libraries','run.sh','user_jvm_args.txt',*[p.name for p in base.glob('*-shim.jar')]):
                if not (world/name).exists():(world/name).symlink_to(base/name)
            env.update(PATH=str(java.parent)+':'+env['PATH'],JAVA_HOME=str(java.parents[1]),JDK_JAVA_OPTIONS='-Xmx850m')
            launch=['sh','run.sh','nogui']
        else:raise ValueError(mode)
    (world/'eula.txt').write_text('eula=true\n')
    digest=bytearray(hashlib.md5(b'OfflinePlayer:AppleTest').digest());digest[6]=(digest[6]&15)|48;digest[8]=(digest[8]&63)|128
    (world/'ops.json').write_text(json.dumps([{'uuid':str(uuid.UUID(bytes=bytes(digest))),'name':'AppleTest','level':4,'bypassesPlayerLimit':True}]))
    (world/'server.properties').write_text(f'server-ip=127.0.0.1\nserver-port={port}\nonline-mode=false\nview-distance=2\nsimulation-distance=2\nspawn-protection=0\nlevel-type=minecraft:flat\ngenerator-settings={{"layers":[{{"block":"minecraft:bedrock","height":1}}],"biome":"minecraft:plains"}}\ngenerate-structures=false\nmax-tick-time=-1\n')
    log=world/'acceptance.log'
    with log.open('w') as out:
        proc=subprocess.Popen(launch,cwd=world,stdin=subprocess.PIPE,stdout=out,stderr=subprocess.STDOUT,text=True,env=env)
        def command(c): proc.stdin.write(c+'\n');proc.stdin.flush()
        try:
            deadline=time.monotonic()+120
            while time.monotonic()<deadline:
                if 'Done (' in log.read_text(errors='replace'): break
                if proc.poll() is not None: raise RuntimeError('server exited')
                time.sleep(.25)
            else: raise RuntimeError('startup timeout')
            command('forceload add 0 0')
            time.sleep(1)
            for x,station in enumerate(['furnace','smoker','blast_furnace']):
                command(f'setblock {x} 100 0 minecraft:air')
                command(f'setblock {x} 100 0 minecraft:{station}')
                command(f'item replace block {x} 100 0 container.0 with minecraft:enchanted_golden_apple')
                command(f'item replace block {x} 100 0 container.1 with minecraft:coal')
            time.sleep(33)
            for x in range(3): command(f'data get block {x} 100 0')
            if os.getenv('APPLE_GAMEPLAY')=='1':
                with (world/'gameplay.log').open('w') as botlog:
                    subprocess.run(['/Applications/ChatGPT.app/Contents/Resources/node',str(ROOT/'ports/gameplay.cjs'),game,str(port)],cwd=world,stdout=botlog,stderr=subprocess.STDOUT,timeout=145 if os.getenv('APPLE_NATIVE_EXTENDED')=='1' else 75)
            command('datapack list enabled'); command('reload')
            time.sleep(3)
        except Exception as e: print(game,str(e),flush=True)
        finally:
            if proc.poll() is None:
                command('stop')
                try:proc.wait(timeout=30)
                except subprocess.TimeoutExpired:proc.kill();proc.wait()
    content=log.read_text(errors='replace')
    errors=[x for x in content.splitlines() if '/ERROR' in x or 'Failed to load' in x or 'Couldn\'t load' in x]
    result={'game':game,'mode':mode,'startup':'Done (' in content,'errors':errors,
            'cooking_outputs':{name:('id: "minecraft:'+name+'"') in content for name in ['gold_nugget','apple','poisonous_potato']},'log':str(log)}
    if game=='1.20.1' or TARGETS[game]<57:result['cooking_outputs']['poisonous_potato'] |= 'id: \"minecraft:glistering_melon_slice\"' in content
    result['cooking_outputs']['poisonous_potato'] |= 'id: "aste:shattered_golden_apple"' in content
    if os.getenv('APPLE_GAMEPLAY')=='1' and (world/'gameplay.log').exists():result['gameplay']='APPLE_GAMEPLAY_PASS' in (world/'gameplay.log').read_text(errors='replace')
    (world/'result.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result),flush=True)
    return result

if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        results=list(pool.map(test,enumerate(sys.argv[1:] or TARGETS)))
    if any(not r['startup'] or r['errors'] or not all(r['cooking_outputs'].values()) or r.get('gameplay') is False for r in results):
        raise SystemExit(1)
