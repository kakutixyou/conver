import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'backend/api/services/manager'))
from KnowledgeRoutesManager import KnowledgeRoutesManager

class FakeManager:
    def __init__(self, root): self.base_dir = Path(root); self.cleared = False
    def register_knowledge_dir(self, root): self.root = root
    def write_file(self, relative, content):
        (self.base_dir / relative).write_text(content, encoding='utf-8'); return True
    def clear_cache(self): self.cleared = True
    def resolve(self, query, knowledge_dirs): return query, knowledge_dirs

class TestManager(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.fake = FakeManager(self.tmp.name)
        self.service = KnowledgeRoutesManager(self.fake, lambda doc: {'document': doc})
    def test_convert_save_read(self):
        doc = self.service.convert('料理名：カレー\n材料：玉ねぎ、鶏肉\n手順：炒める、煮る')
        self.assertEqual(doc['ingredients'], ['玉ねぎ','鶏肉'])
        self.assertEqual(self.service.read(self.service.save(doc)), doc)
        self.assertTrue(self.fake.cleared)
        self.assertEqual(self.service.preview(doc)['document'], doc)
    def test_invalid(self):
        for text in ['カレーを作る', '料理名：カレー', '料理名：カレー\n材料：肉\n材料：米']:
            with self.assertRaises(ValueError): self.service.convert(text)
        with self.assertRaises(ValueError): self.service.read('../secret.json')
    def test_search_scope(self):
        self.assertEqual(self.service.search('カレー'), ('カレー', [self.service.root]))
if __name__ == '__main__': unittest.main()
