'use strict';
const {FFT}=require('./r389_receiver_core');
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
const {Gram}=require('./c3_local_gram');
function model(A,o={}){
 const fft=new FFT(o.Q||128),cg=o.cw||16,wG=o.gw||1,shoot=require('./c3_ray_price').shoot;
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
    const w=.035,ex=Math.max(0,g-(o.goal||.07)),hyp=Math.hypot(e[j]/2,m[j]),ge=.5*Math.sign(e[j])+(hyp>1e-16?e[j]/(4*hyp):0),gm=hyp>1e-16?m[j]/hyp:0;
    loss+=wG*(w*nr+20*ex*ex);area+=nr;
    if(lin)for(const a of columns){
     const ie=a.idx,de=a.de[j],dm=a.dm[j];
     const dg=ge*de+gm*dm;b[ie]-=wG*(w*(de*e[j]+2*dm*m[j])+20*ex*dg);
     for(const c of columns)H[ie][c.idx]+=wG*(w*(de*c.de[j]+2*dm*c.dm[j])+(ex>0?20*dg*(ge*c.de[j]+gm*c.dm[j]):0));
    }
   }
  }
  let ls=0;if(o.rayWeight){const sig=shoot(A,z,{rays:o.rays||24,steps:o.raySteps||110}),qv=sig.values,NN=qv.length;
  const mean=arr=>arr.reduce((s,v,i)=>s+(i===0||i===NN-1?.5:1)*v,0)/(NN-1),bar=mean(qv.map(y=>y.L)),db=Array.from({length:z.length},(_,i)=>mean(qv.map(y=>y.d[i])));let rw=o.rayWeight;
  for(let k=0;k<NN;k++){const y=qv[k],r=2*(y.L/bar-1),p=(k===0||k===NN-1?.5:1)/(NN-1)*rw;
    const J=y.d.map((v,i)=>2*(v-y.L/bar*db[i])/bar);ls+=p*r*r;
    if(lin)for(let i=0;i<J.length;i++){b[i]-=A.count*p*r*J[i];for(let j=0;j<J.length;j++)H[i][j]+=A.count*p*J[i]*J[j];}
  }
  cv.wave=sig.range;cv.waveMean=bar;cv.slope=sig.slope;}cv.loss=cg*cv.loss+loss/A.count+ls;cv.gram=worst;cv.gramAt=at;cv.rms=Math.sqrt(area/A.count);return cv;
 };
}

function fit(base,x,read,o){
 const A=base.prep(x,read,o),ev=model(A,o),markS=1.092,
 row=A.rows.reduce((a,b)=>Math.abs(a.s-markS)<Math.abs(b.s-markS)?a:b);
 const xa=row.base[0][0],xb=row.base[Math.round(row.base.length/2)][0],dr=xa[0]+xb[0],dz=xa[2]-xb[2],dd=Math.hypot(dr,dz);
 const anchor=Array(A.nctrl).fill(0);for(const k of row.part)for(let m=1;m<A.J;m+=2)anchor[k[0]*A.J+m]=2*k[1]*(k[4]*dr+k[5]*dz)/dd;
 const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
 let z=o.start?o.start.slice():Array(A.nctrl).fill(0),logs=[],damp=.08;
 const aa=dot(anchor,anchor),k0=dot(z,anchor)/aa;z=z.map((w,i)=>w-k0*anchor[i]);
 for(let it=0;it<o.iters;it++){
  const a=ev(z,true);let got=false,H=a.H.map(r=>Array.from(r)),b=Array.from(a.b);
  for(let k=0;k<5&&!got;k++){
   const mm=()=>H.map((row,i)=>row.map((v,j)=>v+(i===j?damp*(.2+v):0)));
   let dz=base.solve(mm(),b.slice()),n=base.solve(mm(),anchor.slice()),cf=dot(anchor,dz)/dot(anchor,n);dz=dz.map((v,i)=>v-cf*n[i]);
   for(const f of [1,.5,.25,.125,.0625]){
    const zz=z.map((w,i)=>w+f*dz[i]);if(Math.max(...zz.map(Math.abs))>(o.rayWeight?6:3))continue;
    const w=ev(zz);if(w.loss<a.loss*(1-1e-8)&&w.maxdisp<(o.rayWeight?.055:.028)&&(!o.rayWeight||w.C<2.031)){got=true;z=zz;delete w.H;delete w.b;logs.push(w);damp=Math.max(.0002,damp*.7);break;}
   }if(!got)damp*=5;
  }if(!got)break;
 }return {z,dirs:A.dirs,markS:row.s,baseMark:dd,anchorError:dot(anchor,z),logs};
}
module.exports={Gram,model,fit};