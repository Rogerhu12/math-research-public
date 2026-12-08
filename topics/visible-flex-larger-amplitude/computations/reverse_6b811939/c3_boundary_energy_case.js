'use strict';
const Fixed=require('./c3_joint_transport_case'),Wave=require('./c3_coherent_protected_case'),Pure=require('./c3_rechart_protected_metric'),Moved=require('./c3_rechart_corrected_transport'),E=require('./c3_boundary_energy');
function fromBody(a,kind='protected',emit=()=>{}){
 if(kind!=='protected'&&kind!=='corrected')throw Error('choose protected or corrected');
 const word=kind==='protected'?Wave.word(a.b):null,phases=Array.from({length:9},(_,i)=>i/8),grid=(N,Q,h)=>{const o={N,Q,K:6,J:2,M:2,arc:160,phases:h};return kind==='protected'?Pure.prepare(a.b,a.body,word,o):Moved.prepare(a,o);};
 const raw=grid(42,30,phases),r=E.compare(raw,phases,2,450);
 const most=(key)=>r.phase.reduce((a,b)=>a[key]>b[key]?a:b).time,ts=[...new Set([0,1,most('areaFloor'),most('dirichletFloor')])].sort((a,b)=>a-b);emit({coarse:r});
 const fine=grid(91,64,ts),z=E.compare(fine,ts,2,820);
 return {kind,coarse:r,fine:z,scope:'Frozen boundary PL traces per mesh. Two continuous realizable trial fields per phase and boundary vector. Hodge matrix/area quadrature on true geometry remains numerical.'};
}
function run(get,read,kind='protected',emit=()=>{}){const a=kind==='protected'?Fixed.initial(get,read,()=>{}):Moved.initial(get,read,()=>{});return fromBody(a,kind,emit);}
module.exports={run,fromBody};
if(require.main===module){const fs=require('fs'),p=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(p.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(p.join(__dirname,n+'.js'),'utf8'),emit=v=>console.log(JSON.stringify(v));emit(run(get,read,process.argv[3]||'protected',emit));}
