"""Regression checks for trial scope, public links, provenance and paired evidence."""
from pathlib import Path
import json
import re
import unittest
from unittest.mock import patch
from tools import trials

root=Path(__file__).resolve().parents[1]
def data(k):
    return json.loads((root/'dist/data'/(k+'.json')).read_bytes())

registry=data('trials')
records={r['id']:r for r in registry['records']}
rows=data('therapy')
stats=data('trialStats')

class TranslationTest(unittest.TestCase):
    def test_coverage(self):
        self.assertEqual(registry['query'],trials.PARAMS)
        self.assertEqual(registry['total'],sum(registry['purposeCounts'].values()))
        self.assertEqual(registry['included'],len(records))
        self.assertEqual(len(records),len(registry['records']))
        self.assertEqual(stats['included'],len(records))
        self.assertEqual(stats['version'],registry['version'])
        self.assertEqual(stats['completed'],sum(r['status']=='COMPLETED' for r in records.values()))
        self.assertEqual(stats['randomized'],sum(r['allocation']=='RANDOMIZED' for r in records.values()))
        self.assertEqual(stats['results'],sum(r['results'] for r in records.values()))

    def test_registry(self):
        for r in records.values():
            self.assertTrue(trials.named_ad(r))
            self.assertRegex(r['id'],r'^NCT\d{8}$')
            self.assertIn(r['purpose'],trials.PURPOSE)
            self.assertIsInstance(r['results'],bool)
            self.assertLessEqual(r['posted'],r['updated'])
            self.assertLessEqual(r['updated'],registry['version']['dataTimestamp'][:10])
            for pair in r['interventions']+r['endpoints']:
                self.assertEqual(len(pair),2)
            self.assertFalse({'contactsLocationsModule','officials','contacts'} & set(r))
        self.assertFalse(trials.named_ad({'title':'Ad5','conditions':['COVID-19']}))

    def test_traceability(self):
        self.assertEqual(len(rows),len(set(r['id'] for r in rows)))
        linked=set()
        for key in ['papers','datasets','benchmarks','proposals','trials']:
            ids=set(records) if key=='trials' else {r['id'] for r in data(key)}
            for row in rows:
                self.assertTrue(row['summary'] and row['gap'] and row['next'] and row['ai'])
                self.assertTrue(set(row[key])<=ids)
                if key=='trials':linked.update(row[key])
                else:self.assertTrue(row[key])
                for title,url in row['sources']:
                    self.assertTrue(title and url.startswith('https://'))
        self.assertEqual(stats['titles'],{k:records[k]['title'] for k in linked})

    def test_questions(self):
        pilot=data('txpilot')
        self.assertEqual(pilot,json.loads((root/'txpilot/cases.json').read_bytes()))
        corpus={p['id']:p for p in data('papers')}
        for pair in pilot['pairs']:
            for e in pair['evidence']:
                self.assertEqual(e['pmid'],corpus[e['paper']]['pmid'])
                self.assertEqual(e['url'],'https://pubmed.ncbi.nlm.nih.gov/'+e['pmid']+'/')
            for item in pair['items']:
                self.assertIn(item['label'],pilot['labels'])
                self.assertTrue(item['why'])

    def test_changed_records(self):
        r=next(iter(records.values()))
        baseline={**registry,'records':[r]}
        after={**baseline,'records':[{**r,'results':not r['results']}]}
        self.assertEqual(trials.diff(baseline,after)['changed'],{r['id']:['results']})
        with self.assertRaises(ValueError):
            trials.diff(baseline,{**after,'version':{'dataTimestamp':'2000-01-01'}})

    def test_registry_pages(self):
        ver={'dataTimestamp':'2026-12-22T10:00:05'}
        row={'protocolSection':{'identificationModule':{'nctId':'NCT11111111','briefTitle':'Alzheimer Disease'},
            'designModule':{'studyType':'INTERVENTIONAL','designInfo':{'primaryPurpose':'TREATMENT'}},
            'statusModule':{'overallStatus':'COMPLETED','studyFirstPostDateStruct':{'date':'2024-10-11'},'lastUpdatePostDateStruct':{'date':'2026-02-15'}}},'hasResults':False}
        batch={'totalCount':1,'studies':[row]}
        with patch.object(trials,'fetch',side_effect=[ver,batch,ver]):
            self.assertEqual(trials.retrieve()['included'],1)
        with patch.object(trials,'fetch',side_effect=[ver,batch,{'dataTimestamp':'2027-01-03'}]),self.assertRaises(ValueError):
            trials.retrieve()
        with patch.object(trials,'fetch',side_effect=[ver,{'totalCount':2,'studies':[row,row]}]),self.assertRaises(ValueError):
            trials.retrieve()

    def test_generated_links(self):
        markdown=(root/'docs/Therapies.md').read_text(encoding='utf8')
        for x in rows:self.assertIn('#therapy/'+x['id']+')',markdown)
        for k in ('papers','proposals','therapy'):
            ids={r['id'] for r in data(k)}
            for f in ('dist/therapy.js','dist/atlas.js','README.md','docs/Therapies.md'):
                for identifier in re.findall('#'+k+r'/([a-z0-9-]+)',(root/f).read_text(encoding='utf8')):
                    self.assertIn(identifier,ids)

if __name__=='__main__':unittest.main()
