'use strict';
const Sol=require('./c3_frozen_arc_refine'),W=require('./c3_selected_geometry'),S=require('./c3_two_collar'),B=require('./c3_two_release_case'),T=require('./c3_two_collar_metric'),Chart=require('./c3_two_chart_case');
const options={k:19,j:7,rb:28,qb:4,gram:.024,curv:1.994,gauss:1.05,diam:4.91,gw:1,cw:.24,kw:.00018,gmax:.60,cmax:.30,kmax:.00014,dw:.24,iters:12,damp:.003,disp:.045,cloudRings:80,north:1.65,south:.52,steps:225};
function small(a,b){const n=b.length,m=a.map((r,i)=>[...r,b[i]]);for(let k=0;k<n;k++){let p=k;for(let i=k+1;i<n;i++)if(Math.abs(m[i][k])>Math.abs(m[p][k]))p=i;[m[k],m[p]]=[m[p],m[k]];const t=m[k][k];if(Math.abs(t)<1e-14)throw Error('mark constraint rank');for(let j=k;j<=n;j++)m[k][j]/=t;
 for(let i=0;i<n;i++)if(i!==k){const f=m[i][k];for(let j=k;j<=n;j++)m[i][j]-=f*m[k][j];}}return m.map(r=>r[n]);}
const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0),brief=({rows,...v})=>v;
function solve(M,start,o){let z=start.slice(),mu=o.damp;const logs=[],initial=brief(M.evaluate(z));
 for(let it=0;it<o.iters;it++){const a=M.evaluate(z,true),n=M.n,H=Array.from({length:n},()=>new Float64Array(n)),rhs=new Float64Array(n);
  for(const r of a.rows){const nz=[];for(let j=0;j<n;j++)if(r.a[j])nz.push(j);for(let t=0;t<nz.length;t++){const i=nz[t],q=r.w*r.a[i];rhs[i]-=q*r.v;for(let k=0;k<=t;k++)H[i][nz[k]]+=q*r.a[nz[k]];}}
  let hit=false;for(let j=0;j<5&&!hit;j++){
   const lin=Sol.factor(H,n-1,mu),v=lin(rhs),P=M.anchor.map(lin),Gram=M.anchor.map(r=>P.map(p=>dot(r,p))),lam=small(Gram,M.anchor.map(r=>dot(r,v)+dot(r,z)));
   const delta=v.map((y,i)=>y-lam.reduce((a,c,j)=>a+c*P[j][i],0));
   for(const f of [1,.5,.25,.125,.0625]){const y=z.map((x,i)=>x+f*delta[i]);if(Math.max(...y.map(Math.abs))>o.disp)continue;const b=M.evaluate(y);
    if(b.loss<a.loss*(1-1e-8)&&b.C<=Math.max(a.C+.0002,2.027)&&b.D<=Math.max(a.D+.0006,4.935)){logs.push({...brief(b),f,mu});z=y;mu=Math.max(.000015,mu*.8);hit=true;break;}}
   if(!hit)mu*=6;}if(!hit)break;
 }return {z,initial,logs,anchors:M.anchor.map(r=>dot(r,z))};
}
function plan(get,read,grid,o=options){
 const j=get('joint'),seed=get('peak'),g=get('target'),prior=get('weak').z,z=get('both').z,chi=get('true-chart');
 const p=S.make(read,g,seed,prior,B.opts.south,B.opts.cut,B.opts.K,true).prep(j.x,j,read,grid);
 return W.prepare(p,z,chi,Chart.options,T.radialMetric(g,prior,z,B.opts),o);
}
const base={...B.fine,Q:128,rad:86,steps:225},fine={...B.fine,Q:256,rad:141,steps:360};
function stage(name,get,read){const mode=name==='fit',o=mode?options:{...options,cloudRings:110,steps:360},M=plan(get,read,mode?base:fine,o);
 return mode?solve(M,Array(M.n).fill(0),o):brief(M.evaluate(get('selected').z));}
module.exports={plan,solve,options,base,fine,stage};
if(require.main===module){const fs=require('fs'),path=require('path'),mode=process.argv[2],dir=process.argv[3],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8'),val=stage(mode,get,read);
 if(mode==='fit'){const p=path.join(dir,'selected.json');fs.writeFileSync(p+'.part',JSON.stringify(val)+'\n');fs.renameSync(p+'.part',p);console.log(JSON.stringify({...val,z:undefined}));}else console.log(JSON.stringify(val));}
