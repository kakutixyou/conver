import React, {useEffect,useRef} from 'react';
import {mountNote} from './note-ui.js';
import './KnowledgeEditor.css';
export type Json = null | boolean | number | string | Json[] | {[key:string]:Json};
export default function KnowledgeEditor({initialDocument,onSave,education=true}:{initialDocument?:Json;onSave?:(doc:Json)=>void;education?:boolean}={}) {
 const host=useRef<HTMLDivElement>(null); const save=useRef(onSave);save.current=onSave;
 useEffect(()=>{if(host.current)return mountNote(host.current,{initialDocument,onSave:doc=>save.current?.(doc),education});},[initialDocument,education]);
 return <div ref={host}/>;
}
