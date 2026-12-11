/* Shared browser knowledge functions, no dependencies. */
export const normalize = s => String(s).normalize('NFKC').toLowerCase().trim();
export const records = doc => Array.isArray(doc) ? doc : [doc];
export const titleOf = (doc, fallback='無題の資料') => doc && typeof doc==='object' && !Array.isArray(doc) ? ['title','name','タイトル','名称','id'].map(k=>doc[k]).find(v=>typeof v==='string'&&v.trim()) || fallback : fallback;
export function findNotes(notes, query) {
 const q=normalize(query); if(!q)return notes;
 return notes.filter(n=>normalize(n.name+' '+JSON.stringify(n.document)).includes(q));
}
export function answer(notes, query) {
 const q=normalize(query); if(!q)return null;
 const matches=[];
 for(const n of notes) for(const r of records(n.document)) {
  if(!r || typeof r!=='object' || Array.isArray(r))continue;
  const keys=['title','name','タイトル','名称','keywords','tags','message_examples','aliases','question'];
  const values=keys.flatMap(k=>Array.isArray(r[k])?r[k]:[r[k]]).filter(v=>typeof v==='string').map(normalize).filter(v=>v.length>=2&&!['json','アプリ','教えて','質問','データ'].includes(v));
  const terms=[...new Set(values)].filter(v=>q.includes(v)||v.includes(q));
  const score=terms.reduce((sum,v)=>sum+Math.min(v.length,30),0);
  if(score)matches.push({score,record:r,source:n.name,terms});
 }
 matches.sort((a,b)=>b.score-a.score);
 return matches[0]||null;
}
export function createNote(title, category, description, keywords) {
 return {id:globalThis.crypto?.randomUUID?.()||Date.now().toString(36)+Math.random().toString(36).slice(2),title,category,description,keywords:keywords.split(/[,、\n]/).map(s=>s.trim()).filter(Boolean),created_at:new Date().toISOString()};
}
export function parseJson(text) {return JSON.parse(text.replace(/^\uFEFF/,''));}
export function scalarText(key,v){if(v===null)return '未設定';if(typeof v==='boolean')return v?'はい':'いいえ';const units={price_yen:'円',area_sqm:'㎡',station_walk_minutes:'分',building_age_years:'年'};return typeof v==='number'&&Object.hasOwn(units,key)?v.toLocaleString('ja-JP')+units[key]:String(v);}
