"""教材用の簡易検索。To本体の完全版ではありません。"""
from pathlib import Path
from dataclasses import dataclass, field
import json
import unicodedata

@dataclass
class RouteResult:
    file_paths: list[str]
    scores: dict[str, float] = field(default_factory=dict)
    matched_domains: list[str] = field(default_factory=list)

def normalize(text):
    return unicodedata.normalize('NFKC', str(text)).casefold().strip()

class KnowledgeRouter:
    def __init__(self, knowledge_dir, threshold=1.0, top_k=5):
        self.root = Path(knowledge_dir).resolve()
        self.threshold, self.top_k = threshold, top_k
        self.reload()

    def reload(self):
        self.domains = []
        for path in sorted(self.root.glob('*.json')):
            if path.name in {'index.json','registry.json'} or path.is_symlink(): continue
            try:
                doc = json.loads(path.read_text(encoding='utf-8-sig'))
                if not isinstance(doc, dict): continue
                terms = [doc.get('title','')]
                for key in ('keywords','tags'):
                    if isinstance(doc.get(key), list): terms.extend(doc[key])
                self.domains.append((path.name, str(doc.get('title', path.stem)), {normalize(t) for t in terms if isinstance(t,str) and t.strip()}))
            except (OSError, ValueError): continue

    def route(self, message, signals=None):
        q = normalize(message)
        ranked = []
        for path,title,terms in self.domains:
            score = sum(len(t) for t in terms if q and (t in q or q in t))
            if score > 0 and score >= self.threshold: ranked.append((score,path,title))
        ranked.sort(key=lambda x: (-x[0], x[1]))
        ranked = ranked[:self.top_k]
        return RouteResult([x[1] for x in ranked], {x[1]:x[0] for x in ranked}, [x[2] for x in ranked])
