from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT/'scripts'), str(ROOT/'skills/contextdock/scripts')]
from install import setup
import contextdock as cd


class Workbench(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.home = self.base/'data'
        self.args = (self.home, self.base/'rules', self.base/'skills')
        self.agents = self.base/'rules/AGENTS.md'
        self.agents.parent.mkdir()
        self.agents.write_bytes('原有约定\r\n'.encode())
        setup(*self.args)

    def test_restore(self):
        original = self.agents.read_bytes()
        setup(*self.args)
        self.assertEqual(original, self.agents.read_bytes())
        setup(*self.args, remove=True)
        self.assertEqual(self.agents.read_bytes(), '原有约定\r\n'.encode())
        self.assertTrue((self.home/'config.toml').exists())
        self.assertFalse((self.base/'skills/contextdock').exists())

    def test_protect_edits(self):
        (self.base/'skills/contextdock/SKILL.md').write_text('changed')
        with self.assertRaises(SystemExit):
            setup(*self.args, remove=True)

    def test_keep_later_rules(self):
        with self.agents.open('ab') as f:
            f.write(b'\ncustom')
        setup(*self.args, remove=True)
        self.assertTrue(self.agents.read_bytes().endswith(b'custom'))

    def card(self, name, status='active'):
        path = self.home/'projects'/name
        path.write_text(f'+++\ntitle="Demo"\ntags=["demo"]\nroot="{self.base.as_posix()}/app"\nstatus="{status}"\n+++\nSample', encoding='utf-8')

    def test_project_boundary(self):
        self.card('a.md')
        rows = cd.index(self.home)
        self.assertTrue(cd.find(rows,'',self.base/'app/src'))
        self.assertFalse(cd.find(rows,'',self.base/'app-2'))
        self.assertTrue(cd.find(rows,'DEMO',self.base))

    def test_isolation(self):
        self.card('a.md','candidate')
        self.card('b.md','disabled')
        self.card('c.md','stale')
        rows = cd.index(self.home)
        self.assertFalse(cd.find(rows,'demo',self.base))
        self.assertEqual(len(cd.find(rows,'',self.base, True)),1)
        with self.assertRaises(ValueError):
            cd.read(self.home,'../rules/AGENTS.md')

    def test_limit_and_duplicates(self):
        for i in range(7):
            self.card(f'{i}.md')
        rows = cd.index(self.home)
        self.assertEqual(len(cd.find(rows,'demo',self.base)),5)
        self.assertTrue(any(i[0]=='digest' for i in cd.check(rows)))

    def test_increment(self):
        self.assertEqual(cd.pending({'a':1,'b':1},{'a':1,'b':2,'c':1}),['b','c'])

    def test_update(self):
        self.card('task.md')
        row = cd.index(self.home)[0]
        cache = self.home/'.state/index.json'
        cd.save_json(cache,[row])
        self.card('task.md','disabled')
        cd.save_json(cache,cd.index(self.home))
        self.assertIn('disabled',cache.read_text())
        self.assertFalse(cd.find(cd.index(self.home),'demo',self.base))

    def test_separation(self):
        with self.assertRaises(SystemExit):
            setup(ROOT/'data', *self.args[1:])
