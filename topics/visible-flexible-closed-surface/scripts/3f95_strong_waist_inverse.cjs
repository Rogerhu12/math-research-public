#!/usr/bin/env node
'use strict';
const {r327Meridian}=require('./3f95_strong_oblate_native.cjs');
const {ellRim}=require('./3f95_strong_oblate_mouth.cjs');
const {fullBoundary}=require('./3f95_strong_oblate_full_cauchy.cjs');
const {solveQuadratic}=require('./3f95_strong_oblate_closure.cjs');
const {momentOp,directions,conjugate}=require('./3f95_strong_oblate_modal_complete.cjs');
const {waistTrace,motherInput,motherGeom,motherKnots,localRadii,elementJet,waistBranch}=require('./3f95_strong_waist_neumann.cjs');
const Hbasis=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
function hd(a,t,r){let y=0;for(let j=r;j<a.length;j++){let v=a[j];for(let h=0;h<r;h++)v*=j-h;y+=v*t**(j-r);}return y;}
function isFixed(m,fixed){return Array.isArray(fixed)?fixed.includes(m):m===fixed;}
function multigrid(d,A,M,J,ts,na){
 const fixed=Object.keys(A).map(Number),nm=M+1,n=nm*J,cosine=Array.from({length:na},(_,j)=>Float64Array.from({length:nm},(_,m)=>Math.cos(m*Math.PI*j/(na-1)))),
  sine=Array.from({length:na},(_,j)=>Float64Array.from({length:nm},(_,m)=>Math.sin(m*Math.PI*j/(na-1))));
 const rings=ts.map(t=>{const geo=motherGeom(t,d),modes=Array.from({length:nm},(_,m)=>elementJet(t,m,J,geo,fixed,d)),
  base=Array.from({length:na},(_,j)=>{const z=new Float64Array(6);for(const m of fixed)for(let k=0;k<6;k++)z[k]+=A[m]*modes[m].D[k]*(k===2||k===4?sine[j][m]:cosine[j][m]);return z;});
 return {t,geo,B:modes.map(q=>q.B),base};});return {d,M,J,n,nm,na,nr:ts.length,cosine,sine,rings};}
function multiPhysical(p,d){
 const fixed=Object.keys(p.A).map(Number);return {M:p.M,J:p.J,x:p.x,d,amount:[],breakpoints:motherKnots(d),prepareMode(t,m,g){
 const b=elementJet(t,m,p.J,g,fixed,d),z=Float64Array.from(b.D,q=>(p.A[m]||0)*q);
 for(let j=0;j<p.J;j++)for(let k=0;k<6;k++)z[k]+=p.x[m*p.J+j]*b.B[j][k];return z;}};}
function multiBranch(ch,A,options={},prior=null){
 const {M=7,L=4,start=[.16485,.05,.88],active=[0,2],steps=12,cg=60,order=5}=options,J=11+4*L,na=options.na||4*M+19;
 function grid(q,check=false){const ex=q.slice(3).map((v,j)=>[[3,7,9,11,13,15,17,19,21][j],v]),
   d=motherInput(ch,q[0],q[1],q[2],order,.24,ex);d.elements=L;
   return [d,multigrid(d,A,M,J,localRadii(d,check),na+(check?9:0))];}
 let q=start.slice(),x=new Float64Array((M+1)*J);if(prior){
  for(let i=0;i<Math.min(q.length,prior.q?.length||0);i++)q[i]=prior.q[i];
  for(let m=0;m<=Math.min(M,prior.M);m++){const old=prior.elements;
   for(let j=0;j<11;j++){if(j===9&&isFixed(m,Object.keys(A).map(Number))!==isFixed(m,Object.keys(prior.A||{[prior.fixed]:prior.amp}).map(Number)))continue;
    x[m*J+j]=prior.x[m*prior.J+j];}for(let h=0;h<4;h++)for(let j=0;j<Math.min(old,L);j++)x[m*J+11+h*L+j]=prior.x[m*prior.J+11+h*old+j];}}
 const scales=[.024,.027,.085,...q.slice(3).map(()=>.10)],lo=[.01,.006,.1,...q.slice(3).map(()=>-1)],hi=[.38,.55,1.25,...q.slice(3).map(()=>1)];
 const history=[];for(let it=0;it<steps;it++){const [d,G]=grid(q),a=momentOp(G,x,true),dx=conjugate(G,a,1e-7,cg).x,jdx=directions(G,a.coef,dx),
  residual=a.res.map((v,j)=>v+jdx[j]),responses=[],columns=[],n=active.length,H=new Float64Array(n*n),v=new Float64Array(n);
  for(const h of active){const vv=q.slice(),eps=scales[h]*.001;vv[h]+=eps;const [dn,Gn]=grid(vv),rr=momentOp(Gn,x).res.map((z,j)=>(z-a.res[j])/eps),
   eta=conjugate(G,{coef:a.coef,res:rr},1e-7,cg).x,z=directions(G,a.coef,eta);responses.push(eta);columns.push(z.map((v,i)=>v+rr[i]));}
  for(let i=0;i<n;i++){for(let j=0;j<residual.length;j++){const w=columns[i][j];v[i]-=w*residual[j];for(let k=0;k<=i;k++)H[i*n+k]+=w*columns[k][j];}H[i*n+i]+=.0000001/scales[active[i]]**2;}
  const cc=[];for(let j=0;j<n;j++){const t=active[j],b=Array(n).fill(0);b[j]=1;cc.push({a:b,r:Math.max(-scales[t],lo[t]-q[t])},{a:b.map(z=>-z),r:Math.max(-scales[t],q[t]-hi[t])});}
  const dp=n?solveQuadratic(H,v,cc):[];for(let j=0;j<n;j++)for(let k=0;k<x.length;k++)dx[k]+=dp[j]*responses[j][k];
  let ok=false;for(const t of [1,.6,.3,.15,.06,.022,.008]){
   const qq=q.slice();active.forEach((h,j)=>qq[h]+=t*dp[j]);if(qq.some((v,j)=>v<lo[j]-1e-7||v>hi[j]+1e-7))continue;
   const xx=x.map((v,j)=>v+t*dx[j]),[nd,ng]=grid(qq),b=momentOp(ng,xx);
   if(b.rms<a.rms*.999999&&b.h2>.018&&b.Kmax<8.75&&nd.h<1.88){x=xx;q=qq;history.push([q.slice(),b.rms,b.max,b.Kmax]);ok=true;break;}}
  if(!ok)break;}
 const [d,gv]=grid(q,true),v=momentOp(gv,x);return {d,p:{M,J,elements:L,A,q,x:Array.from(x),history,rms:v.rms,err:v.max,K:v.Kmax,order}};
}
function shoulderAngular(u,w){
 const H=Math.PI/3,R=1/.617,A=.9027109043003549,D=A-R,q=H-u,edge=.79,span=H-edge,
  cyl=[(R*R+D*D+2*R*D*Math.cos(.617*q)-1)/2,R*D*.617*Math.sin(.617*q),-R*D*.617**2*Math.cos(.617*q)];
 function series(row){const a=[0,0,0];for(let m=0;m<row.length;m++){const k=3*m,b=row[m],c=Math.cos(k*u),s=Math.sin(k*u);a[0]+=b*c;a[1]-=k*b*s;a[2]-=k*k*b*c;}return a;}
 const base=series(w.old),goal=cyl.slice();if(q>edge){const x=(q-edge)/span,y=1-x,S=x**3*(10-15*x+6*x*x),
   S1=-30*x*x*y*y/span,S2=60*x*y*(1-2*x)/span**2,g=series(w.reference);
  for(let i=0;i<w.return.length;i++){const a=w.return[i],k=i*Math.PI/span;g[0]+=a*Math.cos(k*u);g[1]-=a*k*Math.sin(k*u);g[2]-=a*k*k*Math.cos(k*u);}
  const v=g.map((z,i)=>z-cyl[i]);goal[0]+=S*v[0];goal[1]+=S*v[1]+S1*v[0];goal[2]+=S*v[2]+2*S1*v[1]+S2*v[0];}
 return base.map((x,i)=>x+w.follow*(goal[i]-x));
}
function shoulderForcing(t,u,g,d,functional){
 const cut=motherKnots(d).at(-1);if(t<=cut)return new Float64Array(6);const a=(t-cut)/(1-cut),w=1-cut,
  H=Hbasis[3],D=hd(H,a,0),Ds=hd(H,a,1)/(w*d.S),Dss=hd(H,a,2)/(w*d.S)**2,
  [v,b,c]=shoulderAngular(u,functional),U=b/g.B;
 return [D*v,Ds*v,D*U,Dss*v,(Ds-g.fp*D/g.B)*U,g.fp*Ds*v/g.B+D*c/g.B**2];
}
function shoulderGrid(d,functional,M,J,ts,na){
 const nm=M+1,n=nm*J,all=Array.from({length:nm},(_,i)=>i),cosine=Array.from({length:na},(_,j)=>Float64Array.from({length:nm},(_,m)=>Math.cos(m*Math.PI*j/(na-1)))),
  sine=Array.from({length:na},(_,j)=>Float64Array.from({length:nm},(_,m)=>Math.sin(m*Math.PI*j/(na-1))));
 const rings=ts.map(t=>{const geo=motherGeom(t,d),B=all.map(m=>elementJet(t,m,J,geo,all,d).B),
   base=all.length?Array.from({length:na},(_,i)=>shoulderForcing(t,i*Math.PI/(3*(na-1)),geo,d,functional)):[];
   return {t,geo,B,base};});return {d,M,J,n,nm,na,nr:ts.length,cosine,sine,rings};}
function shoulderPhysical(p,d){const all=Array.from({length:p.M+1},(_,i)=>i);
 return {M:p.M,J:p.J,x:p.x,d,amount:[],breakpoints:motherKnots(d),
  addAngular:(t,u,g)=>shoulderForcing(t,u,g,d,p.functional),
  prepareMode(t,m,g){const b=elementJet(t,m,p.J,g,all,d).B,z=new Float64Array(6);
   for(let j=0;j<p.J;j++)for(let k=0;k<6;k++)z[k]+=p.x[m*p.J+j]*b[j][k];return z;}};}
function shoulderBranch(ch,reference,p0,opts={}){
 const {M=p0.M,L=p0.elements,follow=.1,steps=8,cg=65,variable=[0,1,2,3,4,5,6],start=null,origin=null}=opts,J=11+4*L,
  old=origin||Array.from({length:p0.M+1},(_,m)=>p0.A?p0.A[m]??p0.x[m*p0.J+9]:m===p0.fixed?p0.amp:p0.x[m*p0.J+9]),
  na=opts.na||Math.max(91,5*M+23),order=5,scale=[.025,.025,.08,.08,.0012,.0012,.0008,.0006,.0005],
  lo=[.01,.006,.12,-1,-.05,-.05,-.03,-.03,-.03],hi=[.36,.48,1.25,1,.05,.05,.03,.03,.03];
 let q=start||p0.config||[p0.Y??p0.q[0],p0.L??p0.q[1],p0.bend??p0.q[2],0,0,0,0,0,0],x=new Float64Array((M+1)*J);
 for(let m=0;m<=Math.min(M,p0.M);m++){for(let j=0;j<11;j++){if(j===9&&!p0.functional&&!(p0.A?Object.hasOwn(p0.A,m):m===p0.fixed))continue;
  x[m*J+j]=p0.x[m*p0.J+j];}for(let k=0;k<4;k++)for(let j=0;j<Math.min(L,p0.elements);j++)x[m*J+11+k*L+j]=p0.x[m*p0.J+11+k*p0.elements+j];}
 const functional=q=>({old,reference,return:q.slice(4),follow});
 function grid(q,check=false){const d=motherInput(ch,q[0],q[1],q[2],order,.24,[[3,q[3]]]);d.elements=L;return [d,shoulderGrid(d,functional(q),M,J,localRadii(d,check),na+(check?13:0))];}
 let history=[];for(let it=0;it<steps;it++){const [d,G]=grid(q),a=momentOp(G,x,true),dx=conjugate(G,a,2e-7,cg).x,dr=directions(G,a.coef,dx),
   res=a.res.map((z,i)=>z+dr[i]),responses=[],cols=[],n=variable.length,H=new Float64Array(n*n),v=new Float64Array(n);
  for(const h of variable){const vv=q.slice(),eps=scale[h]*.002;vv[h]+=eps;const [dn,Gn]=grid(vv),
   df=momentOp(Gn,x).res.map((z,k)=>(z-a.res[k])/eps),eta=conjugate(G,{coef:a.coef,res:df},2e-7,cg).x,
   col=directions(G,a.coef,eta);responses.push(eta);cols.push(col.map((z,k)=>z+df[k]));}
  for(let j=0;j<n;j++){for(let k=0;k<res.length;k++){const z=cols[j][k];v[j]-=z*res[k];for(let i=0;i<=j;i++)H[j*n+i]+=z*cols[i][k];}
   H[j*n+j]+=.0000001/scale[variable[j]]**2;}
  const C=[];for(let j=0;j<n;j++){const id=variable[j],b=Array(n).fill(0);b[j]=1;C.push({a:b,r:Math.max(-scale[id],lo[id]-q[id])},{a:b.map(v=>-v),r:Math.max(-scale[id],q[id]-hi[id])});}
  const dp=n?solveQuadratic(H,v,C):[];for(let j=0;j<n;j++)for(let k=0;k<x.length;k++)dx[k]+=dp[j]*responses[j][k];let ok=false;
  for(const t of [1,.55,.25,.1,.035,.012]){const qq=q.slice();variable.forEach((id,j)=>qq[id]+=dp[j]*t);
   if(qq.some((v,j)=>v<lo[j]-1e-7||v>hi[j]+1e-7))continue;const [d2,g2]=grid(qq),xx=x.map((v,k)=>v+t*dx[k]),a2=momentOp(g2,xx);
   if(a2.rms<a.rms*.999994&&a2.h2>.016&&a2.Kmax<8.75&&d2.h<1.88){q=qq;x=xx;ok=true;history.push([q.slice(),a2.rms,a2.max,a2.Kmax]);break;}}
  if(!ok)break;}
 const [d,G]=grid(q,true),a=momentOp(G,x);return {d,p:{M,J,elements:L,order,config:q,functional:functional(q),history,x:Array.from(x),rms:a.rms,err:a.max,K:a.Kmax}};}

function main(argv){const ch=waistTrace(r327Meridian(768),128),target=fullBoundary(ch,.24);
 if(argv.includes('--partial-shoulder')){
  let p=null;for(const [M,L,iterations] of [[6,3,14],[9,5,12],[13,7,12],[17,9,12]])
   p=waistBranch(ch,{M,J:11+4*L,elements:L,amp:.025,design:true,iterations,cg:75},p).p;
  const reference=target.map(z=>z[0]);reference[0]-=.5*(1+.11**2);let old=null;
  for(const [follow,M,L,steps] of [[.04,8,5,9],[.1,9,5,10],[.2,10,6,10]]){
   const z=shoulderBranch(ch,reference,p,{M,L,follow,steps,cg:60,origin:old,variable:[0,1,2,3,4,5,6]});p=z.p;old=p.functional.old;
   const a=ellRim(shoulderPhysical(p,z.d),120,480,60,null,120);
   console.log(JSON.stringify({stage:'physical-arc-continuation',follow,config:p.config,M,L,rms:p.rms,scalar:p.err,gram:a.gram,K:a.maxAbsK,accepted:p.history.length}));}return;}
 let p=null;const four=argv.includes('--four-shapes'),steps=four?[[.025,6,3,11],[.025,9,5,13],[.025,12,7,13]]:[[.025,7,4,15],[.025,10,6,12],[.045,11,6,14],[.065,13,7,15]];
 for(const [amp,M,L,it] of steps){const A={1:amp,2:target[2][0]*(amp/target[1][0])**2};if(p&&amp!==p.A[1])p={...p,x:p.x.map(t=>t*amp/p.A[1])};
  const z=multiBranch(ch,A,{M,L,steps:it,cg:four?65:70,...(four?{start:[.16485,.05,.88,0],active:[0,1,2,3]}:{})},p);p=z.p;
  const a=ellRim(multiPhysical(p,z.d),96,384,48,null,96);
  console.log(JSON.stringify({stage:'inverse-waist-harmonics',amp,M,L,config:p.q,gram:a.gram,K:a.maxAbsK,rms:p.rms,scalar:p.err,accepted:p.history.length}));}}
module.exports={multiBranch,multiPhysical,shoulderAngular,shoulderBranch,shoulderPhysical};
if(require.main===module)main(process.argv.slice(2));