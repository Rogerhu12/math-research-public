'use strict';
/** Pole anisotropy and its true finite-dimensional n-chart derivatives.
 * At a regular D2 pole d=b_{-2}(0); the ambient normal used in the spin equations is fixed.
 */
function poleD(cap){return cap.coeff(0).reduce((s,c)=>s+(c[0]-c[2])/2,0);}
function solvePole(w,metric,J,nr,chart,makeSpin,fit){
 const disk=makeSpin(metric,J,nr,chart),a=Array.from({length:J},(_,i)=>(chart==='n'?w.n[i+1]:w.m[i])||0);
 let cap=fit(disk,a,null),rows=[];
 for(let k=0;k<20;k++){let d=poleD(cap),bd=cap.boundary(),h=.00002,at=a.slice();at[0]+=h;
   let b=disk.fit(at,cap.y),slope=(poleD(b)-d)/h;rows.push({d,first:a[0],slope,m:bd.mout,n:bd.n});if(Math.abs(d)<5e-11)return {cap,rows};
   let delta=Math.max(-.28,Math.min(.28,-d/slope)),ok=false;for(let sc of [1,.5,.2,.08,.03]){let z=a.slice();z[0]+=sc*delta;try{let c=disk.fit(z,cap.y);if(Math.abs(poleD(c))<Math.abs(d)){cap=c;a[0]=z[0];ok=true;break;}}catch(e){}}
   if(!ok)throw Error('pole row stalled at '+d);
 }throw Error('pole row iteration limit');
}
module.exports={poleD,solvePole};