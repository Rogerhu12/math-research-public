'use strict';
const Start=require('./c3_joint_transport_case'),Protected=require('./c3_coherent_protected_case'),Chart=require('./c3_rechart_protected_metric'),Distance=require('./c3_true_material_distances');
const phases=n=>Array.from({length:n+1},(_,j)=>j/n);
function run(a,word,emit=()=>{},pilot=false){
 const {b,body,actual,capSupport}=a,w=word||Protected.word(b);
 const o={K:pilot?6:7,J:pilot?2:3,M:2,N:pilot?20:32,Q:pilot?12:18,arc:pilot?64:96,goal:.055,peakWeight:5,phases:phases(pilot?4:6)};
 const m=Chart.prepare(b,body,w,o),fit=Chart.fit(m,pilot?6:12,undefined,row=>emit({step:row}));
 const fo={...o,N:pilot?44:88,Q:pilot?24:48,arc:128,geometry:true,phases:phases(pilot?8:16)};
 const f=Chart.prepare(b,body,w,fo),bare=Chart.evaluate(f,Array(f.def.n).fill(0)),rechart=Chart.evaluate(f,fit.x);
 const caps=Math.min(...capSupport),D0=actual.D0,metrics={D0,CD0sample:D0*Math.max(...f.geometry.map(p=>p.C)),supportSample:Math.min(caps,...f.geometry.map(p=>p.support)),minShoulderAreaSquared:Math.min(...f.geometry.map(p=>p.minDet)),endSevenOverD0:f.geometry.at(-1).seven/D0};
 if(!Object.values(metrics).every(Number.isFinite)||metrics.minShoulderAreaSquared<=0)throw Error('invalid physical metric audit');
 emit({geometry:metrics,sourcePeak:bare.g,adjustedPeak:rechart.g,continuousMonotonicity:rechart.continuity});
 const graph=Distance.compare(f,pilot?28:48,2);
 const go={...o,N:pilot?72:132,Q:pilot?42:72,arc:pilot?128:192,phases:[0,1]},g=Chart.prepare(b,body,w,go),graphFine=Distance.compare(g,pilot?44:72,3);
 return {definition:'Each phase world pulled to source labels by inverse triangular map; physical shapes, two cap germs and terminal anchors fixed.',budget:{training:o,steps:pilot?6:12,verification:fo,secondGraph:go},variables:m.def.n,accepted:fit.history.length,training:{bare:fit.initial.g,adjusted:fit.final.g,rms:fit.final.rms},bare,rechart,metrics,distance:{graph,graphFine}};
}
module.exports={run};
if(require.main===module){
 const fs=require('fs'),p=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(p.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(p.join(__dirname,n+'.js'),'utf8'),emit=r=>console.log(JSON.stringify(r));
 const a=Start.initial(get,read,r=>{if(r.repair)emit(r);});
 emit(run(a,null,emit,process.argv[3]==='pilot'));
}
