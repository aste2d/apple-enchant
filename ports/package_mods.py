"""Finalize shared Fabric/Quilt artifacts; metadata-only adjustment for Quilt's loader shim."""
import json,zipfile,sys
from pathlib import Path
from fabric import ROOT,DEPS
for game in (sys.argv[1:] or DEPS):
 src=ROOT/'build/fabric'/game/'build/libs'/f'apple-enchant-1.3.0+{game}.jar'
 dst=ROOT/'build/releases'/f'apple-enchant-1.3.0+{game}-fabric-quilt.jar'
 with zipfile.ZipFile(src) as original,zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as release:
  for entry in original.infolist():
   data=original.read(entry.filename)
   if entry.filename=='fabric.mod.json':
    m=json.loads(data);m['depends']['fabricloader']='>=0.19.5';data=json.dumps(m,indent=2).encode()
   release.writestr(entry,data)
  release.writestr('LICENSE', (ROOT/'LICENSE').read_bytes())
 print(dst)
