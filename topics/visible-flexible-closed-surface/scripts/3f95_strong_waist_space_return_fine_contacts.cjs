'use strict';
const fs=require('fs'),path=require('path');
const {setup}=require('./3f95_strong_waist_geodesic_space_return.cjs');
// The registered producer deliberately exports only its public field interface.
 // Load exactly its audited bytes and expose the same linearized operators.
const disk=fs.readFileSync(path.join(__dirname,'3f95_strong_waist_space_return_threefold.cjs'),'utf8');
if(require('crypto').createHash('sha256').update(disk).digest('hex')!=='c5285477250837986d2659cf32e734c8363ed1f84597b9fd4d82e0a710efa4a7')throw Error('different prior physical producer');
const internal={exports:{}};
const code=disk+'\nmodule.exports={stage,observe,nodes,current,scores,measure,normal,jac,coneDebt,curvRows,interpolate,tensorSHA};';
new Function('module','require',code)(internal,require);
const {stage,observe,nodes,current,scores,measure,normal,jac,coneDebt,curvRows,interpolate,tensorSHA}=internal.exports;
function refine(c,oldN,oldM){
 const om=3*oldM+2,newM=oldM+2,nm=3*newM+2,nn=2*oldN;
 const out=new Float64Array((nn-3)*nm),mask=[1,4,6,4,1];
 for(let i=0;i<oldN-3;i++)for(let k=0;k<om;k++)for(let j=0;j<=4;j++)
    out[(2*i+j)*nm+k]+=mask[j]*c[i*om+k]/8;
 return out;
}
function metricLines(p,z){
 const {vals,J}=jac(p,z),[a,y,d]=vals,ang=.5*Math.atan2(Math.SQRT2*y,a-d);
 const cs=Math.cos(ang),sn=Math.sin(ang),gap=Math.hypot(a-d,Math.SQRT2*y);
 let r=[];for(const [sgn,x,w,k] of [[-1,-sn,cs,(a+d-gap)/2],[1,cs,sn,(a+d+gap)/2]]){
  let grad=Float64Array.from(J[0],(v,j)=>sgn*(x*x*v+Math.SQRT2*x*w*J[1][j]+w*w*J[2][j]));
  r.push([sgn*k,grad]);
 }return r;
}
function selectCuts(pts,c,W,cap){
 let bins=[[],[],[]],top=[0,0,0];const put=(g,val,p,id,sign,sgn)=>{bins[g].push({val,p,id,sign,sgn});top[g]=Math.max(top[g],val);};
 for(const p of pts){
  const z=current(p,c),v=measure(z,p.row),d=coneDebt(p,z);
  if(v[0]>W[0]*.64){for(const [i,[value]] of metricLines(p,z).entries())if(value>W[0]*.64)put(0,value,p,i,i?1:-1,0);}
  if(v[1]>2.42||d>Math.max(0,W[2]*.58-.015)){
   const cur=curvRows(p,z);
   for(const [i,[value]] of cur.entries()){
    if(Math.abs(value)>2.40)put(1,Math.abs(value),p,i,Math.sign(value),1);
    if(p.row.Kg>1e-10){let miss=p.row.Kg/2.7+p.side*value;if(miss>Math.max(-.025,W[2]*.57-.02))put(2,miss,p,i,p.side,1);}
   }
  }
 }
 let result=[];for(let g=0;g<3;g++){
  bins[g].sort((a,b)=>b.val-a.val);let seen=[];
  for(let item of bins[g]){
   if(seen.some(o=>Math.abs(o.p.v-item.p.v)<.035&&Math.abs(o.p.u-item.p.u)<.095&&o.id===item.id))continue;
   seen.push(item);if(seen.length>=(g===0?14:12))break;
  }
  for(const it of seen){
   const {p,val,id,sign,sgn}=it; const d=sgn?curvRows(p,current(p,c))[id][1]:metricLines(p,current(p,c))[id][1];
   const gval=Float64Array.from(d,x=>sgn?sign*x:x);
   const limit=g===0?.86*W[0]:g===1?cap+Math.max(0,W[1]-cap)*.55:.001+Math.max(0,W[2]-.001)*.73;
   result.push({p,grad:gval,bound:limit-val});
  }
 }return result;
}
function coupledContactStage(state,side,h,opts){
 const initial=Float64Array.from(opts.warm),pts=nodes(state,h,side,opts,.19,.36),aux=nodes(state,h,side,{...opts,rad:opts.rad+5,angles:opts.angles+3},.743,.81);
 const all=[...pts,...aux];let c=initial,report=scores(all,c),history=[report.peaks];
 for(let t=0;t<opts.steps;t++){
  let W=report.peaks,op=normal(pts,c,W[0],opts.reg,opts.wall,opts.target,true),cuts=selectCuts(all,c,W,opts.K);
  const dotrow=(r,d)=>r.grad.reduce((s,v,j)=>s+v*d[r.p.ids[j]],0);
  for(let q of cuts){let full=new Float64Array(c.length);q.grad.forEach((x,j)=>{full[q.p.ids[j]]=x;});q.D=op.inverse(full);q.norm=dotrow(q,q.D);}
  let best=null;const merit=(values)=>values[0]+.17*Math.max(0,values[1]-opts.K)+.20*values[2];
  for(let base of [0,1]){
   let d=Float64Array.from(op.d,x=>base*x),lambda=new Float64Array(cuts.length);
   for(let iter=0;iter<65;iter++)for(let ii=0;ii<cuts.length;ii++){
    let q=cuts[ii];if(q.norm<1e-13)continue;let delta=Math.max(0,lambda[ii]+(dotrow(q,d)-q.bound)/q.norm)-lambda[ii];lambda[ii]+=delta;
    if(delta!==0)for(let j=0;j<d.length;j++)d[j]-=delta*q.D[j];
   }
   for(let alpha of [1,.65,.35,.2,.1,.05,.022,.01]){
    let c1=Float64Array.from(c,(x,j)=>x+alpha*d[j]),st=scores(all,c1);
    if(st.peaks[0]>Math.max(.004,W[0]*1.015)||st.peaks[1]>Math.max(opts.K+.012,W[1]+.004)||st.peaks[2]>W[2]+.001)continue;
    if(merit(st.peaks)<merit(W)-5e-7&&(!best||merit(st.peaks)<merit(best.st.peaks)))best={c:c1,st,alpha,base};
   }
  }
  if(!best)break;c=best.c;report=best.st;history.push([...report.peaks,best.alpha,best.base]);
 }
 return {c:Array.from(c),history,where:report.where};
}

function execute(pass,folder){
 const fine=pass==='fine';if(!fine&&pass!=='green')throw Error('expected fine or green');
 const prior=JSON.parse(fs.readFileSync(path.join(folder,fine?'knots-field.json':'fine-field.json'),'utf8'));
 if(tensorSHA(prior.C)!==prior.sha)throw Error('control hash mismatch');
 const fixed={left:.22,seedLeft:.65,nmode:7,spans:30,knots:true};
 const options=fine?{rad:20,angles:15,steps:4,reg:3e-7,wall:.005,target:2.55,K:2.665,gramCap:.043}:
    {rad:17,angles:12,steps:6,reg:5e-7,wall:.004,target:2.55,K:2.68};
 const C=[[],[]],history=[];const state=setup(2048);
 for(let side of [-1,1])for(let i=0;i<9;i++){
   const n=side<0?0:1;let warm=prior.C[n][i];if(fine)warm=refine(warm,15,5);
   const solve=fine?stage:coupledContactStage;
   const result=solve(state,side,Math.PI*i/24,{...fixed,...options,warm});
   C[n].push(result.c);history.push(result.history);
   console.log(JSON.stringify({side,i,steps:result.history.length-1,terminal:result.history.at(-1)}));
 }
 const identity={pass,sha:tensorSHA(C),parent:prior.sha,C,history};
 fs.writeFileSync(path.join(folder,pass+'-field.json'),JSON.stringify(identity));
 const info=fine?observe(state,fixed,C,25,125,53):observe(state,fixed,C,27,135,55);
 console.log(JSON.stringify({sha:identity.sha,parent:prior.sha,used:history.reduce((a,v)=>a+v.length-1,0),info}));
}
module.exports={refine,coupledContactStage,execute};
if(require.main===module)execute(process.argv[2],process.argv[3]);
