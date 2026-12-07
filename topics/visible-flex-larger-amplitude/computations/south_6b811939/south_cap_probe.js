'use strict';
/** Replay a single overhanging south-cap solve on the actual north rim supplied by a separate producer.
 * The geometry word contains R,p,K, m (south-outward sine data), n (cosine data including its mean)
 * and frame[0..L][12] at uniform q in [0,pi/2], ordered north X,U,T,N. */
const {FFT,capMetric,solveLinear}=require('../reverse_6b811939/r389_receiver_core');
const {makeSpin,rayWorld}=require('../reverse_6b811939/r389_inner_m_disk');

function continueDisk(metric,J,nr,chart,d,old) {
 const disk=makeSpin(metric,J,nr,chart);
 if(old)try{return disk.fit(d,old)}catch(error){}
 let u=0,h=.15,cap;
 while(u<1) {
   const v=Math.min(1,u+h);
   try {cap=disk.fit(d.map(z=>v*z),cap&&cap.y);u=v;h=Math.min(.35,1.4*h);}
   catch(error){h*=.5;if(h<.00012)throw error;}
 }
 return cap;
}
function solveCase(w,logw,J=7,nr=15,chart='m',guesses=null) {
 const weights=logw.map(Math.exp),metric=capMetric(w.R,w.p,w.K,{weights});
 const m=Array.from({length:J},(_,i)=>w.m[i]||0),n=Array.from({length:J},(_,i)=>w.n[i+1]||0);
 let cap;
 if(chart==='n'||chart==='m')cap=continueDisk(metric,J,nr,chart,chart==='n'?n:m,guesses);
 else {
   const t=Number(chart);if(!(t>=0))throw new Error('positive Robin weight required');
   let d=m.slice(),y=guesses;
   for(let it=0;it<16;it++) {
     cap=continueDisk(metric,J,nr,'m',d,y);let b=cap.boundary(),r=d.map((u,j)=>u-m[j]+t*(b.n[j+1]-n[j])),mx=Math.max(...r.map(Math.abs));
     if(mx<5e-10)break;if(it===15)throw Error('Robin iteration incomplete');
     const cols=cap.response(),jac=d.map((_,j)=>cols.map((v,k)=>t*v.n[j+1]+(j===k?1:0))),delta=solveLinear(jac,r.map(v=>-v));let accepted=false;
     for(let h of [1,.5,.25,.125,.0625,.03125]){let a=d.map((v,j)=>v+h*delta[j]);try{let c=makeSpin(metric,J,nr,'m').fit(a,cap.y),bc=c.boundary(),rp=a.map((v,j)=>v-m[j]+t*(bc.n[j+1]-n[j]));if(Math.max(...rp.map(Math.abs))<mx){d=a;y=c.y;accepted=true;break;}}catch(error){}}
     if(!accepted)throw Error('Robin step failed');
   }
 }
 return cap;
}

function auditCase(cap,ref,Q=128,steps=144){
 if(!Number.isInteger(Q)||Q<4||(Q&(Q-1)))throw Error('physical angle count must be a power of two');
 const W=rayWorld(cap,Q,steps),fft=new FFT(Q),M=ref.length,sep=Q/(4*(M-1));
 if(!Number.isInteger(sep))throw Error('northern sample registration');
 const heights=ref.map((x,j)=>x[2]+W.rim[j*sep][2]),z=heights.reduce((a,x,j)=>a+(j===0||j===M-1?.5:1)*x,0)/(M-1);
 let pose=[0,0,0,0],low=z,high=z,twiceHorizontal=0,C=0,metricError=0,pole=cap.coeff(0);
 const budgets=[.27,.28,.29,.30,.31,.32,.33].map(t=>({tau:t,radLo:z-5*t,radHi:z+5*t,supportLo:-1e9,supportHi:z-t,possible:true}));
 // The polar point has an exact orthonormal q=0 regular tangent frame.
 let ell=pole.reduce((s,v)=>s+v[0],0),nn=pole.reduce((s,v)=>s+v[2],0);C=Math.max(Math.abs(ell),Math.abs(nn));
 for(let j=0;j<M;j++){let c=W.rim[j*sep],n=ref[j];for(let k=0;k<4;k++){
   const delta=[0,1,2].map(i=>(i===2?-1:1)*(k===1?-1:1)*c[3*k+i]+(i===2&&k===0?z:0)-n[3*k+i]);
   pose[k]=Math.max(pose[k],Math.hypot(...delta));
 }}
 const indices=[];for(let i=1;i<=steps;i++)if(i%Math.max(1,Math.floor(steps/18))===0||i===steps)indices.push(i);
 for(let h=0;h<indices.length;h++){
   const x=indices[h]/steps,r=x*cap.metric(x),ring=W.rings[h],co=cap.coeff(x);
   const dq=[0,1,2].map(j=>fft.op(Float64Array.from(ring,g=>g[j]),1)),ddq=dq.map(g=>fft.op(g,1)),du=[0,1,2].map(j=>fft.op(Float64Array.from(ring,g=>g[j+3]),1));
   for(let i=0;i<Q;i++){
     const row=ring[i],u=row.slice(3,6),v=dq.map(a=>a[i]/r),N=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],area=Math.hypot(...N),q=2*Math.PI*i/Q;
     const l=co.reduce((s,b,k)=>s+b[0]*Math.cos(2*k*q),0);let E=0,F=0,G=0,A=0,B=0,D=0;
     for(let j=0;j<3;j++){E+=u[j]*u[j];F+=u[j]*v[j];G+=v[j]*v[j];A+=N[j]*row[9+j]*l/area;B+=N[j]*du[j][i]/(r*area);D+=N[j]*ddq[j][i]/(r*r*area);}
     let det=E*G-F*F,H=(G*A-2*F*B+E*D)/(2*det),K=(A*D-B*B)/det;
     C=Math.max(C,Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)));metricError=Math.max(metricError,Math.abs((E+G)/2-1)+Math.hypot((E-G)/2,F));
     const gx=row[0],gy=row[1],gz=z-row[2],nx=-N[0]/area,ny=-N[1]/area,nz=N[2]/area,ndot=gx*nx+gy*ny+gz*nz;
     for(let v of budgets){let dr=25*v.tau*v.tau-gx*gx-gy*gy;if(dr<0){v.possible=false;continue;}let h=Math.sqrt(dr);v.radLo=Math.max(v.radLo,gz-h);v.radHi=Math.min(v.radHi,gz+h);
       if(nz>1e-10)v.supportHi=Math.min(v.supportHi,(ndot-v.tau)/nz);else if(nz< -1e-10)v.supportLo=Math.max(v.supportLo,(ndot-v.tau)/nz);else if(ndot<v.tau)v.possible=false;
     }
     low=Math.min(low,z-row[2]);high=Math.max(high,z-row[2]);twiceHorizontal=Math.max(twiceHorizontal,2*Math.hypot(row[0],row[1]));
   }
 }
 for(let b of budgets){b.zlo=Math.max(b.radLo,b.supportLo);b.zhi=Math.min(b.radHi,b.supportHi);b.possible=b.possible&&b.zlo<b.zhi&&C*b.tau<1;}
 return {southSampleCenterFeasibility:budgets,singlePose:pose,poleZ:z,minZ:low,maxZ:high,twiceHorizontal,actualCurvature:C,actualGram:metricError,gaussGaussCodazziField:W.max.gauss,fieldCurvature:W.max.formC??W.max.C,frame:W.max.frame};
}
if(require.main===module) {
 const fs=require('fs'),w=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),opts=JSON.parse(process.argv[3]||'{}'),J=opts.J||7,nr=opts.nr||15,weights=opts.weights||Array(7).fill(1),data=opts.chart||'m';
 let c=solveCase(w,weights.map(Math.log),J,nr,data),b=c.boundary(),summary={J,nr,chart:data,weights,output:b,retainedSolverDefect:c.defect,audit:auditCase(c,w.frame,opts.Q||128,opts.steps||144)};
 if(opts.jac)summary.boundaryResponse=c.response();console.log(JSON.stringify(summary));
}
module.exports={solveCase,auditCase};