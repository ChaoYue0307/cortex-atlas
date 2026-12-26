"""Generate web pilot and bibliographic/Markdown exports from editable UTF-8 sources."""
from pathlib import Path
import json,re,shutil
root=Path(__file__).resolve().parents[1]
dist=root/'dist'
data=dist/'data'
def load(name):
    return json.loads((data/(name+'.json')).read_text(encoding='utf8'))
def write(p,text):
    p.write_text(text,encoding='utf8')
papers=load('papers')
bib=[]
def tex(t):
    return re.sub(r'([&%_#$])',r'\\\1',t)
def person(t):
    return '{'+tex(t)+'}' if len(t)>55 or ',' in t or 'Initiative' in t or 'Study Group' in t else tex(t)
for p in papers:
    key=p['id']
    conf=p['venue'] in ('EMNLP','EMNLP Findings','SIGDIAL','IEEE EMBC')
    typ='misc' if p['kind']=='预印本' else 'inproceedings' if conf else 'article'
    meta={'title':'{'+tex(p['title'])+'}','author':' and '.join(person(x) for x in p['authors'] if x),'year':p['year']}
    meta['howpublished' if typ=='misc' else 'booktitle' if conf else 'journal']=tex(p['venue'])
    if p.get('doi'):meta['doi']=p['doi']
    meta['url']=p['url']
    if p.get('notices'):meta['note']='See correction DOI '+p['notices'][0]['doi']
    if typ=='misc':meta['note']='Preprint'
    bib.append('@'+typ+'{atlas-'+key+',\n  '+',\n  '.join(k+' = {'+str(v)+'}'for k,v in meta.items())+'\n}')
write(dist/'references.bib','\n\n'.join(bib)+'\n')
pilot=json.loads((root/'prototype/corpus.json').read_text(encoding='utf8'))
pilot['answers']=[json.loads(x)for x in (root/'prototype/fixtures/oracle.jsonl').read_text(encoding='utf8').splitlines()]
pilot['notes']=json.loads((root/'docs/Teaching-notes.json').read_text(encoding='utf8'))
write(data/'pilot.json',json.dumps(pilot,ensure_ascii=False,indent=2)+'\n')
shutil.copyfile(root/'docs/Protocol.md',dist/'Protocol.md')
collections={n:{d['id']:d for d in load(n)}for n in ('papers','datasets','benchmarks')}
def links(t,ids):
    recs=[collections[t][x] for x in ids]
    return '、'.join('['+(r['method'] if t=='papers' else r['name'])+']('+r['url']+')' for r in recs)
text=['# 研究提案与验证路径','以下是研究设计建议，尚未证明效果、首创性或临床价值。']
for p in load('proposals'):
    text.extend(['## '+p['title'],'**'+p['track']+'**　'+p['why']])
    for k,n in [('prior','已有工作'),('hypothesis','假设'),('design','实验设计'),('baseline','基线'),('metrics','评价'),('falsifier','停止条件')]:
        text.append('**'+n+'**　'+p[k])
    for k,n in [('papers','对照阅读'),('datasets','数据入口'),('benchmarks','评测先例')]:
        if p[k]:text.append('**'+n+'**　'+links(k,p[k]))
write(root/'docs/Proposals.md','\n\n'.join(text)+'\n')
items=['# 精选文献与解读边界','每条关联原始出处。预印本按所引版本解读。']
for cat in dict.fromkeys(x['topic'] for x in papers):
    items.append('## '+cat)
    for r in papers:
        if r['topic']!=cat:continue
        items+=['### ['+r['title']+']('+r['url']+')',r['venue']+' · '+str(r['year'])+' · '+r['kind']+' · '+r['scope'],'**'+r['method']+'**　'+r['finding'],'**解读边界**　'+r['limit']]
        for note in r.get('notices',[]):items+=['[正式更正]('+note['url']+')　'+note['note']]
write(root/'docs/Papers.md','\n\n'.join(items)+'\n')
for t,name,fields in [('datasets','数据资源',[('region','地区'),('modalities','模态'),('scope','用途'),('access','申请'),('caveat','使用限制')]),('benchmarks','评测方案',[('status','状态'),('task','任务'),('split','划分'),('metrics','评价'),('trap','解读边界')])]:
    text=['# '+name]
    for r in collections[t].values():
        text.append('## ['+r['name']+']('+r['url']+')')
        for k,n in fields:text+=['**'+n+'**　'+('、'.join(r[k]) if isinstance(r[k],list) else r[k])]
        if r.get('extra'):text+=['[补充资料]('+r['extra']+')']
    write(root/('docs/'+t.title()+'.md'),'\n\n'.join(text)+'\n')
