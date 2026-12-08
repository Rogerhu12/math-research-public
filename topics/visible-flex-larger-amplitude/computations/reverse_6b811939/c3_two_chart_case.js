'use strict';
const R=require('./c3_two_release_case'),S=require('./c3_two_collar'),P=require('./c3_true_material_map'),T=require('./c3_two_collar_metric'),C=require('./c3_cap_height_band');
const options={k:16,j:6,target:.032,iters:10},fopt={...R.opts,Q:64,rad:64,steps:180};
function bounds(z,L,K,J){
 const h=L/(K+3),at=(i,j)=>i<0||i>=K?0:z[i*2*J+j];let es=0,ep=0,as=0,ap=0;
 for(let i=0;i<=K;i++){let a=0,b=0,c=0,d=0;for(let j=1;j<=J;j++){const m=2*j-2,p=at(i,m),t=at(i,m+1);
  a+=Math.abs(p-at(i-1,m))/h;b+=3*j*Math.abs(p);c+=Math.abs(t-at(i-1,m+1))/h;d+=3*j*Math.abs(t);}
 es=Math.max(es,a);ep=Math.max(ep,b);as=Math.max(as,c);ap=Math.max(ap,d);}
 return {es,ep,as,ap,detLower:(1-es)*(1-ap)-ep*as};
}
function choose(M,z){const Q=M.rows[0].y.length,L=M.rows.at(-1).s,apply=M.model.apply(z),q=[0,Math.PI];let best=[0,0];
 for(const r of M.rows){const v=[r.y[0],r.y[Q/2]].map(a=>a.map(x=>x.slice()));apply(r.s,L,q,v);
  const a=v[0][0],b=v[1][0],dz=a[2]-b[2],m=.5*(a[2]+b[2]),h=a[0]+b[0],val=Math.hypot(h,dz);
  const price=-a[0]*b[0]>=dz*dz/2&&Math.SQRT2*Math.max(Math.abs(m),Math.abs(C.input.H-m))>2*val?val:Math.abs(h);
  if(price>best[1])best=[r.s,price];}return best;}
function plan(j,seed,g,z2,x,read,fine,mark){
 const o=fine?R.fine:fopt,M=S.make(read,g,seed,z2,o.south,o.cut,o.K,fine).prep(j.x,j,read,o);
 const where=mark===undefined?choose(M,x):[mark,null],opt={...options,mark:where[0]},L=M.rows.at(-1).s;
 const evalm=T.radialMetric(g,z2,x,R.opts),Q=P.prepare(M,x,evalm,opt);
 return {Q,opt,L,where,M};
}
function stage(name,get,read){
 const j=get('joint'),seed=get('peak'),g=get('target'),z2=get('weak').z,x=get('both').z;
 if(name==='fit'){const p=plan(j,seed,g,z2,x,read,false),r=P.solve(p.Q,Array(p.Q.n).fill(0),p.opt);
  return {...r,mark:p.where,bounds:bounds(r.z,p.L,p.opt.k,p.opt.j)};}
 const r=get('true-chart'),p=plan(j,seed,g,z2,x,read,true,r.mark[0]);
 const raw=p.Q.evaluate(Array(p.Q.n).fill(0)),v=p.Q.evaluate(r.z);
 delete raw.H;delete raw.b;delete v.H;delete v.b;
 return {raw,chart:v,mark:r.mark,bounds:bounds(r.z,p.L,p.opt.k,p.opt.j),Q:p.M.rows[0].e.length,rings:p.M.rows.length};
}
module.exports={stage,plan,bounds,choose,options,fopt};if(require.main===module){
 const fs=require('fs'),path=require('path'),dir=process.argv[2],mode=process.argv[3],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');
 const r=stage(mode,get,read);if(mode==='fit'){const p=path.join(dir,'true-chart.json');fs.writeFileSync(p+'.part',JSON.stringify(r)+'\n');fs.renameSync(p+'.part',p);console.log(JSON.stringify({...r,z:undefined}));}
 else console.log(JSON.stringify(r));
}