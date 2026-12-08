'use strict';
const L=require('./c3_long_mother_direction'), B=require('./c3_joint_mother_direction'), U=require('./c3_dual_annulus_case'), P=require('./c3_annulus_phase_match');
const fine={full:true,N:72,Q:64,J:7,Jh:6},pass=v=>v.CD<9.995&&v.ratio>.2005&&v.support>.53;
function advance(b,init,cycles=3,progress=()=>{}){
 let ref=init,history=[];
 for(let it=0;it<cycles;it++){
  const x=ref.x, step=.004,gradient=[];for(let k=0;k<x.length;k++){const l=x.slice(),u=x.slice();l[k]-=step;u[k]+=step;gradient.push((L.state(b,u).cost-L.state(b,l).cost)/(2*step));}
  const set=[.014,.03,.055].map(trust=>{const p=L.proposal(b,x,ref.D,gradient,trust);const y=x.map((v,i)=>v+p.step[i]);return {trust,active:p.active,coarse:L.state(b,y)};});
  const candidates=set.filter(v=>v.coarse.CD<10.03&&v.coarse.ratio>.2005).sort((a,b)=>a.coarse.cost-b.coarse.cost),tested=[];
  let next=ref;
  for(const a of candidates){const z=L.state(b,a.coarse.x,fine);tested.push(z);if(pass(z)&&z.cost<next.cost)next=z;}
  if(next===ref && candidates.length){for(const t of [.5,.25,.125]){const y=x.map((v,i)=>v+t*(candidates[0].coarse.x[i]-v)),z=L.state(b,y,fine);tested.push(z);if(pass(z)&&z.cost<ref.cost){next=z;break;}}}
  history.push({it,gradient,trials:set,fine:tested,accepted:next!==ref});progress({it,accepted:next!==ref,ref:next});if(next===ref)break;ref=next;
 }
 return {init,history,ref};
}
function phase(b,ref){const g=L.geom(b,ref.x),v={g,L:b.L},ph=[.25,.5,.75,1],w=U.chart(v,32,32),C=10/ref.D,m=P.shared(w,ph,7,4,6,C),r=P.fit(m,8),f=U.chart(v,64,64),q=P.shared(f,Array.from({length:9},(_,i)=>i/8),7,4,6,C);return {C,D0:ref.D,N:w.N,Q:w.Q,fineN:f.N,fineQ:f.Q,vars:m.n,iterations:r.logs.map(v=>({it:v.it,step:v.step,loss:v.loss})),fine:q.evaluate(r.x).summary};}
function run(get,read){const one=L.run(get,read),b=B.seed(get,read),init=one.full.filter(pass).sort((a,b)=>a.cost-b.cost)[0],d=advance(b,init);return {...d,initialTime:phase(b,one.full[0]),finalTime:phase(b,d.ref)};}
module.exports={fine,pass,advance,phase,run};
if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(run(get,read)));}
