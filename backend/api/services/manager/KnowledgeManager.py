"""教材用の小型Manager。To本体への上書き禁止。"""
from pathlib import Path
from backend.engine.KnowledgeRouter import KnowledgeRouter
from backend.engine.KnowledgeLoader import KnowledgeLoader
class KnowledgeManager:
    def __init__(self, base_dir):
        self.base_dir = Path(base_dir).resolve()
        self.roots = set()
        self.routers = {}
    def register_knowledge_dir(self, root):
        root = Path(root).resolve(); root.relative_to(self.base_dir)
        self.roots.add(root)
    def write_file(self, relative, content):
        path = (self.base_dir / relative).resolve()
        if path.parent not in self.roots or path.suffix != '.json': raise ValueError('保存先が不正です')
        with path.open('x', encoding='utf-8') as f: f.write(content)
        return True
    def clear_cache(self): self.routers.clear()
    def resolve(self, query, knowledge_dirs):
        items, paths, scores = [], [], {}
        for root in knowledge_dirs:
            root = Path(root).resolve()
            if root not in self.roots: raise ValueError('未登録の検索先')
            if root not in self.routers: self.routers[root] = KnowledgeRouter(root)
            result = self.routers[root].route(query)
            items.extend(KnowledgeLoader(root).load(result.file_paths))
            paths.extend(result.file_paths); scores.update(result.scores)
        return {'items':items,'matched_paths':paths,'scores':scores}
