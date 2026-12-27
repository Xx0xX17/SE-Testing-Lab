import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class T11T12ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        roots = [ROOT / 'app/deliverable/productservices/simulation',
                 ROOT / 'app/deliverable/core/src/application/src/main/java',
                 ROOT / 'app/deliverable/webconsole/src/apps/console']
        cls.text = '\n'.join(p.read_text(errors='ignore') for root in roots
                             for p in root.rglob('*') if p.is_file() and p.suffix in {'.py','.java','.ts','.mjs','.md'})

    def test_three_bus_model_and_load_contract(self):
        self.assertIn('three-bus-20kv-v1', self.text)
        self.assertIn('loads', self.text)

    def test_topology_identifiers(self):
        for identifier in ('BUS-A', 'BUS-B', 'LINE-1', 'LINE-2'):
            with self.subTest(identifier=identifier):
                self.assertIn(identifier, self.text)

if __name__ == '__main__':
    unittest.main()
