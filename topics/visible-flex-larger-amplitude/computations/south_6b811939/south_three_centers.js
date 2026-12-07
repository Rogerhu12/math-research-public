'use strict';
/** Sample three independent enclosing/support center problems after the actual two-disk pose. */
const {parameters,density,capMetric,fit,liftSpin}=require('./south_two_peak');
const {makeSpin}=require('../reverse_6b811939/r389_inner_m_disk');
const {auditCase}=require('./south_cap_probe');
const {denseCartesian}=require('./south_cap_dense');
function centerAudit(cap,ref,Q,N,thresholds=[.28,.29,.30,.31,.32,.3298]){
 const shift=auditCase(cap,ref,Math.min(Q,256),N).poleZ;
 const tx=thresholds.map(tau=>({tau,ball:[-Infinity,Infinity],inner:[-Infinity,Infinity],outer:[-Infinity,Infinity],ballPossible:true,innerPossible:true,outerPossible:true}));
 function bound(x,mid,Nz,threshold,interval,tag,b){
   if(Nz>1e-12)interval[1]=Math.min(interval[1],(mid-threshold)/Nz);
   else if(Nz< -1e-12)interval[0]=Math.max(interval[0],(mid-threshold)/Nz);
   else if(mid<=threshold)b[tag]=false;
 }
 function observe(s,q,F,n){
   const [x,y,z]=[F[0],F[1],shift-F[2]],nx=-n[0],ny=-n[1],nz=n[2],dot=x*nx+y*ny+z*nz;
   for(let b of tx){let {tau}=b,rad=25*tau*tau-x*x-y*y;
     if(rad<0)b.ballPossible=false;else{let a=Math.sqrt(rad);b.ball[0]=Math.max(b.ball[0],z-a);b.ball[1]=Math.min(b.ball[1],z+a);}
     bound(s,dot,nz,tau,b.inner,'innerPossible',b);
     bound(s,dot,nz,-tau,b.outer,'outerPossible',b);
   }
 }
 const world=denseCartesian(cap,Q,N,observe);
 for(let b of tx)for(let k of ['ball','inner','outer'])b[k+'Possible']&&=b[k][0]<b[k][1];
 return {Q,N,shift,actualC:world.actualC,actualG:world.actualGram,centerIntervals:tx};
}
if(require.main===module){let w=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8')),J=Number(process.argv[3]||15),nr=Number(process.argv[4]||27),metric=capMetric(w.R,w.p,w.K,{weights:density(parameters)}),cap=null,oldJ=0,oldN=0;
 for(let j=7;j<=J;j+=2){let k=j===J?nr:Math.min(nr,19+j-7),d=makeSpin(metric,j,k,'n'),y=cap?liftSpin(metric,makeSpin,cap,oldJ,oldN,j,k):null;cap=fit(d,Array.from({length:j},(_,i)=>w.n[i+1]||0),y);oldJ=j;oldN=k;}
 console.log(JSON.stringify(centerAudit(cap,w.frame,512,330)));
}
module.exports={centerAudit};
