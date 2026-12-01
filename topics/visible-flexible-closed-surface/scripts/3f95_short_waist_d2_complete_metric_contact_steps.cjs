'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const Fields=require('./3f95_short_waist_d2_continue_open_positions.cjs');
const Open=require('./3f95_short_waist_d2_open_outer_band_positions.cjs');
const XYZ=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const hash=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');

function fullMetric(o,tau,lam,power,iters){
 const {sites,X,ncoef,nc,nr,R,Q,old}=o,N=sites.length,offs=new Int32Array(N+1),idx=[],j0=[],j1=[],j2=[],rhs=new Float64Array(ncoef),D=new Float64Array(ncoef);
 let wsum=0;
 for(let i=0;i<N;i++){
  const s=sites[i],[i0,i1,i2,i3]=s.iv,z=X[i],v=z.slice(3,6).map((v,k)=>i0*v+i2*z[6+k]),u=z.slice(3,6).map((v,k)=>i1*v+i3*z[6+k]),E=v.reduce((a,y)=>a+y*y,-1),F=v.reduce((a,y,k)=>a+y*u[k],0),G=u.reduce((a,y)=>a+y*y,-1);
  const spec=.5*(Math.abs(E+G)+Math.hypot(E-G,2*F)),w=Math.sqrt((1-tau)+tau*(spec/old.G)**power),b=[w*E,w*Math.SQRT2*F,w*G];wsum+=w*w;
  for(const [row,B,H,_,az]of s.br)for(let k=0;k<nc;k++){
   const [axis,C,Cu]=(az??s.az)[k],iD=i0*H*C+i2*B*Cu,jD=i1*H*C+i3*B*Cu;if(!iD&&!jD)continue;
   const a=2*w*v[axis]*iD,c=w*Math.SQRT2*(u[axis]*iD+v[axis]*jD),d=2*w*u[axis]*jD,k0=row*nc+k;
   idx.push(k0);j0.push(a);j1.push(c);j2.push(d);
   rhs[k0]-=a*b[0]+c*b[1]+d*b[2];D[k0]+=a*a+c*c+d*d;
  }offs[i+1]=idx.length;
 }
 const ids=Int32Array.from(idx),a=Float64Array.from(j0),b=Float64Array.from(j1),c=Float64Array.from(j2);idx.length=j0.length=j1.length=j2.length=0;
 const reg=new Float64Array(ncoef);for(let i=0;i<ncoef;i++){const j=i%nc,k=j<=o.M?j:j<=2*o.M?j-o.M:j-2*o.M-1;reg[i]=lam*wsum*(1+(.09*k)**4+(.04*R/Q)**4);D[i]+=reg[i];}
 function mv(x){const y=x.map((v,i)=>v*reg[i]);
  for(let k=0;k<N;k++){let A=0,B=0,C=0;const l=offs[k],r=offs[k+1];for(let j=l;j<r;j++){const t=x[ids[j]];A+=a[j]*t;B+=b[j]*t;C+=c[j]*t;}
   for(let j=l;j<r;j++)y[ids[j]]+=a[j]*A+b[j]*B+c[j]*C;
  }return y;}
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),x=new Float64Array(ncoef),r=Float64Array.from(rhs);
 let p=r.map((y,i)=>y/D[i]),rz=dot(r,p),start=Math.sqrt(dot(r,r)),it=0;
 for(;it<iters&&Math.sqrt(dot(r,r))>1e-6*start;it++){const ap=mv(p),den=dot(p,ap);if(!(den>0))break;const st=rz/den;
  for(let k=0;k<ncoef;k++){x[k]+=st*p[k];r[k]-=st*ap[k];}
  const y=r.map((t,k)=>t/D[k]),next=dot(r,y);p=y.map((t,k)=>t+next/rz*p[k]);rz=next;
 }
 return {x,res:Math.sqrt(dot(r,r))/start,iterations:it,sites:N,sparse_entries:ids.length};
}

function restoreContactStep(o,initial){
 const dot=(x,y)=>{let z=0;for(let i=0;i<x.length;i++)z+=x[i]*y[i];return z;};
 const pool=[],records=[];let best=null,x=Float64Array.from(initial);
 const caps={G:o.old.G-.002,K:2.601,D:3.829,B:-.006};
 for(let rep=0;rep<11;rep++){
  const dv=o.delta(x),v=o.observe(dv,1);records.push({rep,G:v.G,K:v.K,D:v.D,B:v.flat,contacts:pool.length});
  for(const al of [1,.85,.65,.45,.25,.125]){
   const y=(al===1?v:o.observe(dv,al));
   if(y.G<o.old.G&&y.K<2.606&&y.D<3.8315&&y.flat<-.0006&&(!best||y.G<best.y.G))best={y,al,rep,step:x.map(a=>a*al)};
  }
  if(v.G<caps.G&&v.K<caps.K&&v.D<caps.D&&v.flat<caps.B)break;
  const rr=o.contacts(dv);let add=0;
  for(const z of rr){
   const g=caps[z.type];if(z.val<=g)continue;
   const a=z.J,ha=o.solveRow(a),n2=dot(a,ha);
   if(!(n2>1e-25))continue;
   const b=dot(a,x)-z.fac*(z.val-g);
   pool.push({a,ha,n2,b,y:0});add++;
  }if(!add)break;
  x=Float64Array.from(initial);
  for(const p of pool)p.y=0;
  for(let pass=0;pass<65;pass++){
   let worst=0;for(const p of pool){
    const dr=(dot(p.a,x)-p.b)/p.n2,ny=Math.max(0,p.y+dr),dy=ny-p.y;
    if(Math.abs(dy)<1e-16)continue;
    worst=Math.max(worst,Math.abs(dy)*Math.sqrt(p.n2));p.y=ny;
    for(let k=0;k<x.length;k++)x[k]-=dy*p.ha[k];
   }if(worst<1e-8)break;
  }
 }
 return {best,records};
}
function solve(dir,initial,previousFile,out){
 Fields.pair(dir,initial,previousFile);
 const {data,parents:short,marked}=Open.complete(dir),previous=JSON.parse(fs.readFileSync(previousFile)),radial=JSON.parse(fs.readFileSync(path.join(dir,'physical-56-cubic-sites.json'))).knots;
 const parents=[...short,{radial_spans:previous.R,angular_order:previous.M,coefficients:previous.coefficients,complete_meridian:true,inner_equator_free:true,controls:previous.controls}];
 const R=20,M=7,n=(R-1)*(3*M+2);let c=Array(n).fill(0),hist=[];
 for(const [nr,nu,off]of [[35,81,.187],[49,101,.647],[58,119,.329]])for(let it=0;it<3;it++){
  let accepted=null;
  function advance(o){
   const gn=fullMetric(o,.985,.007,8,65),a=restoreContactStep(o,gn.x.map(v=>v*.2));
   if(a.best){accepted={...a.best.y,al:a.best.al,rep:a.best.rep};c=c.map((v,k)=>v+a.best.step[k]);}
   const rec={nr,nu,off,it,G:o.old.G,K:o.old.K,cg:gn.res,records:a.records,accepted};hist.push(rec);
   const id={native:previous.native,material:previous.material,origin:previous.controls,R,M,controls:hash(c),coefficients:c,hist};
   fs.writeFileSync(out+'.tmp',JSON.stringify(id)+'\n');fs.renameSync(out+'.tmp',out);
   console.log(JSON.stringify({nr,nu,off,it,parentGram:o.old.G,accepted,controls:id.controls}));
   return rec;
  }
  XYZ.run(data.field,marked,nr,nu,off,R,M,1,c,true,true,parents,.085,null,0,0,true,true,{openBand:true,nativeKnots:true,radial,fullMetric:advance});
  if(!accepted)break;
 }
}
module.exports={fullMetric,restoreContactStep,solve};
if(require.main===module){
 const [dir,initial,previous,out]=process.argv.slice(2);
 if(!out)throw Error('usage: INPUT 54a7.json 1962.json OUTPUT.json');
 solve(dir,initial,previous,out);
}
