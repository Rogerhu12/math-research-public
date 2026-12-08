'use strict';
const {FFT}=require('./r389_receiver_core');
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
function Gram(ar,ft,linear){
 const Q=ar.length,mean=f=>ar.reduce((s,v,i)=>s+f(v,i)/Q,0);
 for (const a of ar){
  const [u,v,uu,sq]=a.jets, speed=Math.sqrt(dot(v,v));
  a.speed=speed;a.speedS=dot(sq,v)/speed;a.c=dot(u,v)/speed;
  a.A=dot(u,u)-a.c*a.c;
 }
 const R=mean(t=>t.speed),Rs=mean(t=>t.speedS),aa=mean(t=>t.A*t.speed)/R,U=ft.op(ar.map(t=>t.speedS-t.speed*Rs/R),-1),sqA=Math.sqrt(aa);
 const m=ar.map((t,i)=>(t.c-U[i]+U[0])/sqA),e=ar.map((t,i)=>t.A/aa-1+m[i]*m[i]);
 const out={m,e,columns:[]};if(!linear)return out;
 for(let h=0;h<ar[0].spt.length;h++){
  const idx=ar[0].spt[h][0],a=ar.map((t,i)=>{
    const [du,dv,,dsq]=t.spt[h][1],[u,v,,sq]=t.jets;
    const ds=dot(v,dv)/t.speed,dsS=(dot(v,dsq)+dot(dv,sq)-t.speedS*ds)/t.speed;
    const dc=(dot(du,v)+dot(u,dv)-t.c*ds)/t.speed;
    return {ds,dsS,dc,dA:2*(dot(u,du)-t.c*dc)};
  });
  const dR=mean((t,i)=>a[i].ds),dRs=mean((t,i)=>a[i].dsS),daa=mean((t,i)=>t.speed*a[i].dA+(t.A-aa)*a[i].ds)/R;
  const dU=ft.op(ar.map((t,i)=>a[i].dsS-a[i].ds*Rs/R-t.speed*(dRs-Rs*dR/R)/R),-1);
  const dm=ar.map((t,i)=>(a[i].dc-dU[i]+dU[0])/sqA-m[i]*daa/(2*aa)),de=ar.map((t,i)=>a[i].dA/aa-t.A*daa/(aa*aa)+2*m[i]*dm[i]);
  out.columns.push({idx,dm,de});
 }return out;
}
function model(A,o={}){
 const fft=new FFT(o.Q||128),cg=o.cw||16,wG=o.gw||1;
 return (z,lin=false)=>{
  const cv=A.field(z,lin),b=cv.b,H=cv.H;
  if(lin)for(let i=0;i<z.length;i++){b[i]*=cg;for(let j=0;j<z.length;j++)H[i][j]*=cg;}
  let loss=0,worst=0,at=null,area=0;
  for(const r of A.rows){const ar=[];
   for(let j=0;j<fft.n;j++){
    const jets=r.U[j].map(a=>a.slice()),spt=[];
    for(const k of r.part)for(let m=0;m<A.J;m++){
     const idx=k[0]*A.J+m,dir=A.direction(k,j,m),v=z[idx];
     for(let l of [0,1,3])for(let d=0;d<3;d++)jets[l][d]+=v*dir[l][d];
     if(lin)spt.push([idx,dir]);
    }ar.push({jets,spt});
   }
   const G=Gram(ar,fft,lin),{m,e,columns}=G;
   for(let j=0;j<fft.n;j++){
    const g=Math.abs(e[j])/2+Math.hypot(e[j]/2,m[j]),nr=e[j]*e[j]+2*m[j]*m[j];
    if(g>worst){worst=g;at=[r.s,j,fft.n];}
    const w=1+160*nr;loss+=wG*(nr+80*nr*nr);area+=nr;
    if(lin)for(const a of columns){
     const ie=a.idx,de=a.de[j],dm=a.dm[j];
     b[ie]-=wG*w*(de*e[j]+2*dm*m[j]);
     for(const c of columns)H[ie][c.idx]+=wG*w*(de*c.de[j]+2*dm*c.dm[j]);
    }
   }
  }
  cv.loss=cg*cv.loss+loss/A.count;cv.gram=worst;cv.gramAt=at;cv.rms=Math.sqrt(area/A.count);return cv;
 };
}
function fit(base,x,read,o){
 const A=base.prep(x,read,o),ev=model(A,o);let z=o.start.slice(),logs=[],damp=.07;
 for(let it=0;it<o.iters;it++){const a=ev(z,true);let got=false,H=a.H.map(r=>Array.from(r)),b=Array.from(a.b);
  for(let k=0;k<5&&!got;k++){let dz=base.solve(H.map((row,i)=>row.map((v,j)=>v+(i===j?damp*(1+v):0))),b.slice());
   for(const f of [1,.5,.25,.125]){const zz=z.map((w,i)=>Math.max(-1.8,Math.min(1.8,w+f*dz[i]))),w=ev(zz);
    if(w.loss<a.loss*(1-1e-8)&&w.C<Math.max(a.C+.005,2.015)&&w.maxdisp<.018){got=true;z=zz;delete w.H;delete w.b;logs.push(w);damp=Math.max(.001,damp*.73);break;}
   }if(!got)damp*=3;
  }if(!got)break;
 }return {z,dirs:A.dirs,logs};
}
module.exports={Gram,model,fit};