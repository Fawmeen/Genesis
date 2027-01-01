export function parseList(raw:string){
 const parts=raw.split(",").map(s=>s.trim());
 if(parts.some(s=>!/^[-+]?\d+$/.test(s)))throw Error("Use comma-separated integers.");
 return parts.map(Number);
}
