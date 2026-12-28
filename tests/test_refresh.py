"""Offline regression tests; isolate the deployed snapshot throughout."""
from contextlib import redirect_stdout
import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec=importlib.util.spec_from_file_location('atlas_harvest',Path(__file__).resolve().parents[1]/'tools/harvest.py')
h=importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)


def record(n,title='sample'):
    return ['2026-01-01',title,'Journal','10.1234/'+str(n),
            'https://europepmc.org/article/MED/'+str(n),'文献记录',['ad']]


def stats(n):
    return {'date':'2026-12-27','total':n,'counts':{'ad':{
        'hits':n,'retrieved':n,'added':n,'merged':0,'excluded':0}}}


class TestRefresh(unittest.TestCase):
    def test_linked_notice(self):
        self.assertTrue(h.linked_hold('10.1016/J.COMPBIOMED.2025.110248',None))
        self.assertTrue(h.linked_hold('',40359673))
        self.assertFalse(h.linked_hold('10.1002/cns.71320','43242393'))

    def setUp(self):
        scratch=tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        root=Path(scratch.name)
        self.directory=root/'stage'
        base=root/'data'
        base.mkdir()
        self.records=[record(2),record(3,'changed'),record(4)]
        self.notices={}
        patches=[
            patch.object(h,'out',base),
            patch.object(h,'cache',None),
            patch.object(h,'urlopen',side_effect=AssertionError('Unexpected network request')),
            patch.object(h,'collect',side_effect=lambda *_:(self.records,stats(3),{},self.notices)),
            patch.dict(os.environ,{'ATLAS_CACHE':'','ATLAS_DATE':'2026-12-27'}),
        ]
        for change in patches:
            change.start()
            self.addCleanup(change.stop)
        (base/'papers.json').write_text('[]',encoding='utf8')
        (base/'candidates.json').write_text(json.dumps([record(i) for i in [1,2,3]]),encoding='utf8')
        (base/'search.json').write_text(json.dumps(stats(3)),encoding='utf8')
        self.start=h.read_snapshot(base)
        stream=redirect_stdout(io.StringIO())
        stream.__enter__()
        self.addCleanup(stream.__exit__,None,None,None)

    def test_diff_and_reviewed_apply(self):
        h.stage(self.directory)
        self.assertEqual(self.start,h.read_snapshot(h.out))
        review=json.loads((self.directory/'review.json').read_text(encoding='utf8'))
        self.assertEqual(review['removed'],['10.1234/1'])
        self.assertEqual(review['changed'],['10.1234/3'])
        self.assertEqual(review['added'],['10.1234/4'])
        h.apply_stage(self.directory)
        self.assertEqual(h.read_snapshot(h.out),h.read_snapshot(self.directory))

    def test_uses_fresh_cache_unless_opted_in(self):
        h.stage(self.directory)
        first=h.cache
        self.assertFalse(first.exists())
        h.stage(self.directory.parent/'again')
        self.assertNotEqual(first,h.cache)
        explicit=self.directory.parent/'explicit'
        with patch.dict(os.environ,{'ATLAS_CACHE':str(explicit)}):
            h.stage(self.directory.parent/'reuse')
        self.assertEqual(explicit,h.cache)
        self.assertTrue(h.cache.is_dir())

    def test_reject_edited_stage_and_stale_baseline(self):
        h.stage(self.directory)
        f=self.directory/'candidates.json'
        original=f.read_bytes()
        f.write_bytes(b'[]')
        with self.assertRaises(ValueError):
            h.apply_stage(self.directory)
        self.assertEqual(self.start,h.read_snapshot(h.out))
        f.write_bytes(original)
        (h.out/'search.json').write_bytes(b'{}')
        with self.assertRaises(ValueError):
            h.apply_stage(self.directory)
        self.assertEqual((h.out/'search.json').read_bytes(),b'{}')

    def test_block_suspect_records(self):
        self.notices['sample']=['linked notice']
        with self.assertRaises(ValueError):
            h.stage(self.directory)
        with self.assertRaises(ValueError):
            h.apply_stage(self.directory)
        self.assertEqual(self.start,h.read_snapshot(h.out))

    def test_reject_partial_index_or_duplicates(self):
        for rows,name in ((self.records[:2],'partial'),([record(1)]*3,'duplicate')):
            self.records=rows
            with self.assertRaises(ValueError):
                h.stage(self.directory.parent/name)
        self.assertEqual(self.start,h.read_snapshot(h.out))

    def test_rollback_on_second_file_error(self):
        h.stage(self.directory)
        replace=Path.replace
        def simulate_failure(path,destination):
            if path.name=='search.json':
                raise OSError('Simulated second-file failure')
            return replace(path,destination)
        with patch.object(Path,'replace',simulate_failure),self.assertRaises(OSError):
            h.apply_stage(self.directory)
        self.assertEqual(self.start,h.read_snapshot(h.out))


if __name__=='__main__':
    unittest.main()
