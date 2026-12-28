"""Generate a data-free Pages viewer solely from the blank template."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
page = (root / 'atlas.template.html').read_text(encoding='utf-8')

def swap(old, new):
    global page
    if page.count(old) != 1:
        raise ValueError(f'Template changed: {old[:45]}')
    page = page.replace(old, new)

swap('img-src data:', "img-src data:; connect-src 'none'; form-action 'none'; base-uri 'none'")
swap('</style><main>', '''
[hidden]{display:none!important} #welcome{width:min(92%,35rem);margin:10vh auto;padding:clamp(20px,5vw,44px);border:2px solid;border-radius:20px;background:white;box-shadow:6px 6px #19364a}
#welcome h1{line-height:1.1;margin:.6em 0;font:700 clamp(30px,6vw,48px)/1.1 Georgia,serif} #welcome p{max-width:42ch}#welcome label{display:block;font-weight:700;margin:26px 0 6px}#open{width:100%;font-size:16px;min-width:0;padding:6px}#open::file-selector-button{background:#19364a;color:white;border:0;border-radius:6px;padding:12px;cursor:pointer}#err{color:#812611;font-weight:700}#err:empty{display:none}
</style><div id="welcome"><svg viewBox="0 0 160 82" width="124" aria-hidden="true" stroke="#142838" stroke-width="2"><path fill="#99d4fb" d="M80 80H2A78 78 0 0 1 25 25Z"/><path fill="white" d="M80 80L25 25A78 78 0 0 1 80 2Z"/><path fill="#f8b9cf" d="M80 80V2A78 78 0 0 1 135 25Z"/><path fill="#f9d56d" d="M80 80L135 25A78 78 0 0 1 158 80Z"/><path fill="#142838" d="M52 80A28 28 0 0 1 108 80Z"/></svg>
<h1>Les quatre branches</h1><p>Explorez votre arbre, les lieux et les actes de famille.</p><label for="open">Ouvrir mon atlas sur cet appareil</label><input id="open" type="file" accept=".html,.json"><p id="err" role="alert"></p><p class="muted">Choisissez le fichier HTML ou JSON de l’atlas. Il reste sur votre appareil. Le lecteur ne conserve aucune copie après fermeture.</p></div><main hidden><button onclick="location.reload()">Fermer l’atlas</button>''')
swap('const data=@@ATLAS@@,D=data.people,ids=Object.keys(D).map(Number),$', 'let data,D,ids,loc; const $')
a = page.index('const loc=Object.keys(data.coords);')
b = page.index('\n', a)
init = page[a:b].replace('const loc=', 'loc=')
swap(page[a:b], '')
swap('};draw();\n</script>', '''};
// Never insert the supplied HTML. Read only the JSON from an offline edition.
function parseAtlas(text){
  text=text.trim();
  if(text.startsWith('<')){
    const begin="'use strict';const data=", end=',D=data.people,ids=';
    const a=text.indexOf(begin), b=text.lastIndexOf(end);
    if(a<0||b<=a)throw Error();
    text=text.slice(a+begin.length,b);
  }
  const obj=JSON.parse(text);
  if(!obj.people?.[1]||!obj.coords||!Array.isArray(obj.rings))throw Error();
  for(const [id,p] of Object.entries(obj.people)){
    if(!Number.isSafeInteger(+id)||+id<1||String(+id)!==id||typeof p.name!=='string'||
      ![p.info,p.facts,p.refs,p.places,p.risk].every(Array.isArray)||!p.risk.every(Number.isSafeInteger))throw Error();
  }
  return obj;
}
$('open').onchange=async function(){
  const file=this.files[0]; if(!file)return;
  try{
    data=parseAtlas(await file.text());D=data.people;ids=Object.keys(D).map(Number);
    ''' + init + '''
    draw();document.querySelector('main').hidden=false;$('welcome').hidden=true;scrollTo(0,0);
  }catch{ $('err').textContent='Fichier illisible. Choisissez une édition HTML ou JSON de cet atlas.'; }
  finally{this.value=''}
};
</script>''')
subprocess.run(['node','--check'], input=page.split('<script>')[1].split('</script>')[0], text=True, check=True)
folder = root / 'docs'
folder.mkdir(exist_ok=True)
(folder / 'index.html').write_text(page, encoding='utf-8')
(folder / '.nojekyll').touch()
