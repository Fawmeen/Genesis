"use client";
import {useState} from "react";
import {parseList} from "./parse";
type Step={lo:number;hi:number;mid:number;index:number};
type Choice="left"|"found"|"right";
type Result={correct:boolean;expected:Choice;contrast:null|{target:number;choice:Choice};finished:boolean;absent:boolean};
type Input={values:number[];target:number};
const base="http://127.0.0.1:8000/v1/";
async function post<T>(path:string,data:object):Promise<T>{
 const r=await fetch(base+path,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});
 const body=await r.json();
 if(!r.ok)throw Error(typeof body.detail==="string"?body.detail:"Check the array, target and lesson step.");
 return body;
}
function Board({data,s,choice}:{data:Input;s:Step;choice?:Choice}){
 return <><p className="target">Target <b>{data.target}</b> · Active indices {s.lo}–{s.hi}</p>
 <div className="cells">{data.values.map((v,i)=>{
   const active=i>=s.lo&&i<=s.hi;
   const keep=active&&(choice==="left"?i<s.mid:choice==="right"?i>s.mid:choice==="found"&&i===s.mid);
   return <div key={i} className={!active?"out":keep?"keep":i===s.mid?"mid":""}>
    <small>{i===s.mid?"mid "+i:i}</small><strong>{v}</strong><small>{keep?"keep":active?"":"out"}</small></div>
 })}</div></>
}
export default function Lab(){
 const [list,setList]=useState("2, 5, 8, 12, 16, 23, 38"),[target,setTarget]=useState("23");
 const [data,setData]=useState<Input|null>(null),[step,setStep]=useState<Step|null>(null),[result,setResult]=useState<Result|null>(null);
 const [error,setError]=useState(""),[busy,setBusy]=useState(false);
 async function safe(job:()=>Promise<void>){
   setError("");setBusy(true);
   try{await job()}catch(e){setError(e instanceof TypeError?"Start FastAPI on 127.0.0.1:8000 and retry.":(e as Error).message)}
   finally{setBusy(false)}
 }
 async function load(d:Input,index:number){
   const s=await post<Step>("step",{...d,index});setStep(s);setData(d);setResult(null);
 }
 return <main><header>WGI.AI <span>Algorithm lab</span></header>
 <h1>Find the next interval</h1><p>Compare the target with the middle value. Which part of the sorted array could still contain it?</p>
 <form onSubmit={e=>{e.preventDefault();void safe(async()=>{
   const a=parseList(target);if(a.length!==1)throw Error("Enter one target.");
   await load({values:parseList(list),target:a[0]},0)
 })}}>
 <label>Sorted values<input value={list} onChange={e=>setList(e.target.value)} required/></label>
 <label>Target<input value={target} onChange={e=>setTarget(e.target.value)} required/></label>
 <button disabled={busy}>Start lesson</button></form>
 {error&&<p role="alert">{error}</p>}
 {step&&data&&<article><h2>Step {step.index+1}</h2><Board data={data} s={step} choice={result?.expected}/>
 {!result&&<nav>{(["left","found","right"] as Choice[]).map(choice=><button key={choice} disabled={busy} onClick={()=>void safe(async()=>setResult(await post<Result>("predict",{...data,index:step.index,choice})))}>{choice==="found"?"Found it":"Go "+choice}</button>)}</nav>}
 <div aria-live="polite">{result&&<>
 <p><b>{result.correct?"Correct.":"Compare again."}</b> {data.target} {result.expected==="found"?"equals":result.expected==="left"?"is less than":"is greater than"} {data.values[step.mid]}. {result.expected==="found"?"Match at index "+step.mid:"Go "+result.expected+" and exclude the midpoint."}</p>
 {result.contrast&&<aside><h3>When would your answer work?</h3>Change only the target to {result.contrast.target}. Your choice now works.
 <Board data={{...data,target:result.contrast.target}} s={step} choice={result.contrast.choice}/></aside>}
 {result.absent&&<p>The remaining interval is empty. The target is absent.</p>}
 {!result.finished?<button disabled={busy} onClick={()=>void safe(()=>load(data,step.index+1))}>Continue original search</button>:
 <button disabled={busy} onClick={()=>void safe(async()=>{const d={values:[1,4,9,14,20,31,42],target:data.target===4?31:4};await load(d,0);setTarget(String(d.target));setList(d.values.join(", "))})}>Try another target</button>}
 </>}</div>
 {step.index>0&&<button className="back" disabled={busy} onClick={()=>void safe(()=>load(data,step.index-1))}>Previous step</button>}</article>}
 </main>
}
