"""Upload verified release manifests. Credentials stay in the caller's local file."""
import argparse,hashlib,json,re,time,urllib.request,urllib.error,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def run():
 p=argparse.ArgumentParser();p.add_argument('--token-file',required=True,type=Path);p.add_argument('manifests',nargs='+',type=Path);args=p.parse_args()
 match=re.search(r'mrp_[A-Za-z0-9_]+',args.token_file.read_text());assert match,'Missing Modrinth API token'
 headers={'Authorization':match.group(),'User-Agent':'aste2d/AppleEnchant-release/1.3.3'}
 def api(path,data=None,kind='application/json'):
  request=urllib.request.Request('https://api.modrinth.com/v2/'+path,data=data,headers={**headers,'Content-Type':kind})
  with urllib.request.urlopen(request,timeout=120) as response:return json.load(response)
 project=api('project/apple-enchant');versions=api('project/apple-enchant/version');output=[]
 for manifest in args.manifests:
  for row in json.loads(manifest.read_text()):
   file=ROOT/'build/releases'/row['file'];data=file.read_bytes();digest=hashlib.sha512(data).hexdigest();assert digest==row['sha512'],file
   matches=[v for v in versions if v['version_number']==row['version']]
   if matches:
    assert len(matches)==1 and any(f['hashes']['sha512']==digest for f in matches[0]['files']),('Version collision',row['version'])
    version=matches[0];assert set(version['loaders'])==set(row['loaders']) and set(row['games'])<=set(version['game_versions'])
    print('Already published',row['version'],flush=True)
   else:
    dp=row['loaders']==['datapack'];game=row['games'][0]
    changelog='Current Apple Enchant gameplay for Minecraft '+', '.join(row['games'])+'.\n\n'
    changelog+=('Fixed-rule datapack: enchanting, XP recovery and earned advancements. No settings menu or resource pack required.' if dp else 'Full server-side mod with four-language settings, configurable enchanting and cooking, earned advancements, a registered Shattered Golden Apple, optional custom textures and persistent datapack-item migration. No client mod required. This is not a datapack wrapper.')
    if dp and game in ['1.20.5','1.20.6','1.21','1.21.1']:changelog+='\n\nOn this older datapack version, the special apple retains its enchanted glistering-melon appearance and can still be used for vanilla brewing. This tradeoff is intentional. Full mod versions prevent that brewing use.'
    changelog+='\n\nSee the [compatibility and test record](https://github.com/aste2d/apple-enchant/blob/main/docs/COMPATIBILITY.md). Use only one edition in a world; choose the file matching your exact Minecraft version and loader.'
    meta={'name':'Apple Enchant '+row['version'].split('+')[0]+' · '+game+' · '+('/'.join(row['loaders'])),'version_number':row['version'],'changelog':changelog,'dependencies':[{'project_id':'P7dR8mSH','dependency_type':'required'}] if 'fabric' in row['loaders'] else [],'game_versions':row['games'],'version_type':'release','loaders':row['loaders'],'featured':False,'project_id':project['id'],'file_parts':['file'],'primary_file':'file'}
    boundary='AppleEnchant'+uuid.uuid4().hex
    body=(f'--{boundary}\r\nContent-Disposition: form-data; name="data"\r\nContent-Type: application/json\r\n\r\n'.encode()+json.dumps(meta).encode()+f'\r\n--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{file.name}"\r\nContent-Type: application/octet-stream\r\n\r\n'.encode()+data+f'\r\n--{boundary}--\r\n'.encode())
    version=api('version',body,'multipart/form-data; boundary='+boundary);versions.append(version)
    print('Published',row['version'],version['id'],flush=True);time.sleep(.4)
   readback=api('version/'+version['id'])
   assert any(f['hashes']['sha512']==digest for f in readback['files'])
   assert set(readback['loaders'])==set(row['loaders']) and set(row['games'])<=set(readback['game_versions'])
   output.append({**row,'modrinth_id':version['id'],'verified':True})
 (ROOT/'build/modrinth-sync-results.json').write_text(json.dumps(output,indent=2)+'\n')
 print('Verified versions:',len(output),flush=True)
if __name__=='__main__':run()
