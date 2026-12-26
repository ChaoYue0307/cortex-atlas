"""Stage a dated ClinicalTrials.gov interventional trial index outside the live directory."""
from pathlib import Path
import argparse, collections, json, re, time
from urllib.parse import urlencode
from urllib.request import urlopen

BASE='https://clinicaltrials.gov/api/v2/'
PARAMS={'query.cond':'Alzheimer Disease','filter.advanced':'AREA[StudyType]INTERVENTIONAL','countTotal':'true','pageSize':300,'sort':'LastUpdatePostDate:desc','fields':'NCTId,BriefTitle,OverallStatus,Phase,DesignPrimaryPurpose,InterventionType,InterventionName,Condition,StudyFirstPostDate,LastUpdatePostDate,HasResults,PrimaryOutcomeMeasure,PrimaryOutcomeTimeFrame,DesignAllocation,EnrollmentCount,EnrollmentType,StudyType'}
PURPOSE={'TREATMENT':'治疗','PREVENTION':'预防','SUPPORTIVE_CARE':'支持照护'}
root=Path(__file__).resolve().parents[1]
def fetch(path):
    for i in range(4):
        try:
            with urlopen(BASE+path,timeout=75) as response:
                return json.load(response)
        except (OSError,ValueError):
            if i==3:raise
            time.sleep(2**i)

def simplify(row,processed):
    p=row['protocolSection']
    i=p['identificationModule']
    s=p['statusModule']
    d=p['designModule']
    design=d.get('designInfo',{})
    purpose=design.get('primaryPurpose','UNSPECIFIED')
    nct=i['nctId']
    if not re.fullmatch('NCT[0-9]{8}',nct) or d.get('studyType')!='INTERVENTIONAL':
        raise ValueError('Invalid trial '+nct)
    posted=s['studyFirstPostDateStruct']['date']
    updated=s['lastUpdatePostDateStruct']['date']
    if not posted<=updated<=processed:raise ValueError('Check processing date '+nct+' '+updated+' '+processed)
    if type(row.get('hasResults')) is not bool:raise ValueError('Missing results flag '+nct)
    interventions=p.get('armsInterventionsModule',{}).get('interventions',[])
    endpoints=p.get('outcomesModule',{}).get('primaryOutcomes',[])
    return dict(id=nct,title=i['briefTitle'],purpose=purpose,status=s['overallStatus'],posted=posted,updated=updated,
        results=row['hasResults'],conditions=p.get('conditionsModule',{}).get('conditions',[]),phases=d.get('phases',[]),
        allocation=design.get('allocation'),size=d.get('enrollmentInfo',{}),interventions=[[a.get('type'),a.get('name')] for a in interventions],
        endpoints=[[a.get('measure'),a.get('timeFrame')] for a in endpoints])

def named_ad(r):
    return 'alzheim' in (r['title']+' '+' '.join(r['conditions'])).casefold()

def retrieve():
    ver=fetch('version')
    day=ver['dataTimestamp'][:10]
    term=dict(PARAMS)
    seen={}
    total=None
    while True:
        batch=fetch('studies?'+urlencode(term))
        if total is None:total=batch['totalCount']
        if total!=batch.get('totalCount',total) or not batch['studies']:raise ValueError('Registry changed during harvest or page missing')
        for row in batch['studies']:
            r=simplify(row,day)
            if r['id'] in seen:raise ValueError('Repeated trial '+r['id'])
            seen[r['id']]=r
        print('Records',len(seen),'of',total,flush=True)
        if 'nextPageToken' not in batch:break
        term['pageToken']=batch['nextPageToken']
        time.sleep(.5)
    if len(seen)!=total or fetch('version')!=ver:raise ValueError('Incomplete or unstable registry snapshot')
    records=sorted([r for r in seen.values() if r['purpose'] in PURPOSE and named_ad(r)],key=lambda r:(r['updated'],r['id']),reverse=True)
    counts=collections.Counter(r['purpose']for r in seen.values())
    return {'source':'ClinicalTrials.gov','version':ver,'query':PARAMS,'purposeCounts':dict(sorted(counts.items())),'selected':PURPOSE,'term':'alzheim','total':total,'included':len(records),'records':records}

def diff(old,new):
    if old and (new['version']['dataTimestamp']<old['version']['dataTimestamp'] or any(old[k]!=new[k] for k in ('query','selected','term'))):
        raise ValueError('Older snapshot or different query')
    before={r['id']:r for r in old.get('records',[])}
    after={r['id']:r for r in new['records']}
    return {'added':sorted(after.keys()-before.keys()),'removed':sorted(before.keys()-after.keys()),
        'changed':{k:sorted(f for f in after[k] if before[k].get(f)!=after[k][f]) for k in sorted(before.keys()&after.keys()) if before[k]!=after[k]}}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    dest=parser.parse_args().output.resolve()
    if dest.is_relative_to(root/'dist'):raise ValueError('Use an empty directory outside dist')
    dest.mkdir(parents=True,exist_ok=True)
    if any(dest.iterdir()):raise ValueError('Output directory must be empty')
    path=root/'dist/data/trials.json'
    baseline=json.loads(path.read_bytes()) if path.exists() else {}
    index=retrieve()
    if not index['included']:raise ValueError('No matching studies')
    review=diff(baseline,index)
    (dest/'review-trials.json').write_text(json.dumps(review,indent=2),encoding='utf8')
    (dest/'trials.json').write_text(json.dumps(index,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf8')
    print(index['version'],index['purposeCounts'],index['included'],{k:len(v) for k,v in review.items()})
if __name__=='__main__':main()
