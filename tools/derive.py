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

# Derive the trial interface and the searchable reading guide from the same records.
study=load('trials')
rmap={r['id']:r for r in study['records']}
routes=load('therapy')
stats={k:v for k,v in study.items() if k!='records'}
stats['titles']={k:rmap[k]['title']for k in sorted({k for r in routes for k in r['trials']})}
stats.update(randomized=sum(r['allocation']=='RANDOMIZED' for r in rmap.values()),
             results=sum(r['results'] for r in rmap.values()),
             completed=sum(r['status']=='COMPLETED' for r in rmap.values()))
write(data/'trialStats.json',json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
shutil.copyfile(root/'txpilot/cases.json',data/'txpilot.json')
proposals={x['id']:x for x in load('proposals')}
web='https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#'
guide=['# AI 药物发现与新疗法','[专题检索]('+web+'therapy) · [试验索引]('+web+'trials) · [试答 TrialScope-AD]('+web+'txpilot) · [数据边界](Registry.md)',
       '先看研究能支持哪一项判断，再选择模型和数据。每条的 AI 问题与实验均为研究建议。相关登记不是疗效证明，链接包括启发性对照和后续研究，不一定是所引论文的同一试验。数据源为 ClinicalTrials.gov，处理时间 '+study['version']['dataTimestamp'][:10]+'。']
for x in routes:
    guide.append('## ['+x['title']+']('+web+'therapy/'+x['id']+')')
    guide.append(x['area']+' · '+x['stage']+'　'+x['summary'])
    for field,label in [('ai','AI 可检验的问题'),('gap','证据缺口'),('next','下一项实验')]:
        guide.append('**'+label+'**　'+x[field])
    for field,label in [('papers','代表研究'),('datasets','数据资源'),('benchmarks','可对照的评测')]:
        guide.append('**'+label+'**　'+links(field,x[field]))
    guide.append('**提案**　'+'、'.join('['+proposals[k]['title']+']('+web+'proposals/'+k+')'for k in x['proposals']))
    if x['trials']:guide.append('**相关登记**　'+'、'.join('['+k+'](https://clinicaltrials.gov/study/'+k+')'for k in x['trials']))
    if x['sources']:guide.append('**其他依据**　'+'、'.join('['+a+']('+b+')'for a,b in x['sources']))
write(root/'docs/Therapies.md','\n\n'.join(guide)+'\n')
