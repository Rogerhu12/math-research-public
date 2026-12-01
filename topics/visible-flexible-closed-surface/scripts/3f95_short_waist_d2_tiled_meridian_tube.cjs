'use strict';
// Continue the identified ee6d normal-tube forest in small angular tiles.
// Each [first,last) range enumerates all original angular cell indices once.
const tube=require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs');
const original='df6374acb2a004e8dbc213401313df248aa2a0104afa637f822844c844893b33';
function units(v) {
 if(v===0)return 0n;
 const view=new DataView(new ArrayBuffer(8));view.setFloat64(0,v);
 const bits=view.getBigUint64(0),p=Number(bits>>52n)-1023-52+112,m=(1n<<52n)+(bits&((1n<<52n)-1n));
 if(!(v>0&&v<=1)||p<0&&m%(1n<<BigInt(-p)))throw Error('invalid dyadic radial boundary');
 return p>=0?m<<BigInt(p):m>>BigInt(-p);
}
function ranges(nums) {
 const a=[];for(const k of nums){const prev=a.at(-1);if(prev&&prev[1]===k)prev[1]++;else a.push([k,k+1]);}return a;
}
function mass(rows,n) {
 let amount=0n;
 for(const [j,i,l,r,rs] of rows){
   if(!(r>l)||j<3||j>5||!Number.isInteger(i)||i<0)throw Error('invalid radial cell');
   let count=0,end=-1;
   for(const [a,b] of rs){if(!Number.isInteger(a)||!Number.isInteger(b)||a<=end||b<=a||a<0||b>n/2)throw Error('invalid angular cell range');end=b-1;count+=b-a;}
   amount+=BigInt(count)*(units(r)-units(l));
 }
 return amount;
}
function step(o,state,report,tile=64,rowBudget=Infinity,science=tube){
 const last=state.history.at(-1),doubled=state.alwaysDouble===true||last.angles!==16384||state.history.filter(h=>h.angles===16384).length!==1;
 const n=last.angles*(doubled?2:1),total=o.spans.flat().reduce((a,s)=>a+units(s.b)-units(s.a),0n);
 const repeat=state.alwaysDouble!==true&&n===16384&&!o.ref.correlated,rows=state.rows,queue=state.progress,next=queue?.next??[];
 const start=queue?.cursor??0, stop=Math.min(rows.length,start+rowBudget);
 if(!Number.isInteger(tile)||tile<1||tile>256)throw Error('angular tile size');
 let paid=BigInt(last.paid_numerator)*(doubled?2n:1n),count=0,badCount=0;
 if(paid+mass(rows,n)!==total*BigInt(n/2))throw Error('incomplete input partition');
 const bounds={...(queue?.bounds??last.paid_bounds)},gates={...(queue?.gates??{k:0,normal:0,rad:0,ray:0})};
 if(queue){
   if(queue.n!==n||!Number.isInteger(start)||start<0||start>rows.length)throw Error('incorrect partial level');
   paid=BigInt(queue.paid);count=queue.count;badCount=queue.badCount;
 }
 const verify=(cursor)=>{
   const factor=repeat?1n:2n;
   if((paid+mass(rows.slice(cursor),n))*factor+mass(next,repeat?n:2*n)!==total*BigInt((repeat?1:2)*n/2))throw Error('incomplete partial queue');
 };
 if(queue)verify(start);
 for(const [j,i,l,r,rs] of rows.slice(start,stop)){
  const bad=[],width=units(r)-units(l);
  for(const [start,end] of rs)for(let k=start;k<end;k+=tile){
    const ids=Array.from({length:Math.min(tile,end-k)},(_,a)=>k+a),T=science.sampledGrid(n,ids),jets=science.six(o,j,i,l,r,T);
    for(let h=0;h<ids.length;h++){
      const g=science.shapeGate(jets[h],'tube');
      if(Object.values(g).every(x=>Number.isFinite(x)&&x>0)){
        count++;paid+=width;for(const key of Object.keys(bounds))bounds[key]=Math.min(bounds[key],g[key]);
      }else{bad.push(ids[h]);for(const key of Object.keys(gates))if(!(Number.isFinite(g[key])&&g[key]>0))gates[key]++;}
    }
  }
  if(!bad.length)continue;
  badCount+=bad.length;
  const r0=ranges(bad);
  if(repeat){next.push([j,i,l,r,r0]);continue;}
  const m=(l+r)/2;if(!(m>l&&m<r))throw Error('lost a radial child');
  const child=r0.map(([a,b])=>[2*a,2*b]);next.push([j,i,l,m,child],[j,i,m,r,child]);
 }
 verify(stop);
 if(stop<rows.length)return {...state,progress:{cursor:stop,n,next,paid:String(paid),count,badCount,bounds,gates}};
 if(paid*(repeat?1n:2n)+mass(next,repeat?n:2*n)!==total*BigInt((repeat?1:2)*n/2))throw Error('incomplete output partition');
 const row={level:state.history.length,angles:n,radial_rows:rows.length,paid:count,remaining:badCount,unpaid_gates:gates,
   paid_bounds:bounds,paid_numerator:String(paid),angular_denominator:n/2,radial_denominator:'2^112'};
 report(row);return {...state,rows:next,history:[...state.history,row],progress:null};
}
module.exports={step,ranges,mass};
if(require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const canonical=require('./3f95_short_waist_d2_canonical_meridian_gram.cjs');
 const [dir,parentFile,output,max='12',budget='32']=process.argv.slice(2);
 if(!Number.isSafeInteger(+budget)||+budget<1)throw Error('invalid row batch');
 if(!output)throw Error('usage: FIELD-DIR PARENT-LEVEL-4 OUTPUT MAX-LEVELS');
 const data=canonical.input(dir),raw=fs.readFileSync(parentFile),sha=b=>crypto.createHash('sha256').update(b).digest('hex');
 if(sha(raw)!==original)throw Error('wrong partial normal-tube certificate');
 const p=JSON.parse(raw),previous=p.remaining.map(r=>[r.j,r.i,r.l,r.r,ranges(r.ids)]);delete p.remaining;
 let state={...p,oldsha:original,rows:previous};
 const utils=['3f95_short_waist_d2_marked_meridian_complete_gram.cjs','3f95_short_waist_d2_complete_meridian_reference.cjs','3f95_short_waist_d2_marked_meridian_size_and_material.cjs','3f95_short_waist_r433_opening_volterra.cjs'];
 const s=sha(fs.readFileSync(__filename)),kernel=sha(fs.readFileSync(require.resolve('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs')));
 const sig=JSON.stringify([data.tags,kernel,utils.map(m=>sha(fs.readFileSync(path.join(__dirname,m)))),s]);
 if(p.source!==kernel||JSON.stringify(p.modules)!==JSON.stringify(JSON.parse(sig)[2])||JSON.stringify(p.fields)!==JSON.stringify(data.tags)||p.mode!=='tube')throw Error('different geometry');
 if(fs.existsSync(output)){const q=JSON.parse(fs.readFileSync(output));if(q.signature!==sig||q.oldsha!==original)throw Error('different continuation');state=q;}
 let o=null;
 while(state.rows.length&&state.history.length<Number(max)){
   const corr=state.history.some(r=>r.angles===16384);
   if(!o||o.ref.correlated!==corr)o=tube.setup(data.field,data.physical,state.steps,corr);
   state=step(o,state,r=>console.log(JSON.stringify(r)),32,+budget);state.signature=sig;
   fs.writeFileSync(output+'.tmp',JSON.stringify(state)+'\n');fs.renameSync(output+'.tmp',output);
 }
 if(state.rows.length)process.exitCode=1;
}
