"""JSONを情報を失わず、日本語の閲覧用データに変換する。"""
from typing import Any

import json
from pathlib import Path
LABELS = json.loads((Path(__file__).resolve().parent / 'field_labels.json').read_text(encoding='utf-8'))

def scalar_text(key, value):
    if isinstance(value, bool): return 'はい' if value else 'いいえ'
    if value is None: return '未設定'
    if isinstance(value, (int, float)):
        units = {'price_yen':'円','area_sqm':'㎡','station_walk_minutes':'分','building_age_years':'年'}
        if key in units: return f'{value:,}{units[key]}'
    return str(value)

def format_value(value: Any, key: str = "") -> dict:
    if isinstance(value, dict):
        return {'kind':'object','fields': [
            {'key':key,'label':LABELS.get(key,key),'value':format_value(item,key)}
            for key,item in value.items()]}
    if isinstance(value,list):
        return {'kind':'array','items':[format_value(item) for item in value]}
    if isinstance(value,bool):
        return {'kind':'scalar','text':'はい' if value else 'いいえ'}
    return {'kind':'scalar','text':scalar_text(key,value)}

def format_knowledge(data: Any) -> dict:
    records = data if isinstance(data,list) else [data]
    cards=[]
    for index,record in enumerate(records):
        title = next((record[k] for k in ('title','name','名称','タイトル','id') if isinstance(record.get(k),str) and record[k].strip()), f'資料 {index+1}') if isinstance(record,dict) else f'資料 {index+1}'
        cards.append({'title':title,'value':format_value(record)})
    return {'type':'knowledge_note','cards':cards,'document':data}
