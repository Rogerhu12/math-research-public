'use strict';
const Start=require('./c3_joint_transport_case'),T=require('./c3_coherent_transport_movie'),P=require('./c3_phase_transport_projection'),A=require('./c3_transport_geometry'),W=require('./c3_coherent_world_case'),Static=require('./c3_coherent_static_repair'),C=require('./c3_comoving_curvature'),H=require('./c3_transport_high_modes'),Spectrum=require('./c3_transport_time_spectrum');
function fitParent(base,emit){const {b,body,actual}=base,projection=P.select(b,body.geom,{N:23,Q:18,nt:12}),opts={N:36,Q:18,K:7,J:2,M:2,lambda:projection.best.lambda,cw:8,cdGoal:9.78,D:actual.D0,phases:Array.from({length:7},(_,j)=>j/6)};
 const model=T.prepare(b,body.geom,opts),v=T.fit(model,12,undefined,line=>emit({parentStep:line}));emit({parent:{projection,initial:v.initial,final:v.final,steps:v.history}});return {opts,x:v.x};}
function denseInitial(b,body,opts,x){const {na}=T.parts(opts.J,opts.K,opts.M),s=Static.make(b,body,opts.K,opts.J),geom=s.shape(x.slice(0,na));
 return W.cloud(b,{...body,geom},{Q:128,per:2,diamRows:120,arc:128});}
function completeAudit(base,body,opts,x,emit){const {b,capSupport}=base,initial=denseInitial(b,body,opts,x),movie=A.audit(b,body.geom,opts,x,{N:101,Q:54,uts:16,diamRows:120,capSupport},r=>emit({slice:r})),D0=Math.max(initial.D0,movie.D0),CD=Math.max(initial.C,...movie.states.map(v=>v.C))*D0;
 const report={initial,movie,D0,CD,mark:movie.states.at(-1).absoluteSeven/D0,support:Math.min(initial.shoulderSupport,...capSupport,movie.minSupport)};
 emit({summary:{D0,CD,mark:report.mark,support:report.support,maxG:movie.maxG}});return report;}
function frequency(base,body,opts,x,states){const outer=body.st.at(-2),inner=body.st[1],pts=[];
 for(const r of [...states].sort((a,b)=>b.g-a.g)){if(!r.gAt)continue;const [s,p]=r.gAt;if(s<=inner||s>=outer||pts.some(z=>Math.abs(z.s-s)<.012&&Math.abs(z.p-p)<.12))continue;
 const site=Spectrum.site(base.b,body.geom,opts,x,s,p);pts.push({s,p,...Spectrum.scan(site,{keep:body.keep,lambda:opts.lambda,M:opts.M,samples:2048,intervals:48})});if(pts.length===5)break;}return pts;}
function runFrom(base,read,mode='repair',emit=()=>{}){
 const {b,body}=base,{opts,x}=fitParent(base,emit),start=denseInitial(b,body,opts,x);emit({unacceptedJointInitial:start});
 const correction=C.correct(b,body,opts,x,start.D0,{},z=>emit({comoving:z})),F=correction.world;
 const current=completeAudit(base,F,opts,x,emit),local=frequency(base,F,opts,x,current.movie.states),report={correction:correction.history,current,local};emit({timeSpectra:local});
 if(mode!=='diagonal'||current.CD>=10||current.mark<.2||current.support<=.1*current.D0)return {...report,diagonal:'not requested or corrected complete numerical geometry outside design gate'};
 const worst=[...current.movie.states.flatMap(v=>[v.cAt?.[0],v.gAt?.[0]]),current.initial.where?.[0]].filter(Number.isFinite);
 // Keep A and the new donor fixed in this phase. B is expanded along the
 // dominant travelling frequencies plus the original low temporal modes.
 const o={...opts,J:6,M:6,sharedJ:-1,freeJ:2,freeM:2,band:0,N:38,Q:22,D:current.D0,cw:12,cdGoal:9.80,peakWeight:10,eigenWeight:5,gramGoal:.060,cdGuard:9.985,phases:Array.from({length:9},(_,j)=>j/8),extraS:[...new Set(worst)]};
 const z0=H.transfer(x,opts,o),v=H.refine(b,F.geom,o,z0,read,8,s=>emit({diagonal:s})),end=completeAudit(base,F,o,v.x,emit);return {...report,diagonal:{active:v.active,initial:v.initial,history:v.history,final:v.final,end,spectra:frequency(base,F,o,v.x,end.movie.states)}};}
module.exports={runFrom,fitParent,denseInitial,completeAudit,frequency};if(require.main===module){const fs=require('fs'),p=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(p.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(p.join(__dirname,n+'.js'),'utf8'),emit=z=>console.log(JSON.stringify(z));console.log(JSON.stringify(runFrom(Start.initial(get,read,emit),read,process.argv[3]||'repair',emit)));}
