import json
import unittest
from pathlib import Path
from urllib.parse import urlparse
import re

root=Path(__file__).resolve().parents[1]
base=root/'dist'/'data'
d={p.stem: json.loads(p.read_text(encoding='utf8')) for p in base.glob('*.json')}

class AtlasTest(unittest.TestCase):
    def test_bibliography(self):
        seen=set()
        bib=(root/'dist/references.bib').read_text(encoding='utf8')
        for p in d['papers']:
            self.assertTrue(p['authors'] and p['verified'] and p['limit'] and p['finding'])
            for id in (p['title'].casefold(),p['url'],p.get('doi'),p.get('pmid')):
                if id:
                    self.assertNotIn(id,seen)
                    seen.add(id)
            self.assertIn('atlas-'+p['id']+',',bib)
            if 'arxiv.org/' in p['url']: self.assertEqual(p['kind'],'预印本')
            self.assertLessEqual(p.get('versionDate',''),d['search']['date'])
    def test_links(self):
        for name in ('datasets','benchmarks','papers','proposals'):
            self.assertEqual(len(set(x['id']for x in d[name])),len(d[name]))
            for x in d[name]:
                for k in ('url','extra','alt'):
                    if k in x:
                        a=urlparse(x[k])
                        self.assertEqual(a.scheme,'https')
                        self.assertTrue(a.netloc and not a.username)
        for x in d['proposals']:
            self.assertTrue(x['falsifier'] and x['papers'] and x['baseline'] and x['metrics'])
            for target in ('datasets','benchmarks','papers'):
                self.assertTrue(set(x[target])<={a['id'] for a in d[target]})
    def test_curation(self):
        m={x['id']:x for x in d['papers']}
        self.assertEqual(m['fang-network']['notices'][0]['doi'],'10.1038/s43587-023-00396-z')
        self.assertEqual(m['tripod-ai']['notices'][0]['doi'],'10.1136/bmj.q902')
        for x in m.values():
            self.assertTrue(set(x.get('related',[]))<=set(m))
    def test_index(self):
        s=d['search']
        self.assertEqual(s['total'],len(d['candidates']))
        self.assertEqual(s['total'],sum(x['added']for x in s['counts'].values()))
        for x in s['counts'].values():
            self.assertEqual(x['added']+x['merged']+x['excluded'],x['hits'])
        ix=set()
        for dt,title,venue,doi,url,kind,queries in d['candidates']:
            self.assertLessEqual(dt,s['date'])
            self.assertNotIn(doi or url,ix)
            self.assertNotRegex(title,r'(?i)^(retracted:|withdrawn:|retraction notice)')
            ix.add(doi or url)
            self.assertTrue(set(queries)<=s['counts'].keys())
    def test_candidate_holds(self):
        holds=d['search'].get('holds',[])
        rows=[r for r in d['candidates'] if any(x['doi']==r[3] or r[4].endswith('/MED/'+x['pmid']) for x in holds)]
        self.assertEqual(len(rows),len(holds))
        self.assertFalse({x['pmid'] for x in holds} & {p.get('pmid') for p in d['papers']})
        self.assertFalse({x['doi'] for x in holds} & {p.get('doi') for p in d['papers']})

    def test_pilot(self):
        pilot=d['pilot']
        self.assertEqual(pilot['papers'],json.loads((root/'prototype/corpus.json').read_text(encoding='utf8'))['papers'])
        self.assertEqual(len(pilot['answers']),len(pilot['cases'])*2)
        self.assertEqual(len(pilot['cases']),len(pilot['notes']))
        self.assertTrue(set(pilot['papers'])<={p.get('pmid') for p in d['papers']})
    def test_updates(self):
        from datetime import date
        dates=[date.fromisoformat(x['date']) for x in d['updates']]
        self.assertEqual(dates, sorted(dates,reverse=True))
        self.assertGreaterEqual(dates[0],date.fromisoformat(d['search']['date']))
        for row in d['updates']:
            self.assertTrue(row['title'] and row['summary'] and row['note'])
            for label,url in row['links']:
                self.assertTrue(label and urlparse(url).netloc and urlparse(url).scheme=='https')
    def test_public_links(self):
        gh='https://github.com/ChaoYue0307/cortex-atlas'
        web='https://cortex-atlas-ad.chaoyue0307.chatgpt.site/'
        self.assertIn(gh,(root/'dist/index.html').read_text(encoding='utf8'))
        script=(root/'dist/atlas.js').read_text(encoding='utf8')
        self.assertIn('git clone '+gh+'.git',script)
        self.assertIn(gh+'/commits/main/',script)
        self.assertIn(web,(root/'README.md').read_text(encoding='utf8'))
    def test_site_paths(self):
        js=(root/'dist/atlas.js').read_text(encoding='utf8')
        for section,key in re.findall(r'#(papers|datasets|benchmarks|proposals)/([a-z0-9-]+)',js):
            self.assertIn(key,{x['id'] for x in d[section]})

if __name__=='__main__':unittest.main()
