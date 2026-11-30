'use strict';
/* The closed-over evaluator fixes the actual position, orientation and representation.
 * Only the full-cell table is shared. All callers treat its interval endpoints as read-only.
 */
function bind(position){
 const a=position.actual;
 let row=-1,nt=-1,nu=-1,table=null;
 function releaseRow(){table=null;row=nt=nu=-1}
 function full(i,n,u){
  if(table===null||i!==row||n!==nt||u!==nu){
   releaseRow();const next=a[0](i,n,u);
   row=i;nt=n;nu=u;table=next;
  }
  return table;
 }
 const actual=[full,a[1]];actual.kind=a.kind;
 return {...position,actual,releaseRow};
}

// Optional bitwise observer using the physical tables and both original proof passes.
function compare(K,C,data,make,nt,nu,rows,residual){
 function endpoints(jets){
  const v=new Float64Array(36*nu);let at=0;
  for(const row of jets)for(const axis of row)for(const q of axis){v[at++]=q[0];v[at++]=q[1]}
  if(at!==v.length)throw Error('Physical interval row dimensions changed');
  return v;
 }
 function same(x,y){
  if(Array.isArray(x)||ArrayBuffer.isView(x)){
   if(x.length!==y.length)return false;
   for(let i=0;i<x.length;i++)if(!same(x[i],y[i]))return false;
   return true;
  }
  return Object.is(x,y);
 }
 function run(i,share){
  const raw=make(nt,nu),saved=raw.actual[0];
  let calls=0,table,bytes,last;
  raw.actual[0]=(j,n,u)=>{
   if(j!==i||n!==nt||u!==nu)throw Error('A different physical cell was requested');
   if(table&&!same(bytes,endpoints(table)))throw Error('A consumer changed its full physical source');
   table=saved(j,n,u);const next=endpoints(table);
   if(calls&&!same(bytes,next))throw Error('Independent physical interval generation differed');
   bytes=next;calls++;return table;
  };
  const physical=share?bind(raw):raw,domain=new Map(),geo=[],use=Object.create(K);
  use.prove=(n,u,k,s)=>{s.domainCache=domain;return K.prove(n,u,k,s)};
  const field=(j,n,u)=>physical.actual[0](j,n,u);
  field.onlyRows=new Set([i]);field.jetCell=(j,k,J)=>{last=J};
  field.inspect=(j,k,b)=>{
   if(j!==i||k!==geo.length)throw Error('Unexpected geometry location');
   if(b&&!(b[6]>0)&&residual)b[6]=Math.max(b[6],residual(K,last));
   geo.push(b);
  };
  use.prove(nt,nu,physical.actual.kind,field);physical.clear();
  const z=C.correlatedLevel(use,()=>physical,data,nt,nu,new Set([i]),1,1);
  if(calls!==(share?1:2)||geo.length!==nu||!same(bytes,endpoints(table)))throw Error('Incorrect full-row reuse or a mutated source');
  if(physical.releaseRow)physical.releaseRow();
  return {calls,bytes,geo,metric:[z.upper,z.lower,z.upper_cell,z.lower_cell,z.paid,z.failed]};
 }
 return rows.map(i=>{
  const a=run(i,false),b=run(i,true);
  if(!same(a.bytes,b.bytes)||!same(a.geo,b.geo)||!same(a.metric,b.metric))throw Error('Independent original and shared physical proofs differ');
  return {i,source_interval_endpoints:a.bytes.length,geometry_cells:a.geo.length,
          uncached_actual_calls:a.calls,shared_actual_calls:b.calls,gram_upper:b.metric[0],point_lower:b.metric[1]};
 });
}
module.exports={bind,compare};
