import type {Json} from './KnowledgeEditor';
export function mountNote(host:HTMLElement, options?:{initialDocument?:Json;onSave?:(doc:Json)=>void;education?:boolean}):()=>void;
