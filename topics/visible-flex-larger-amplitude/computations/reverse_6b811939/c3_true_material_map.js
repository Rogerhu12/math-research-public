'use strict';
const {FFT}=require('./r389_receiver_core'),Spline=require('./c3_frozen_arc_design'),U=require('./c3_frozen_arc_refine');
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function prepare(M,z,metric,o){
 const Q=M.rows[0].e.length,L=M.rows.at(-1).s,ft=new FFT(Q),J=o.j,K=o.k,d=2*J,n=d*K,sp=Spline.controls(L,K,1),ang=Array.from({length:Q},(_,i)=>M.model.angular(i*2*Math.PI/Q)),anchor=Array(n).fill(0);
 for(const [k,f] of sp.radial(o.mark))for(let j=1;j<=J;j+=2)anchor[k/sp.d*d+2*j-2]=f;
 const rows=M.rows.map(row=>{
  const prim=ft.op(row.e.map(v=>Q*v.w-1),-1),rad=sp.radial(row.s).map(([i,f,df])=>[i/sp.d*d,f,df]),ind=rad.flatMap(([st])=>Array.from({length:d},(_,k)=>st+k));
  return {s:row.s,ind,grid:row.e.map((t,j)=>{
   const p=2*Math.PI*j/Q+prim[j]-prim[0],jet=t.base.map(y=>y.slice()),[u,v,ss,sq,qq]=jet,a=ang[j],feat=[];
   for(const [k,f,df,dd] of row.rad)for(let i=0;i<M.model.d-2;i++)for(let h=0;h<3;h++){const w=z[k+i];u[h]+=w*df*a[i][h];v[h]+=w*f*a[i][h+3];ss[h]+=w*dd*a[i][h];sq[h]+=w*df*a[i][h+3];qq[h]+=w*f*a[i][h+6];}
   const normal=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],area=dot(normal,normal);
   const physicalK=(dot(normal,ss)*dot(normal,qq)-dot(normal,sq)**2)/(area*area);
   for(let i=0;i<3;i++){u[i]-=t.ds*v[i];v[i]*=t.dq;}
   for(const [st,f,df] of rad)for(let m=1;m<=J;m++){const k=3*m,c=Math.cos(k*p),s=Math.sin(k*p);
    feat.push(f*c,df*c,-k*f*s,0,df*s,k*f*c);}
   return {weight:t.w,physicalK,I:[dot(u,u),dot(u,v),dot(v,v)],feat,p};
  })};});
 function evaluate(x,lin=false){
  const H=lin?Array.from({length:n},()=>new Float64Array(n)):null,b=lin?new Float64Array(n):null;
  let gauss=0,gaussRms=0,gat=null,loss=0,max=0,rms=0,minDet=Infinity,maxrad=0,maxang=0,at=null;
  for(const r of rows){const m=r.ind.length;for(const a of r.grid){
   let eta=0,vs=1,vp=0,qs=0,qp=1;
   for(let k=0;k<m;k+=2){const e=x[r.ind[k]],z=x[r.ind[k+1]],f=a.feat,h=3*k;
    eta+=e*f[h];vs+=e*f[h+1];vp+=e*f[h+2];qs+=z*f[h+4];qp+=z*f[h+5];maxang=Math.max(maxang,Math.abs(qp-1));}
   const v=r.s+eta;
   if(v<0||v>L||vs*qp-vp*qs<.25)return {max:Infinity,loss:Infinity,minDet:Math.min(minDet,vs*qp-vp*qs),rms:Infinity};
   minDet=Math.min(minDet,vs*qp-vp*qs);maxrad=Math.max(maxrad,Math.abs(eta));const [A,B,ap,bp,Kg]=metric(v),E=A*vs*vs+B*qs*qs,F=A*vs*vp+B*qs*qp,G=A*vp*vp+B*qp*qp,det=E*G-F*F;
   const [e,f,g]=a.I,mid=(e*G+g*E-2*f*F)/(2*det),disc=Math.sqrt(Math.max(0,mid*mid-(e*g-f*f)/det));
   const kres=a.physicalK*(e*g-f*f)/det-Kg;gaussRms+=a.weight*kres*kres/rows.length;if(Math.abs(kres)>gauss){gauss=Math.abs(kres);gat=[r.s,a.p,v,Kg,a.physicalK];}const err=Math.abs(mid-1)+disc;if(err>max){max=err;at=[r.s,a.p,v];}
   for(const lambda of [mid+disc,mid-disc]){const ds=lambda-1,weight=a.weight/rows.length,boost=(ds/o.target)**6;
    loss+=weight*(.15+.125*boost)*ds*ds;rms+=weight*ds*ds;
    if(!lin||m===0)continue;
    const aa=e-lambda*E,bb=f-lambda*F,cc=g-lambda*G;
    let l=Math.abs(aa)>Math.abs(cc)?bb:cc,h=Math.abs(aa)>Math.abs(cc)?-aa:-bb,nm=Math.hypot(l,h);
    if(nm<1e-13){l=lambda===mid+disc?1:0;h=1-l;nm=1;}l/=nm;h/=nm;
    const du=vs*l+vp*h,dv=qs*l+qp*h,fac=-lambda/(A*du*du+B*dv*dv),sl=A*ap*du*du+B*bp*dv*dv;
    const grad=new Float64Array(m);for(let k=0;k<m;k+=2){const x=3*k,y=a.feat;
     grad[k]=fac*(sl*y[x]+2*A*du*(l*y[x+1]+h*y[x+2]));grad[k+1]=fac*2*B*dv*(l*y[x+4]+h*y[x+5]);}
    const dg=weight*(.15+.5*boost),hw=weight*(.15+1.5*boost);
    for(let k=0;k<m;k++){const i=r.ind[k],row=H[i];b[i]-=dg*grad[k]*ds;for(let j=0;j<=k;j++)row[r.ind[j]]+=hw*grad[k]*grad[j];}
   }
  }}
  return {loss,max,rms:Math.sqrt(rms),gauss,gaussRms:Math.sqrt(gaussRms),gat,minDet,maxrad,maxang,at,H,b};
 }return {evaluate,anchor,n,bw:4*d-1,L,J,K};
}
function brief(a){const {H,b,...v}=a;return v;}
function solve(M,x,o){
 const aps=M.anchor,initial=brief(M.evaluate(x)),logs=[];let mu=.00012,z=x.slice();
 for(let i=0;i<o.iters;i++){const a=M.evaluate(z,true);let ok=false;
 for(let j=0;j<5&&!ok;j++){
  const invert=U.factor(a.H,M.bw,mu),u=invert(a.b),b=invert(aps),corr=(dot(aps,u)+dot(aps,z))/dot(aps,b);
  for(const t of [1,.5,.25,.125,.0625]){const tryz=z.map((v,k)=>v+t*(u[k]-corr*b[k])),v=M.evaluate(tryz);
   if(v.loss<a.loss*(1-1e-8)){z=tryz;logs.push({...brief(v),t,mu});mu=Math.max(.000001,mu*.7);ok=true;break;}}
  if(!ok)mu*=5;
 }if(!ok)break;}
 return {z,logs,initial,anchor:dot(aps,z)};
}
module.exports={prepare,solve};