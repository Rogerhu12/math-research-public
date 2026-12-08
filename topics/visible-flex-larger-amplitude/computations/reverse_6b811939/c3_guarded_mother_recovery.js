'use strict';
const Start=require('./c3_joint_transport_case'),Base=require('./c3_canonical_marked_mother'),Guard=require('./c3_canonical_guarded_mother'),Ray=require('./c3_mother_geometry_ray'),World=require('./c3_coherent_world_case'),Check=require('./c3_static_graph_mother_case'),Movie=require('./c3_whole_calibrated_movie'),Wave=require('./c3_coherent_protected_case'),Chart=require('./c3_rechart_protected_metric'),Distance=require('./c3_true_material_distances');
const phases=Array.from({length:17},(_,i)=>i/16),anchors=[0,.25,.5,.75,1],alphas=[0,.15,.30,.45,.60,.80,1];
function run(a,emit=()=>{}){
 const o={N:44,Q:32,arc:80,sites:[.85,.89,.9,.905,.91].map(x=>x*a.b.L)},m=Base.setup(a,o),zero=m.ms.map(()=>0),seed=Base.design(m,zero,8,v=>emit({firstMotherStep:v}));emit({firstMother:seed.final});
 const ray=Ray.audit(a,seed.x,alphas,{Q:48,per:1,diamRows:120,arc:96});emit({sevenRay:ray});
 const more=[-.018,-.009,0,.006,.015].map(x=>x+1.6822668431404388),sites=[...o.sites,...more],gm=Base.setup(a,{...o,sites}),cover=Guard.guard(gm,seed.x,{angles:27,per:1,bins:70,merBins:15}),guarded=Guard.fit(gm,cover.model,zero,10,v=>emit({guardedStep:v}));emit({guarded:{settings:cover.settings,stations:cover.scanStations,rows:cover.unique,steps:guarded.history.length,final:guarded.final,body:guarded.body}});
 const fm=Base.setup(a,{N:90,Q:52,arc:128,sites}),choices=[];
 if(guarded.history.length)choices.push({tag:'guarded',x:guarded.x});
 for(const r of ray.out.slice().reverse())if(r.alpha>0&&r.CD<10&&r.seven>.2&&r.support>r.D0/10)choices.push({tag:'ray '+r.alpha,x:seed.x.map(y=>y*r.alpha)});
 for(const candidate of choices){
  const body=Base.shape(fm,candidate.x),sample=World.cloud(a.b,body,{Q:96,per:2,diamRows:120,arc:128}),g=Base.evaluate(fm,candidate.x,false),support=Math.min(...a.capSupport,sample.shoulderSupport),qualified=sample.CD<10&&sample.potentialBareEndSeven>.2&&support>sample.D0/10;
  emit({staticCheck:{tag:candidate.tag,qualified,cloud:sample,bareGram:g.peak,bareRms:g.rms,logRatios:g.logLengths,markedDistances:g.dist}});
  if(!qualified)continue;
  const A={...a,body,actual:sample},fd=[.00013,.000065].map(h=>Check.actualJetCheck(body,a.b.L,h)),W=Wave.word(a.b),opt={K:6,J:2,M:2,N:72,Q:36,arc:128,sites,phases};
  const M=Movie.sample(A,W,[[0],[0]],opt),fit=Chart.fit({...M,rows:M.rows.filter(p=>anchors.includes(p.time)),o:{...opt,phases:anchors,peakWeight:5,goal:.05}},7),rechart=Chart.evaluate(M,fit.x),distance=Distance.compare(M,50,2);
  return {selected:candidate.tag,fd,D0:sample.D0,staticC:sample.C,staticCD:sample.CD,staticMark:sample.potentialBareEndSeven,staticSupport:support,movie:M.states,peakCD0:Math.max(...M.states.map(r=>r.CD0)),seven:M.states.at(-1).seven,minSupport:Math.min(...M.states.map(r=>r.support)),rawG:Math.max(...M.states.map(r=>r.g)),mapped:{g:rechart.g,rms:rechart.rms,det:rechart.continuity.detLower,pin:rechart.pinError,phases:rechart.phases},distance};
 }
 return {selected:null,tested:choices.map(q=>q.tag),reason:'No new static candidate passed the denser curvature, seven-mark and support gates.'};
}
module.exports={run};
if(require.main===module){const fs=require('fs'),path=require('path'),hash=require('crypto'),d=process.argv[2];if(!d)throw Error('provide six-stage directory');const get=n=>JSON.parse(fs.readFileSync(path.join(d,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8'),emit=v=>console.log(JSON.stringify(v)),word=fs.readFileSync(path.join(d,'selected.json'));emit({selectedBytes:word.length,selectedSHA256:hash.createHash('sha256').update(word).digest('hex')});const a=Start.initial(get,read,()=>{});emit(run(a,emit));}
