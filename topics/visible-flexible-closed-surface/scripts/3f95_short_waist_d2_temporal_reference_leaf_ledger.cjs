'use strict';
// A radial row is [chart, nativeSpan, left, right]. Keep source attribution
// as differences of complete pending sets. Adjacent leaves may be merged
// for storage only when their chart, native span and proof source agree.
const SCALE=1n<<112n;
function units(x){
  if(!Number.isFinite(x)||x<0||x>1)throw Error('invalid material endpoint');
  if(!x)return 0n;
  const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);
  const bits=v.getBigUint64(0),e=Number((bits>>52n)&2047n),m=bits&((1n<<52n)-1n);
  const n=e?(m+(1n<<52n)):m,shift=BigInt((e?e-1023:-1022)-52+112);
  if(shift>=0n)return n<<shift;
  if(n% (1n<<-shift))throw Error('true endpoint finer than declared integer lattice');
  return n>>-shift;
}
function canonical(rows){
  const m=new Map();
  for(const [j,i,a,b] of rows){
    if(![3,4,5].includes(j)||!Number.isSafeInteger(i)||i<0)throw Error('invalid native cell');
    const k=j+'/'+i,z=[units(a),units(b)];
    if(z[0]>=z[1])throw Error('nonpositive radial cell');
    if(!m.has(k))m.set(k,[]);m.get(k).push(z);
  }
  for(const [k,group] of m){
    group.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
    const v=[];for(const [l,r] of group){
      const tail=v.at(-1);
      if(tail&&l<tail[1])throw Error('overlapping pending cells in '+k);
      if(tail&&l===tail[1])tail[1]=r;else v.push([l,r]);
    }
    m.set(k,v);
  }
  return m;
}
function difference(parent,child){
  for(const key of child.keys())if(!parent.has(key))throw Error('new native span outside parent: '+key);
  const out=[];
  for(const [key,ranges] of parent){
    const parts=child.get(key)||[];let i=0;
    for(const [a,b] of ranges){
      let x=a;
      while(i<parts.length&&parts[i][0]<b){
        const [l,r]=parts[i++];
        if(l<x||r>b)throw Error('child bridges a removed radial interval in '+key);
        if(x<l)out.push([key,x,l]);x=r;
      }
      if(x<b)out.push([key,x,b]);
    }
    if(i!==parts.length)throw Error('child outside parent radial domain: '+key);
  }
  return out;
}
function rootCheck(all){
  const by=[[],[],[]];for(const [key,ranges] of all){
    const j=Number(key.split('/')[0]);by[j-3].push(...ranges);
  }
  for(const g of by){
    g.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
    let pos=0n;for(const [l,r] of g){if(l!==pos)throw Error('gap or overlap in whole chart');pos=r;}
    if(pos!==SCALE)throw Error('missing whole chart');
  }
}
function record(root,stages){
  let parent=canonical(root);rootCheck(parent);
  const labels=new Set(),out=[];let total=0n;
  for(const s of stages){
    if(typeof s.label!=='string'||!s.label||labels.has(s.label))throw Error('missing or duplicate source label');
    labels.add(s.label);
    const child=canonical(s.pending),covered=difference(parent,child);
    const gain=covered.reduce((y,[k,l,r])=>y+r-l,0n);total+=gain;
    if(BigInt(s.paid)!==total)throw Error('receipt disagrees with exact independently reconstructed paid width');
    out.push({label:s.label,paid:String(total),gain:String(gain),parts:covered.map(([k,l,r])=>[k,String(l),String(r)])});
    parent=child;
  }
  return {complete:parent.size===0,total:String(3n*SCALE),paid:String(total),stages:out};
}
module.exports={units,canonical,difference,rootCheck,record};
function fromFiles(options){
  const fs=require('node:fs'),crypto=require('node:crypto');
  const digest=b=>crypto.createHash('sha256').update(b).digest('hex');
  const sha=s=>typeof s==='string'&&/^[0-9a-f]{64}$/.test(s);
  const ptr=(doc,path)=>{
    if(!Array.isArray(path))throw Error('an exact JSON path is required');
    let x=doc;
    for(const key of path){if(x==null||!Object.hasOwn(x,key))throw Error('absent receipt path '+path.join('.'));x=x[key];}
    return x;
  };
  const checked=({file,sha256})=>{if(!sha(sha256))throw Error('invalid receipt hash');const b=fs.readFileSync(file);
    if(digest(b)!==sha256)throw Error('receipt hash mismatch: '+file);return b;};
  const root=JSON.parse(checked(options.root));
  if(!sha(options.field)||!sha(options.material)||!sha(options.g)||!Number.isInteger(options.phase)||options.phase<0||options.phase>2)throw Error('incomplete physical identity');
  const checkedLabels=new Set();
  if(!Array.isArray(options.stages)||options.stages.length===0)throw Error('empty proof tree');
  const orders=options.stages.map(s=>{
    const doc=JSON.parse(checked(s.receipt)),names=s.sources.map(x=>[x.name,digest(checked(x))]);
    if(!names.length||new Set(names.map(x=>x[0])).size!==names.length)throw Error('invalid proof source list');
    if(!names.some(x=>x[1]===options.g))throw Error('frozen target source absent from the proof identity');
    for(const [i,src] of s.sources.entries()){
      if(src.recorded&&String(ptr(doc,src.recorded))!==names[i][1])throw Error('receipt names a different source: '+src.name);
    }
    const fields=[options.field,options.material,String(options.phase)];
    if(s.checks.length!==3||s.checks.some((p,i)=>String(ptr(doc,p))!==fields[i]))throw Error('different field, material chart or physical phase');
    let pending=[];
    for(const part of s.unpaid){
      const a=ptr(doc,part.rows),start=part.start===undefined?0:ptr(doc,part.start);
      if(!Array.isArray(a)||!Number.isSafeInteger(start)||start<0||start>a.length)throw Error('invalid checkpoint suffix');
      pending=pending.concat(a.slice(start));
    }
    if(!Array.isArray(s.unpaid)||!s.unpaid.length)throw Error('a complete receipt must expose its actual empty pending set');
    const label=digest(JSON.stringify([s.receipt.sha256,names,options.g,options.field,options.material,options.phase]));
    if(checkedLabels.has(label))throw Error('duplicate receipt/source identity');checkedLabels.add(label);
    return {label,pending,paid:ptr(doc,s.paid),source:{receipt:s.receipt.sha256,names}};
  });
  const result=record(root,orders);result.identity={field:options.field,material:options.material,g:options.g,phase:options.phase};
  result.stages.forEach((x,i)=>x.source=orders[i].source);return result;
}
module.exports.fromFiles=fromFiles;
if(require.main===module){
 const fs=require('node:fs'),[spec,out]=process.argv.slice(2);if(!spec||!out)throw Error('usage: per-phase-manifest.json label-map.json');
 const lifted=fromFiles(JSON.parse(fs.readFileSync(spec)));
 fs.writeFileSync(out+'.tmp',JSON.stringify(lifted)+'\n');fs.renameSync(out+'.tmp',out);
 console.log(JSON.stringify({complete:lifted.complete,paid:lifted.paid,total:lifted.total,
   stages:lifted.stages.map(x=>({label:x.label,receipt:x.source.receipt,intervals:x.parts.length,width:x.gain}))}));
}
