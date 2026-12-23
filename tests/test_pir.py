import json,unittest
from pathlib import Path
from complexity_bounds import growth,compare
from pir_admission import validate


class AdmissionTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((Path(__file__).resolve().parents[1]/'submission/submission.json').read_text())
        self.c=self.data['claims'][0]

    def test_baseline(self):self.assertEqual(validate(self.data),'construction')
    def test_research(self):
        self.data['claims']=['A narrower theorem.']
        self.assertEqual(validate(self.data),'research')
    def test_order(self):
        self.c['structured']['resource']='Q'
        with self.assertRaises(ValueError):validate(self.data)
    def test_probe_score(self):
        del self.c['score']
        with self.assertRaises(ValueError):validate(self.data)
    def test_fallback(self):
        self.c['structured']['bound']={'kind':'exponent-only','alpha':'41/50'}
        self.assertEqual(validate(self.data),'construction')
        self.c['structured']['bound']['extra']=1
        with self.assertRaises(ValueError):validate(self.data)
    def test_bad_index(self):
        self.c['score']['numerator']='40'
        with self.assertRaises(ValueError):validate(self.data)
    def test_constant(self):
        b=dict(self.c['structured']['bound'],exponent=[])
        self.assertEqual(growth(b),0)
        self.assertEqual(compare(b,dict(b,logPower='1')),-1)
        self.assertEqual(compare(dict(b,nPower='1'),dict(b,nPower='2')),-1)
    def test_forms(self):
        b=self.c['structured']['bound'];t=b['exponent'][0]
        for updates in [{'coefficient':'2/4'},{'coefficient':'-1'},{'nPower':'2'},{'nPower':'0','logPower':'1'},{'nPower':'-1'}]:
            with self.assertRaises(ValueError):growth(dict(b,exponent=[dict(t,**updates)]))
        with self.assertRaises(ValueError):growth(dict(b,exponent=[t,t]))
    def test_no_experiments(self):
        self.data['experiments']=[{}]
        with self.assertRaises(ValueError):validate(self.data)
