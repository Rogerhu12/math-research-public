'use strict';
const Base=require('./c3_joint_transport_case'),Wave=require('./c3_coherent_protected_case'),Moment=require('./c3_area_modulus_response'),Mode=require('./c3_modulus_physical_modes'),Body=require('./c3_whole_calibrated_movie'),Chart=require('./c3_rechart_protected_metric'),Free=require('./c3_free_annulus_clocks'),Range=require('./c3_boundary_energy'),Distance=require('./c3_true_material_distances');
const eq=n=>Array.from({length:n+1},(_,i)=>i/n);
function train(a,w,o={N:52,Q:32,arc:64},emit=()=>{}){
 const g0=Moment.data(a,w,0,o),ref=Moment.evaluate(g0,[1.45,1.3],[0,0]),records=[];
 for(const t of [.25,.5,.75,1]){const m=Mode.prepare(Moment.data(a,w,t,o)),v=Mode.solve(m,ref,10),record={t,...v};records.push(record);emit({calibration:{t,steps:v.history.length,area:v.relativeArea,cap:v.relativeUnitCapacity,CD0:v.CD0,support:v.support,peakCoefficient:Math.max(...v.x.map(Math.abs))}});}
 return {words:[Array(records[0].x.length).fill(0),...records.map(r=>r.x)],sites:records.map(r=>r.at[0]),records};
}
function run(a,w,emit=()=>{},fine=false){
 const z=train(a,w,undefined,emit),phases=eq(16),o={K:6,J:2,M:2,N:fine?96:68,Q:fine?48:34,arc:fine?160:128,sites:z.sites,phases};
 const m=Body.sample(a,w,z.words,o),coarsePhases=[0,.25,.5,.75,1],clock=Free.compare(m,coarsePhases,fine?850:600),march={...m,rows:m.rows.filter(r=>coarsePhases.includes(r.time)),o:{...o,phases:coarsePhases,peakWeight:5,goal:.05}},r=Chart.fit(march,7,undefined,s=>emit({chartStep:s})),v=Chart.evaluate(m,r.x),end=m.states.at(-1);
 const peak=(key)=>m.states.reduce((a,b)=>a[key]>b[key]?a:b),maxArea=m.states.reduce((a,b)=>Math.abs(a.relativeArea)>Math.abs(b.relativeArea)?a:b),peakClock=clock.reduce((a,b)=>Math.abs(a.changeT)>Math.abs(b.changeT)?a:b);const dt=Range.compare(m,[0,.5,1],2,fine?850:600);
 return {budget:{train:{N:52,Q:32,arc:64,iterations:10,phases:coarsePhases},independent:o},baselineD0:a.actual.D0,physical:{G:peak('g'),CD:peak('CD0'),area:maxArea,mark:end.seven,support:Math.min(...m.states.map(q=>q.support)),minAreaSquared:Math.min(...m.states.map(q=>q.minDet)),states:m.states},boundedGauge:{g:v.g,rms:v.rms,continuous:v.continuity,pin:v.pinError,byPhase:v.phases},clock,peakClockShift:peakClock.changeT,highTraceEnergy:dt,markedDistances:Distance.compare(m,fine?70:48,fine?3:2)};
}
module.exports={train,run};
if(require.main===module){const fs=require('fs'),p=require('path'),d=process.argv[2],get=n=>JSON.parse(fs.readFileSync(p.join(d,n+'.json'),'utf8')),read=n=>fs.readFileSync(p.join(__dirname,n+'.js'),'utf8'),emit=r=>console.log(JSON.stringify(r)),a=Base.initial(get,read,()=>{});emit(run(a,Wave.word(a.b),emit,process.argv[3]==='fine'));}
