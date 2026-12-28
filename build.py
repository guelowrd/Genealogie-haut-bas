"""Assemble a private, local HTML file. Never write into the code repository."""
import json,sys,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
src,dst=map(lambda s:Path(s).resolve(),sys.argv[1:])
if root in dst.parents or root in src.parents or dst==src or dst.suffix!='.html':raise ValueError('Inputs and output must be outside the repository')
a=json.loads(src.read_text());people=a['people']
for i,r in people.items():
 k=int(i); assert k>0 and (k==1 or str(k//2) in people)
 assert r['name'] and len(r['info'])==3 and isinstance(r['risk'],list)
 assert all(t in a['coords'] for t in r['places'])
for t,(lon,lat,url) in a['coords'].items():assert -180<=lon<=180 and -90<=lat<=90
out=(root/'atlas.template.html').read_text().replace('@@ATLAS@@',json.dumps(a,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
subprocess.run(['node','--check'],input=out.split('<script>')[1].split('</script>')[0],text=True,check=True)
with dst.open('x') as h:h.write(out)
