"""Build identical public source snapshots, excluding deployment state and local files."""
import hashlib,json,subprocess,tempfile,shutil,zipfile
from pathlib import Path

base=Path(__file__).resolve().parents[1]
paths=['.gitignore','README.md','dist/index.html','dist/atlas.css','dist/atlas.js','dist/mark.svg','dist/brain.webp','dist/references.bib','dist/Protocol.md','tools/release.py','tools/derive.py','tools/harvest.py','tests/test_atlas.py','prototype/README.md','prototype/demo.py','prototype/test_demo.py','prototype/corpus.json','prototype/fixtures/latest.jsonl','prototype/fixtures/oracle.jsonl']
paths+=['docs/'+k+'.md' for k in ('Agenda','Methods','Papers','Protocol','Datasets','Benchmarks','Proposals')]
paths+=['docs/Teaching-notes.json','docs/Weekly.md','tests/test_refresh.py','dist/data/updates.json']
paths+=['dist/data/'+k+'.json' for k in ('papers','datasets','benchmarks','proposals','search','candidates','pilot')]
paths+=['dist/therapy.js','tools/trials.py','docs/Therapies.md','docs/Registry.md','tests/test_therapy.py']
paths+=['dist/data/'+k+'.json' for k in ('therapy','trials','trialStats','txpilot')]
paths+=['txpilot/'+k for k in ('README.md','cases.json','score.py','test_score.py')]
out=base/'dist'
stamp=json.loads((out/'data/updates.json').read_text(encoding='utf8'))[0]['date']
manifest={'date':stamp,'files':{}}
for name in sorted(paths):
    data=(base/name).read_bytes()
    manifest['files'][name]={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),
        'git_blob':subprocess.check_output(['git','hash-object','--no-filters','--',str(base/name)],text=True).strip()}
if len(paths)!=len(manifest['files']):raise ValueError('Duplicate paths in archive')
(out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf8')
paths.append('dist/manifest.json')
with tempfile.TemporaryDirectory() as tmp:
    temp=Path(tmp)
    for f in paths:
        p=temp/f
        p.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(base/f,p)
    def git(*args):
        subprocess.run(['git',*args],cwd=temp,check=True)
    git('init','-q','-b','main')
    git('add','--all')
    git('-c','user.name=Cortex Atlas','-c','user.email=atlas@example.invalid','-c','commit.gpgsign=false','commit','-q','-m','Cortex Atlas research snapshot '+stamp)
    git('tag','snapshot-'+stamp)
    git('bundle','create',str(out/'Cortex-Atlas.bundle'),'--all')
    git('bundle','verify',str(out/'Cortex-Atlas.bundle'))
    with zipfile.ZipFile(out/'Cortex-Atlas.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for f in paths:z.write(temp/f,'Cortex-Atlas/'+f)
    print('Files',len(paths))
