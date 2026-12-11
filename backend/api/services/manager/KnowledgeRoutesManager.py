"""料理教材用のサービス層。FastAPIやチャットには依存しない。"""
from __future__ import annotations
import json
import re
import uuid
from pathlib import Path
from typing import Any


class KnowledgeRoutesManager:
    """既存KnowledgeManagerを注入し、料理ノートの操作だけを提供する。"""

    def __init__(self, knowledge_manager: Any, formatter: Any):
        self.manager = knowledge_manager
        self.formatter = formatter
        self.root = (Path(knowledge_manager.base_dir) / 'knowledge' / 'recipes').resolve()
        self.root.relative_to(Path(knowledge_manager.base_dir).resolve())
        self.root.mkdir(parents=True, exist_ok=True)
        self.manager.register_knowledge_dir(self.root)

    def convert(self, message: str) -> dict:
        """定型の日本語入力をJSON化。自由文の意味推定は教材課題。"""
        fields = {}
        aliases = {'料理': 'title', '料理名': 'title', 'タイトル': 'title',
                   '材料': 'ingredients', '手順': 'steps', '作り方': 'steps',
                   'メモ': 'description', 'タグ': 'tags'}
        for line in message.splitlines():
            if not line.strip():
                continue
            match = re.fullmatch(r'([^：:]+)[：:]\s*(.*)', line.strip())
            if not match or match[1].strip() not in aliases:
                raise ValueError('料理名：、材料：、手順：、メモ：、タグ：の形式で入力してください')
            key = aliases[match[1].strip()]
            value = match[2].strip()
            if key in fields:
                raise ValueError('同じ項目を複数回指定しないでください')
            fields[key] = [x.strip() for x in re.split(r'[,、；;]', value) if x.strip()] if key in {'ingredients','steps','tags'} else value
        if not fields.get('title') or not fields.get('ingredients'):
            raise ValueError('料理名と材料は必須です')
        fields.setdefault('steps', [])
        fields.setdefault('tags', [])
        fields.setdefault('description', '')
        fields['category'] = '料理'
        fields['keywords'] = list(dict.fromkeys([fields['title'], *fields['ingredients'], *fields['tags']]))
        return fields

    def preview(self, document: dict) -> dict:
        return self.formatter(document)

    def save(self, document: dict) -> str:
        if not isinstance(document, dict) or document.get('category') != '料理' or not isinstance(document.get('title'), str) or not document['title'].strip():
            raise ValueError('料理ノートのみ保存できます')
        # 新規登録のみ。既存ファイルの上書きは課題として残す。
        name = f'{uuid.uuid4().hex}.json'
        relative = f'knowledge/recipes/{name}'
        data = json.dumps(document, ensure_ascii=False, indent=2, allow_nan=False)
        if len(data.encode('utf-8')) > 1_000_000:
            raise ValueError('資料が大きすぎます')
        if not self.manager.write_file(relative, data):
            raise OSError('保存に失敗しました')
        self.manager.clear_cache()
        return name

    def read(self, name: str) -> dict:
        if not re.fullmatch(r'[a-f0-9]{32}\.json', name):
            raise ValueError('不正な資料名です')
        path = (self.root / name).resolve()
        path.relative_to(self.root)
        if path.stat().st_size > 1_000_000:
            raise ValueError('資料が大きすぎます')
        data = json.loads(path.read_text(encoding='utf-8-sig'))
        if not isinstance(data, dict):
            raise ValueError('料理ノート形式ではありません')
        return data

    def search(self, query: str) -> Any:
        if not query.strip():
            raise ValueError('検索語を入力してください')
        return self.manager.resolve(query, knowledge_dirs=[self.root])
