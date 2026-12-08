'use strict';
const Init=require('./c3_joint_transport_case'),Exchange=require('./c3_transport_exchange_case'),Fix=require('./c3_comoving_curvature'),Static=require('./c3_coherent_static_repair'),Jet=require('./c3_transport_ring_jets'),Trans=require('./c3_coherent_transport_movie'),Shape=require('./c3_marked_cartesian_collocation'),Marks=require('./c3_transport_geometry'),Cap=require('./c3_cap_height_band'),Grid=require('./c3_full_material_rechart'),Fit=require('./c3_rechart_protected_metric'),Distance=require('./c3_true_material_distances');
const P=2*Math.PI/3,eq=n=>Array.from({length:n+1},(_,k)=>k/n),dot=(a,b)=>a.reduce((s,t,i)=>s+t*b[i],0);
function released(K,J,M,free){
 const d=Grid.layout(K,J,M);
 if(free)for(const cols of d.cols){const newCols=cols.filter(m=>!m.even&&m.l===1).map(m=>({...m,id:d.n++,even:true,pin:!m.odd}));cols.push(...newCols);}
 return d;
}
function prepare(a,o){
 const {b,body,actual0,opts,word,capSupport}=a,layout=Trans.parts(opts.J,opts.K,opts.M),st=[...new Set([...eq(o.N).map(v=>v*b.L),b.mark,...(o.extraS||[])])].sort((x,y)=>x-y);
 const geometry=o.phases.map(time=>({time,C:b.capC,det:Infinity,support:Math.min(...capSupport),seven:0})),pairs=geometry.map(()=>[]),rows=[];
 for(const s of st)for(let j=0;j<o.Q;j++){
  const y=j/o.Q,p=P*y,f=Jet.components(b,opts,word,s,p,layout),initial=Jet.raw(actual0.geom,s,p)[0],X0=Trans.rot(initial,p);
  for(const [i,t] of o.phases.entries()){const h=Math.PI*t/3,Y=Jet.compose(Jet.raw(body.geom,s,p+h),f,opts,h),g=Trans.form(Y);
   if(!(g.every(Number.isFinite)&&g[0]*g[2]>g[1]*g[1]))throw Error('singular or nonfinite world');
   rows.push({x:s/b.L,y,time:t,g:[g[0]*b.L**2,g[1]*b.L*P,g[2]*P**2]});
   if(o.geometry){const v=Shape.obs(Y,g),z=geometry[i];if(!Number.isFinite(v.C)||!(v.det>0))throw Error('undefined curvature');z.C=Math.max(z.C,v.C);z.det=Math.min(z.det,v.det);z.support=Math.min(z.support,dot(v.N,[Y[0][0],Y[0][1],Y[0][2]-2.4]));if(s===b.mark&&(j===0||j*2===o.Q))pairs[i].push([X0,Trans.rot(Y[0],p+h)]);}
  }
 }
 if(o.geometry)for(let i=0;i<geometry.length;i++)geometry[i].seven=Math.max(Marks.seven(pairs[i],0),Marks.seven(pairs[i],Cap.input.H));
 return {b,F:actual0,o,rows,geometry,def:released(o.K,o.J,o.M,o.freeEndpoint)};
}
function initial(get,read,emit){
 const a=Init.initial(get,read,z=>{if(z.repair)emit(z);}),p=Exchange.fitParent(a,()=>{}),d=Exchange.denseInitial(a.b,a.body,p.opts,p.x),fix=Fix.correct(a.b,a.body,p.opts,p.x,d.D0,{},s=>emit({comoving:s})),w=fix.world,z=Exchange.completeAudit(a,w,p.opts,p.x,()=>{});
 const {na}=Trans.parts(p.opts.J,p.opts.K,p.opts.M),geom=Static.make(a.b,w,p.opts.K,p.opts.J).shape(p.x.slice(0,na));const input={C:z.CD/z.D0,D0:z.D0,CD0:z.CD,mark:z.mark,support:z.support,gram:z.movie.maxG};emit({input});
 if(!(input.CD0<10&&input.mark>.2&&input.support>.1*input.D0))throw Error('unaccepted initial physical movie');
 return {...a,body:w,actual0:{...w,geom},opts:p.opts,word:p.x,input,sites:[...new Set(z.movie.states.flatMap(r=>[r.cAt?.[0],r.gAt?.[0]]).filter(Number.isFinite))]};
}
function run(a,emit=()=>{},pilot=false){
 const o={K:pilot?6:7,J:pilot?2:3,M:2,N:pilot?16:33,Q:pilot?12:22,goal:.048,peakWeight:6,phases:eq(pilot?4:8),freeEndpoint:true};
 const train=prepare(a,o),z=Fit.fit(train,pilot?6:14,undefined,l=>emit({chartStep:l}));
 const f=prepare(a,{...o,N:pilot?46:89,Q:pilot?24:48,phases:eq(16),extraS:a.sites,geometry:true}),before=Fit.evaluate(f,Array(f.def.n).fill(0)),after=Fit.evaluate(f,z.x);
 const x=Distance.compare(f,pilot?32:50,2),f2=prepare(a,{...o,N:pilot?78:145,Q:pilot?42:72,phases:[0,1]}),x2=Distance.compare(f2,pilot?44:72,3);
 return {input:a.input,budget:o,variables:f.def.n,accepted:z.history.length,freeEndpoint:true,baseline:{maxG:before.g,rms:before.rms},after,CD0:a.input.D0*Math.max(...f.geometry.map(v=>v.C)),minSupport:Math.min(...f.geometry.map(v=>v.support)),minShoulderAreaSquared:Math.min(...f.geometry.map(v=>v.det)),sevenOverD0:f.geometry.at(-1).seven/a.input.D0,distance:{coarse:x,fine:x2},mirrorCurves:'Mirror arc lengths are diagnostics for the world. The endpoint map here can move each mirror arc while preserving its marked point and cap ends.'};
}
module.exports={released,prepare,initial,run};
if(require.main===module){const fs=require('fs'),p=require('path'),d=process.argv[2],get=n=>JSON.parse(fs.readFileSync(p.join(d,n+'.json'),'utf8')),read=n=>fs.readFileSync(p.join(__dirname,n+'.js'),'utf8'),emit=v=>console.log(JSON.stringify(v));emit(run(initial(get,read,emit),emit,process.argv[3]==='pilot'));}
