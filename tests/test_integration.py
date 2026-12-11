import tempfile, unittest
from backend.api.services.manager.KnowledgeManager import KnowledgeManager
from backend.api.services.manager.KnowledgeRoutesManager import KnowledgeRoutesManager
from backend.api.services.tools.knowledge.knowledge_formatter import format_knowledge
class Integration(unittest.TestCase):
    def test_recipe(self):
        with tempfile.TemporaryDirectory() as root:
            service = KnowledgeRoutesManager(KnowledgeManager(root), format_knowledge)
            doc = service.convert('料理名：カレー\n材料：玉ねぎ、鶏肉')
            self.assertEqual(service.read(service.save(doc)),doc)
            self.assertEqual(service.search('カレー')['items'],[doc])
            self.assertEqual(service.preview(doc)['document'],doc)
