/* Fixed C1 physical-Fourier trial for the true Green posterior.
 * Its nodal values and computed nodal slopes are frozen dyadics. The cubic
 * Hermite formula is then interpreted with exact interval arithmetic.
 */
import {I,Z,add,sub,mul,div,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const EPS=2**-50,TINY=1e-300,up=x=>x+EPS*Math.abs(x)+TINY;
export function makeFrozenCubicGreenTrial(harmonic){
 const time=harmonic.time,H=harmonic.H,e=harmonic.degree+1,N=time.length-1,
  slopes=Array.from({length:N},(_,i)=>Float64Array.from({length:e},(_,j)=>(H[i+1][j]-H[i][j])/(time[i+1]-time[i]))),
  D=Array.from({length:N+1},(_,i)=>Float64Array.from({length:e},(_,j)=>{
   if(i===0||i===N)return j?0:1;
   const hm=time[i]-time[i-1],hp=time[i+1]-time[i];
   return(hp*slopes[i-1][j]+hm*slopes[i][j])/(hp+hm);
  }));
 if(time[0]!==0||H[0].some(x=>x!==0)||H[N].slice(1).some(x=>x!==0))throw Error('trial must have constant traces at both cuts');
 const polys=Array.from({length:N},(_,i)=>{
  const h=sub(I(time[i+1]),I(time[i]));
  return Array.from({length:e},(_,j)=>{
   const v0=I(H[i][j]),v1=I(H[i+1][j]),d0=mul(h,I(D[i][j])),d1=mul(h,I(D[i+1][j]));
   return[v0,d0,sub(scale(sub(v1,v0),3),add(scale(d0,2),d1)),add(scale(sub(v0,v1),2),add(d0,d1))];
  });
 });
 function locate(t){let lo=0,hi=N;while(hi-lo>1){const m=(lo+hi)>>1;if(time[m]<=t)lo=m;else hi=m;}return lo;}
 function compose(p,a,b){let out=[Z];for(let j=p.length-1;j>=0;j--){const q=Array.from({length:out.length+1},()=>Z);for(let k=0;k<out.length;k++){q[k]=add(q[k],mul(a,out[k]));q[k+1]=add(q[k+1],mul(b,out[k]));}q[0]=add(q[0],p[j]);out=q;}return out;}
 function atCell(l,r){
  const i=locate(l);if(r>time[i+1])throw Error('Green cubic knot not in common clock');
  const h=sub(I(time[i+1]),I(time[i])),m=scale(add(I(l),I(r)),1,2),half=scale(sub(I(r),I(l)),1,2),
   a=div(sub(m,I(time[i])),h),b=div(half,h),values=[],radials=[],angulars=[],mixed=[],angular2=[];
  for(let j=0;j<e;j++){
   const p=polys[i][j],v=compose(p,a,b),d=compose(p.slice(1).map((x,k)=>div(scale(x,k+1),h)),a,b);
   values.push(v.map(toFloat));radials.push(d.map(toFloat));
   angulars.push(v.map(x=>toFloat(scale(x,-3*j))));
   mixed.push(d.map(x=>toFloat(scale(x,-3*j))));
   angular2.push(v.map(x=>toFloat(scale(x,-9*j*j))));
  }
  return{values,radials,angulars,mixed,angular2,interval:i};
 }
 return{degree:e-1,times:time,atCell,terminalMean:H[N][0],
  definition:'exact piecewise cubic Hermite through frozen FE values with frozen weighted secant slopes; endpoint radial slopes 1 and all nonmean slopes 0'};
}
export function physicalFourierBasis(basis,degree=24){
 const C=[],S=[],ce=new Float64Array(degree+1),se=new Float64Array(degree+1),N=basis.size;
 for(let j=0;j<=degree;j++){
  const c=new Float64Array(N),s=new Float64Array(N);
  for(let k=0;k<N;k++){const p=j*k%N;c[k]=basis.wr[p];s[k]=-basis.wi[p];ce[j]=Math.max(ce[j],basis.we[p]);se[j]=Math.max(se[j],basis.we[p]);}
  C.push(c);S.push(s);
 }
 return{C,S,ce,se,size:N,degree};
}
export function sampleAngularTimeModel(model,basis,order=6){
 const N=basis.size,out=Array.from({length:order+1},()=>new Float64Array(N)),degree=model.degree,
  B=model.parity?basis.S:basis.C,be=model.parity?basis.se:basis.ce;
 let error=0;
 for(let j=0;j<=degree;j++){
  error=up(error+(model.error[j]||0));
  for(let k=order+1;k<model.l.length;k++)error=up(error+Math.max(Math.abs(model.l[k][j]||0),Math.abs(model.h[k][j]||0)));
 }
 for(let k=0;k<=order;k++){
  let rowAbs=0,rowError=0,used=0;
  for(let j=0;j<=degree;j++){
   const l=model.l[k]?.[j]||0,h=model.h[k]?.[j]||0,c=(l+h)/2,
    rad=up(Math.max(c-l,h-c));rowError=up(rowError+rad);
   if(!c)continue;
   rowAbs=up(rowAbs+Math.abs(c));rowError=up(rowError+up(Math.abs(c)*be[j]));
   if(Math.abs(c)<1e-26){rowError=up(rowError+Math.abs(c));continue;}
   const row=B[j];if(!row)throw Error('angular basis too short');
   for(let x=0;x<N;x++)out[k][x]+=c*row[x];used++;
  }
  rowError=up(rowError+up((2*used+8)*EPS*rowAbs));error=up(error+rowError);
 }
 return{powers:out,error};
}
export function intervalRowsToAngular(rows,parity,order=6){
 const degree=rows.length-1,l=Array.from({length:order+1},()=>new Float64Array(degree+1)),h=l.map(()=>new Float64Array(degree+1)),error=new Float64Array(degree+1);
 for(let j=0;j<=degree;j++)for(let k=0;k<rows[j].length;k++){
  if(k<=order){l[k][j]=rows[j][k][0];h[k][j]=rows[j][k][1];}
  else error[j]=up(error[j]+Math.max(Math.abs(rows[j][k][0]),Math.abs(rows[j][k][1])));
 }
 return{degree,parity,l,h,error};
}
