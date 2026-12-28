"""Rebuild the candidate index. No abstracts or patient data are redistributed."""
import argparse, hashlib, tempfile
import concurrent.futures as futures
import datetime, json, os, re, time, html
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
out=Path(__file__).resolve().parents[1]/'dist/data'
cache=None
snapshot_files=('candidates.json','search.json')

queries={
'ad':'TITLE_ABS:alzheimer* AND (TITLE_ABS:"machine learning" OR TITLE_ABS:"deep learning" OR TITLE_ABS:"artificial intelligence" OR TITLE_ABS:"large language model" OR TITLE_ABS:"neural network" OR TITLE_ABS:"natural language processing")',
'lm':'(TITLE_ABS:alzheimer* OR TITLE_ABS:dementia) AND (TITLE_ABS:"large language model" OR TITLE_ABS:"large language models" OR TITLE_ABS:LLM OR TITLE_ABS:LLMs OR TITLE_ABS:ChatGPT OR TITLE_ABS:"foundation model" OR TITLE_ABS:"foundation models" OR TITLE_ABS:agentic OR TITLE_ABS:"multi-agent")',
'extended':'TITLE_ABS:alzheimer* AND (TITLE_ABS:"neural networks" OR TITLE_ABS:"convolutional neural network" OR TITLE_ABS:"vision transformer" OR TITLE_ABS:"random forest" OR TITLE_ABS:"support vector machine" OR TITLE_ABS:"graph neural network" OR TITLE_ABS:"self-supervised learning" OR TITLE_ABS:"federated learning" OR TITLE_ABS:"representation learning" OR TITLE_ABS:"generative AI" OR TITLE_ABS:"reinforcement learning" OR TITLE_ABS:"multimodal learning" OR TITLE_ABS:"transfer learning" OR TITLE_ABS:"computer-aided diagnosis" OR TITLE_ABS:"computer vision")',
'agent':'(TITLE_ABS:alzheimer* OR TITLE_ABS:dementia OR TITLE_ABS:"mild cognitive impairment") AND (TITLE_ABS:"generative AI" OR TITLE_ABS:"vision language model" OR TITLE_ABS:"generative artificial intelligence" OR TITLE_ABS:"retrieval augmented generation" OR TITLE_ABS:"GPT-4" OR TITLE_ABS:"conversational agent" OR TITLE_ABS:"AI agent" OR TITLE_ABS:"language model" OR TITLE_ABS:"language models" OR TITLE_ABS:"foundation model" OR TITLE_ABS:"multiagent" OR TITLE_ABS:"chatbot" OR TITLE_ABS:"AI agents")'}
# A notice may be indexed as an erratum even when the publisher title says retraction.
# PMID 43234708, https://doi.org/10.1016/j.compbiomed.2026.112175
def linked_hold(doi, pmid):
    return doi.lower() == '10.1016/j.compbiomed.2025.110248' or str(pmid) == '40359673'

def harvest(name):
    q=queries[name]
    cursor=None
    collected=[]
    seen=set()
    while True:
        page=len(seen)
        filename=cache/(name+str(page)+'.json')
        args=dict(query=q,format='json',pageSize=1000)
        if cursor: args.update(cursorMark=cursor)
        url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urlencode(args)
        for retry in range(4):
            try:
                raw=filename.read_bytes() if filename.exists() else urlopen(url,timeout=55).read()
                batch=json.loads(raw)
                if 'hitCount' not in batch: raise ValueError(raw[:100])
                if not filename.exists(): filename.write_bytes(raw)
                break
            except Exception as e:
                if retry==3: raise
                print(name,e,flush=True)
                time.sleep(2**retry)
        if not page: count=batch['hitCount']
        request=batch.get('request',{})
        if (count!=batch['hitCount'] or request.get('queryString')!=q
                or request.get('cursorMark')!=(cursor or '*')):
            raise ValueError('Inconsistent Europe PMC page, retry with a fresh cache: '+name)
        records=batch['resultList']['result']
        print(name,page,count,len(records),flush=True)
        collected.extend(records)
        cursor=batch.get('nextCursorMark')
        if not records or len(collected)>=count or not cursor or cursor in seen: break
        seen.add(cursor)
        time.sleep(.25)
    return name,count,collected
def clean(t):
    return ' '.join(re.sub('<[^>]*>','',html.unescape(t or '')).split())
def load_watch():
    import csv
    url='https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retraction_watch.csv?ref_type=heads&inline=false'
    watch=cache/'watch.csv'
    if not watch.exists():
        watch.write_bytes(urlopen(url,timeout=180).read())
    flags={}
    with watch.open(encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            for key in (r['OriginalPaperDOI'].strip().lower(),r['OriginalPaperPubMedID'].strip()):
                if key not in ('','0','unavailable') and (key.startswith('10.') or key.isdigit()):
                    flags.setdefault(key,[]).append([r['RetractionNature'],r['RetractionDOI'],r['Record ID']])
    if len(flags)<1000: raise RuntimeError('Review required: incomplete notice metadata')
    return flags
def arxiv():
    from xml.etree import ElementTree as ET
    q='(ti:alzheimer OR ti:dementia) AND (all:"machine learning" OR all:"deep learning" OR all:"artificial intelligence" OR all:"neural" OR all:"transformer" OR all:agent OR all:agents OR all:agentic OR all:LLM OR all:"language model" OR all:"foundation model")'
    qs={'ax':q,'axlm':'(ti:alzheimer OR ti:dementia) AND (all:agent OR all:agents OR all:agentic OR all:LLM OR all:"language model" OR all:"foundation model")'}
    for name,query in qs.items():
        rows=[]
        count=None
        batchsize=400 if name=='ax' else 500
        while True:
            f=cache/('axlm.xml' if name=='axlm' and not rows else name+str(len(rows))+'.xml')
            if not f.exists():
                time.sleep(4)
                url='https://export.arxiv.org/api/query?'+urlencode(dict(search_query=query,start=len(rows),max_results=batchsize,sortBy='submittedDate',sortOrder='descending'))
                f.write_bytes(urlopen(url,timeout=120).read())
            feed=ET.parse(f).getroot()
            total=int(feed.findtext('{*}totalResults'))
            if count is None: count=total
            if total!=count or int(feed.findtext('{*}startIndex'))!=len(rows):
                raise ValueError('Inconsistent arXiv page, retry with a fresh cache: '+name)
            entries=feed.findall('{*}entry')
            if not entries:break
            for e in entries:
                key=e.findtext('{*}id').split('/abs/')[-1]
                url='https://arxiv.org/abs/'+re.sub('v[0-9]+$','',key)
                rows.append([e.findtext('{*}published')[:10],clean(e.findtext('{*}title')),'arXiv','',url,'预印本',[name],bool(re.search(r'(?:has been|is being|was) withdrawn|withdrawn by|withdrawn at',e.findtext('{*}comment','')+' '+e.findtext('{*}summary',''),re.I))])
            if len(rows)>=count:break
        yield name,query,count,rows
def collect(end, papers):
    import collections
    index,report={},{}
    flags=load_watch()
    removed=collections.defaultdict(set)
    def add(name,r,reason=None):
        stats=report[name]
        key=r[3] or r[4]
        if reason:
            stats['excluded']+=1
            removed[reason].add(key)
        elif key in index:
            stats['merged']+=1
            if name not in index[key][-1]:index[key][-1].append(name)
        else:
            stats['added']+=1
            index[key]=r
    def record(name,query,count,rows):
        identifiers={(r['source'],r['id']) if isinstance(r,dict) else r[4] for r in rows}
        if not count or count!=len(rows) or count!=len(identifiers):
            raise ValueError('Empty, incomplete or duplicate pages in '+name)
        report[name]={'query':query,'hits':count,'retrieved':len(rows),'excluded':0,'merged':0,'added':0}
    with futures.ThreadPoolExecutor(3) as pool:
        for name,count,rows in pool.map(harvest,queries):
            record(name,queries[name],count,rows)
            for r in rows:
                t=clean(r.get('title'))
                dt=r.get('firstPublicationDate','')
                typ=r.get('pubType','').lower()
                u='https://europepmc.org/article/'+r['source']+'/'+r['id']
                doi=(r.get('doi') or '').lower()
                kind='预印本' if 'preprint' in typ or r['source']=='PPR' else '综述' if 'review' in typ else '文献记录'
                reason=None
                if 'retracted publication' in typ or t.lower().startswith(('retracted:', 'withdrawn:')): reason='撤回或撤稿标记'
                elif re.search('retraction|erratum|expression of concern|correction|corrigendum',typ) or re.match(r'((publisher|author) )?(retraction|withdrawal|expression of concern|correction|corrigendum|erratum)\b',t,re.I): reason='通知或勘误条目'
                elif linked_hold(doi,r.get('pmid')):reason='关联通知暂停展示'
                elif doi in flags or r.get('pmid') in flags:reason='需复核的外部通知'
                elif not t or not dt or dt>end:reason='日期或字段'
                add(name,[dt,t,clean(r.get('journalTitle')) or r['source'],doi,u,kind,[name]],reason)
    for name,query,count,rows in arxiv():
        record(name,query,count,rows)
        for r in rows:
            withdrawn=r.pop()
            add(name,r,'预印本撤回标记' if withdrawn else '日期或字段' if not r[0] or not r[1] or r[0]>end else None)
    records=sorted(index.values(),reverse=True)
    if not records: raise ValueError('All results empty after filtering')
    audit={k:len(v) for k,v in removed.items()}
    stats=dict(date=end,source='Europe PMC + arXiv',counts=report,total=len(index),
               focused=sum(bool(set(x[-1])&{'agent','lm','axlm'}) for x in records),
               exclusions=audit,first=records[-1][0],latest=records[0][0])
    matches={}
    for paper in papers:
        markers={str(paper.get('doi') or '').lower(),str(paper.get('pmid') or '')}
        u=paper['url']
        if u.startswith('https://arxiv.org/abs/'):
            markers.add(re.sub('v[0-9]+$','',u))
        for marker in sorted(markers-{''}):
            notes=[k for k,ids in removed.items() if marker in ids and k!='日期或字段']
            if marker in flags or notes:
                matches.setdefault(paper['id'],[]).append({
                    'id':marker,'markers':notes,'external_notices':flags.get(marker,[])})
    return records,stats,{k:sorted(ids) for k,ids in removed.items()},matches


def ids_by_key(rows):
    index={r[3] or r[4]:r for r in rows}
    if not rows or len(index)!=len(rows):
        raise ValueError('Missing or duplicate candidate identifiers')
    return index


def digest(payload):
    return {name:hashlib.sha256(blob).hexdigest() for name,blob in payload.items()}


def read_snapshot(directory):
    return {name:(directory/name).read_bytes() for name in snapshot_files}


def compare(old,new,removed,notices):
    old_stats=json.loads(old['search.json'])
    new_stats=json.loads(new['search.json'])
    previous=ids_by_key(json.loads(old['candidates.json']))
    current=ids_by_key(json.loads(new['candidates.json']))
    if new_stats['date']<old_stats['date']:
        raise ValueError('Refusing to replace the index with an older snapshot')
    if old_stats['total']!=len(previous) or new_stats['total']!=len(current):
        raise ValueError('Snapshot counts and contents disagree')
    if old_stats['counts'].keys()!=new_stats['counts'].keys():
        raise ValueError('Unexpected change in query coverage')
    for name,stats in new_stats['counts'].items():
        if (not stats['hits'] or stats['hits']!=stats['retrieved'] or
                stats['hits']!=stats['excluded']+stats['merged']+stats['added']):
            raise ValueError('Inconsistent source statistics: '+name)
    return {
        'previous_date':old_stats['date'],'date':new_stats['date'],
        'baseline_sha256':digest(old),'staged_sha256':digest(new),
        'added':sorted(current.keys()-previous.keys()),
        'removed':sorted(previous.keys()-current.keys()),
        'changed':sorted(k for k in current.keys()&previous.keys() if current[k]!=previous[k]),
        'excluded_by_reason':removed,'curated_notice_matches':notices,
    }


def stage(directory):
    global cache
    directory.mkdir(exist_ok=True,parents=True)
    if any(directory.iterdir()):
        raise ValueError('Choose an empty staging directory')
    baseline=read_snapshot(out)
    papers=json.loads((out/'papers.json').read_text(encoding='utf8'))
    local=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    end=datetime.date.fromisoformat(os.environ.get('ATLAS_DATE',local.date().isoformat())).isoformat()
    if os.environ.get('ATLAS_CACHE'):
        cache=Path(os.environ['ATLAS_CACHE'])
        cache.mkdir(exist_ok=True,parents=True)
        print('Using explicit cache', cache, flush=True)
        records,stats,excluded,notices=collect(end,papers)
    else:
        with tempfile.TemporaryDirectory(prefix='atlas-fetch-') as fresh:
            cache=Path(fresh)
            records,stats,excluded,notices=collect(end,papers)
    payload={name:json.dumps(obj,ensure_ascii=False,indent=indent,separators=(',',':')).encode('utf8')
             for name,obj,indent in [('candidates.json',records,None),('search.json',stats,2)]}
    review=compare(baseline,payload,excluded,notices)
    for name,blob in payload.items():
        (directory/name).write_bytes(blob)
    (directory/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding='utf8')
    print('Review directory:',directory)
    print('Changes:',{k:len(review[k]) for k in ['added','removed','changed','curated_notice_matches']})
    if notices:
        raise ValueError('Check curated notices before proceeding. See review.json')


def apply_stage(directory):
    old=read_snapshot(out)
    new=read_snapshot(directory)
    review=json.loads((directory/'review.json').read_text(encoding='utf8'))
    if review['baseline_sha256']!=digest(old) or review['staged_sha256']!=digest(new):
        raise ValueError('Index changed after staging. Regenerate and review again.')
    if review['curated_notice_matches']:
        raise ValueError('Resolve curated notice matches and rerun the harvest')
    if review!=compare(old,new,review['excluded_by_reason'],review['curated_notice_matches']):
        raise ValueError('Review file does not match the candidate deltas')
    with tempfile.TemporaryDirectory(dir=out.parent,prefix='.atlas-apply-') as scratch:
        temp=Path(scratch)
        for name in snapshot_files:
            (temp/name).write_bytes(new[name])
            (temp/(name+'.backup')).write_bytes(old[name])
        if read_snapshot(out)!=old: raise ValueError('Source changed during review')
        done=[]
        try:
            for name in snapshot_files:
                (temp/name).replace(out/name)
                done.append(name)
        except BaseException:
            for name in done:
                (temp/(name+'.backup')).replace(out/name)
            raise
    print('Updated local candidate index only:',review['date'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--output',type=Path,help='Stage in a new or empty directory. Default: unique temporary directory.')
    group.add_argument('--apply',type=Path,help='Apply a previously reviewed stage to the local index only.')
    args=parser.parse_args()
    if args.apply:
        apply_stage(args.apply)
    else:
        directory=args.output or Path(tempfile.mkdtemp(prefix='atlas-review-'))
        print('Staging in',directory,flush=True)
        stage(directory)


if __name__=='__main__':main()
