"""教材用JSONローダー。"""
import json
from pathlib import Path
class KnowledgeLoader:
    def __init__(self, root): self.root = Path(root).resolve()
    def load(self, paths):
        items = []
        for name in paths:
            path = (self.root / name).resolve()
            path.relative_to(self.root)
            if path.suffix != '.json': raise ValueError('JSONのみ対応')
            items.append(json.loads(path.read_text(encoding='utf-8-sig')))
        return items
