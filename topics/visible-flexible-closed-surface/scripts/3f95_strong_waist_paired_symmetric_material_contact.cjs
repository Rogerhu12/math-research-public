'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs');
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const T=require('./3f95_strong_waist_paired_wing_chebyshev.cjs');
const W=require('./3f95_strong_waist_paired_wing_full_gn_observer.cjs');
const G=require('./3f95_strong_waist_paired_wing_geometry_exchange.cjs');
const N=require('./3f95_root_paired_full_normal.cjs');
const SP=require('./3f95_root_paired_tensor_spatial.cjs');
const S=require('./3f95_strong_waist_paired_rotoreflection.cjs');
const DP=require('./3f95_strong_waist_paired_symmetric_diameter_prices.cjs');
function columns(nr,mu,nt){
 const n=3*nt*(2*nr+1)*(2*mu+1),cols=[],used=new Uint8Array(n),v=new Float64Array(n);
 for(let i=0;i<n;i++){
  if(used[i])continue;
  v[i]=1;const p=S.controls(v,nr,mu,nt);v[i]=0;
  const q=[],s=N.norm(p);if(!s)continue;
  for(let j=0;j<n;j++)if(p[j]){
   if(used[j])throw Error('overlapping Fourier orbits');
   used[j]=1;q.push([j,p[j]/s]);
  }
  cols.push(q);
 }
 return {cols,n};
}
function restrict(x,b){return Float64Array.from(b.cols,q=>q.reduce((s,[i,w])=>s+w*x[i],0));}
function expand(x,b){const y=new Float64Array(b.n);b.cols.forEach((q,j)=>{for(const [i,w] of q)y[i]=w*x[j];});return y;}
function factor(A){
 const d=A.length,L=A.map(x=>Float64Array.from(x));let pivot=Infinity;
 for(let i=0;i<d;i++)for(let j=0;j<=i;j++){
  let s=.5*(A[i][j]+A[j][i]);for(let k=0;k<j;k++)s-=L[i][k]*L[j][k];
  if(i===j){if(!(s>0))throw Error('nonpositive direct pivot');pivot=Math.min(pivot,s);L[i][j]=Math.sqrt(s);}
  else L[i][j]=s/L[j][j];
 }
 function solve(rhs){const x=Float64Array.from(rhs);
  for(let i=0;i<d;i++){for(let k=0;k<i;k++)x[i]-=L[i][k]*x[k];x[i]/=L[i][i];}
  for(let i=d-1;i>=0;i--){for(let k=i+1;k<d;k++)x[i]-=L[k][i]*x[k];x[i]/=L[i][i];}
  return x;
 }
 return {solve,pivot};
}
function direction(grids,b,options){
 const geometry=W.extras(grids,options.geometryWeight??1),eq=N.markRows(grids[0],P).filter((_,i)=>i===2||i===5);
 const op=N.make(grids,P,{spatialKernel:SP,equalities:eq,rows:geometry.rows,hot:options.hot??10,ridgeRelative:options.ridge??.002});
 const nr=options.nr||2,mu=options.mu||4,temporalSlots=options.nt||3;
 const hweight=options.hweight??.0005;
 const hPenalty=Float64Array.from({length:b.n},(_,i)=>{
  const slot=Math.floor(i/3),ang=slot%(2*mu+1),r=Math.floor(slot/(2*mu+1))%(2*nr+1),h=Math.floor(slot/((2*nr+1)*(2*mu+1)));
  return hweight*((Math.ceil(r/2)**2+.5*Math.ceil(ang/2)**2)**2+.1*h**4);
 });
 const m=b.cols.length,v=new Float64Array(b.n),matrix=Array.from({length:m},()=>new Float64Array(m));
 for(let j=0;j<m;j++){
  for(const [i,w] of b.cols[j])v[i]=w;const full=op.normal(v);for(const [i] of b.cols[j])full[i]+=hPenalty[i]*v[i];const h=restrict(full,b);
  for(let i=0;i<m;i++)matrix[i][j]=h[i];for(const [i] of b.cols[j])v[i]=0;
 }
 let skew=0,scale=0;for(let i=0;i<m;i++)for(let j=0;j<m;j++){
  skew=Math.max(skew,Math.abs(matrix[i][j]-matrix[j][i]));scale=Math.max(scale,Math.abs(matrix[i][j]));
 }
 const fac=factor(matrix),rhs=restrict(op.rhs,b),x=fac.solve(rhs),a=eq.map(q=>restrict(q,b)),z=a.map(fac.solve);
 const ar=a[0],zr=z[0],aa=N.dot(ar,zr);
 const equalityPrice=N.dot(ar,x)/aa;for(let i=0;i<m;i++)x[i]-=equalityPrice*zr[i];
 const prices=grids.map(g=>DP.price(g,6,options.diameterRows??16)),constraints=[];
 for(const set of prices)for(const p of set.rows){
  const raw=restrict(p.a,b),force=fac.solve(raw),coupling=N.dot(ar,force)/aa;
  for(let i=0;i<m;i++)force[i]-=coupling*zr[i];
  const norm=N.dot(raw,force);
  if(norm>1e-12)constraints.push({raw,force,norm,coupling,limit:p.margin-(options.materialSpare??.0012),lambda:0});
 }
 let violation=0,sweeps=0;
 for(;sweeps<3000;sweeps++){
  let change=0;
  for(const q of constraints){const gap=N.dot(q.raw,x)-q.limit,jump=Math.max(-q.lambda,gap/q.norm);
   change=Math.max(change,Math.abs(jump)*Math.sqrt(q.norm));q.lambda+=jump;
   for(let i=0;i<m;i++)x[i]-=jump*q.force[i];}
  if(change<1e-12)break;
 }
 violation=Math.max(0,...constraints.map(q=>N.dot(q.raw,x)-q.limit));
 const lam=equalityPrice-constraints.reduce((s,q)=>s+q.lambda*q.coupling,0);
 const step=expand(x,b),whole=op.normalDense(step);for(let i=0;i<whole.length;i++)whole[i]+=hPenalty[i]*step[i];
 const d=restrict(whole,b);for(let i=0;i<m;i++)d[i]+=lam*ar[i]-rhs[i];
 for(const q of constraints)for(let i=0;i<m;i++)d[i]+=q.lambda*q.raw[i];
 const residual=N.norm(d)/N.norm(rhs),equality=Math.abs(N.dot(ar,x));
 const complementarity=Math.max(0,...constraints.map(q=>Math.abs(q.lambda*(N.dot(q.raw,x)-q.limit))));
 if(residual>1e-8||equality>1e-9||skew/scale>1e-11||violation>1e-8||complementarity>1e-7)throw Error('full contact audit '+[residual,violation,complementarity]);
 return {step,shape:geometry.summary,linear:{rank:m,raw:b.n,rows:op.residual.length,
   metric:op.metadata.metric_rows,extra:op.metadata.extra_rows,skew:skew/scale,ridge:op.metadata.ridge,
   equality,contactCount:constraints.length,positive:constraints.filter(q=>q.lambda>1e-9).length,sweeps,violation,complementarity,materialStart:prices.map(p=>[p.material,p.diameter]),stationarity:residual,minimum_pivot:fac.pivot}};
}
function run(opts={},parent=null,progress=()=>{}){
 const nr=opts.nr??2,mu=opts.mu??4,nt=opts.nt??3,b=columns(nr,mu,nt),time=T.spectral(8),model=C.shooting();
 const cfg={end:.64,N:64,M:21,degree:27,cells:32,sub:7,b4:.015,arcWidth:.56,alpha:3.5,nr,mu,
  temporal:nt-1,compact:true,generator:time.produce};
 const specs=opts.grids??[[5,16,5,.5,.137],[8,24,7,.5,.473],[13,32,11,.5,.711]];
 const grids=specs.map(s=>S.symmetryGrid(P.data(model,cfg,...s)));
 const c=new Float64Array(b.n);
 if(parent)for(let h=0;h<parent.nt;h++)for(let r=0;r<=2*parent.nr;r++)for(let a=0;a<=2*parent.mu;a++)for(let j=0;j<3;j++){
  if(parent.nt>nt||parent.nr>nr||parent.mu>mu)throw Error('parent is not in the trial space');
  c[3*((h*(2*nr+1)+r)*(2*mu+1)+a)+j]=parent.c[3*((h*(2*parent.nr+1)+r)*(2*parent.mu+1)+a)+j];
 }
 for(const g of grids)P.move(g,P.actions(g,c),1);
 const read=()=>grids.map(g=>P.brief(P.scan(g,false)));
 const initial=read(),accepted=[],rejected=[];let previous=initial;
 for(let k=0;k<(opts.steps??4);k++){
  const d=direction(grids.slice(0,2),b,opts),acts=grids.map(g=>P.actions(g,d.step));let won=false;
  for(const alpha of [1,.75,.5,.32,.2,.125,.08,.05,.03,.015,.0075]){
   for(let i=0;i<grids.length;i++)P.move(grids[i],acts[i],alpha);
   const v=read(),peak=Math.max(...v.map(t=>t.peak)),K=Math.max(...v.map(t=>t.K));
   let extra;
   if(v.every((z,i)=>z.peak<previous[i].peak-1e-7&&z.minArea>.004&&G.diameterTest(grids[i],z))&&
        K<Math.max(...previous.map(z=>z.K))+.0002)
    extra=W.extras(grids.slice(0,2)).summary;
   if(extra&&['product','normal','gauss'].every(key=>extra[key]<=d.shape[key]+.0005)){
    for(let i=0;i<c.length;i++)c[i]+=alpha*d.step[i];
    accepted.push({alpha,observations:v,geometry:extra,previous_geometry:d.shape,linear:d.linear});previous=v;won=true;
    progress(accepted.at(-1));break;
   }
   rejected.push({k,alpha,peak,K,extra});
   for(let i=0;i<grids.length;i++)P.move(grids[i],acts[i],-alpha);
  }
  if(!won){progress({stopped:k,linear:d.linear});break;}
 }
 return {initial,accepted,rejected,c,nr,mu,nt,rank:b.cols.length};
}
module.exports={columns,expand,restrict,factor,direction,run};
