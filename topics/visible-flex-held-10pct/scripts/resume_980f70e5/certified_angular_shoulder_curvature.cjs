'use strict';
// R286 on a common complete angular partition. The paid metric epsilon remains
// the original global numerator norm divided by its original global D_min.
const p=require('./certified_signed_polynomial.cjs');
const angular=require('./certified_signed_angular_boxes.cjs');
const {physicalResidualDerivativeUpper}=require('./posterior_signed_geometry.cjs');
const S=p.SCALE,max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
const up=p.productUp,div=p.quotientUp;
const down=(a,b)=>{if(a<0n||b<0n)throw Error('Nonnegative denominator factors required');return p.floor(a*b,S);};
const absRange=([a,b])=>max(p.abs(a),p.abs(b));
function minimumAbs(lo,hi){return lo<=0n&&hi>=0n?0n:min(p.abs(lo),p.abs(hi));}
function normDown(values){let n=p.normUp(values);if(n*n>values.reduce((s,a)=>s+a*a,0n))n--;return n;}
function cover(poly,boxes){
 if(poly.order===0){const r=p.range(poly);return Array.from({length:boxes},()=>r);}
 return angular.enclose(poly,{boxes,frequency:2}).ranges;
}
function originalConstants(z){
 const {r,rpp,M,N,Mx,Nx,J,Jx}=z,boxes=z.angular_boxes||64;
 if(!Number.isInteger(Math.log2(boxes))||boxes<4||boxes>4096)throw Error('Complete dyadic angular partition required');
 const rr=p.range(r),rmin=rr[0],rmax=rr[1];if(rmin<=0n)throw Error('Original true radius is not positive');
 const C=p.sub(p.mul(M,M),p.mul(r,rpp));
 const LuNumerator=p.sub(p.mul(p.mul(p.mul(p.integer(2),M),Mx),N),p.mul(C,Nx));
 const [nr,jr,cr,ur,mxr,nxr,jxr]=[N,J,C,LuNumerator,Mx,Nx,Jx].map(x=>cover(x,boxes));
 let L=0n,T=0n,eeu=0n,evu=0n,nmin=null,jmin=null;
 const local=[];
 for(let i=0;i<boxes;i++){
  const n=-nr[i][1],j=jr[i][0];if(n<=0n||j<=0n)throw Error('Original N or chart meets zero in angular box '+i);
  const value=div(absRange(cr[i]),n),Lu=div(absRange(ur[i]),down(j,down(n,n))),pu=div(absRange(mxr[i]),down(rmin,j));
  const t=p.normUp([Lu,pu]),args={Jmin:j,Jx:absRange(jxr[i]),Nmin:n,Nx:absRange(nxr[i]),frequency:z.frequency};
  L=max(L,value);T=max(T,t);eeu=max(eeu,physicalResidualDerivativeUpper({...args,epsilon:z.ee}));evu=max(evu,physicalResidualDerivativeUpper({...args,epsilon:z.ev}));
  nmin=nmin===null?n:min(nmin,n);jmin=jmin===null?j:min(jmin,j);local.push({nmin:n,jmin:j,L:value,T:t});
 }
 return {rmin,rmax,nmin,jmin,L,T,eeu,evu,angular_boxes:boxes,local};
}
function symmetricSpectralUpper(a,b,c){
 if([a,b,c].some(x=>typeof x!=='bigint'||x<0n))throw Error('Nonnegative symmetric entry bounds required');
 return (a+c+p.normUp([a-c,2n*b])+1n)/2n;
}
function curvatureUpper(z){
 const {r,rp,M,N,e,v,vx,A,B,Bu,constants}=z,{rmin,rmax,angular_boxes:boxes,local}=constants;
 if([A,B,Bu].some(x=>typeof x!=='bigint'||x<0n)||local.length!==boxes)throw Error('Invalid global posterior state');
 const [vr,sr,pr,mbox,rcbox,nbox,qxbox,sxbox]=[
  p.add(r,v[1]),v[2],v[0],p.sub(M,e[1]),p.add(rp,e[2]),
  p.add(N,p.mul(r,e[0])),vx[1],vx[2]].map(x=>cover(x,boxes));
 let principal=0n,lowest=null,K11=0n,K12=0n,K22=0n;
 for(let i=0;i<boxes;i++){
  const {jmin,L}=local[i],vlo=vr[i][0]-B,vhi=vr[i][1]+B,slo=sr[i][0]-B,shi=sr[i][1]+B;
  const Vmax=max(p.abs(vlo),p.abs(vhi)),Smax=max(p.abs(slo),p.abs(shi)),Pmax=absRange(pr[i])+B;
  const hmin=normDown([minimumAbs(vlo,vhi),minimumAbs(slo,shi)]);
  if(hmin<=0n)throw Error('Actual transverse tangent lacks a positive lower bound');
  const h2=down(hmin,hmin),h3=down(h2,hmin);if(h2<=0n||h3<=0n)throw Error('Actual tangent powers are not positive');
  const mb=absRange(mbox[i])+A,rc=absRange(rcbox[i])+A;
  const su=min(div(up(Vmax,mb)+up(Smax,rc),hmin),mb+div(up(Smax,rc),hmin));
  const nra=div(absRange(nbox[i])+up(rmax,A),rmin),Qu=div(absRange(qxbox[i]),jmin)+Bu,Su=div(absRange(sxbox[i]),jmin)+Bu;
  const k11=L,k12=div(su+up(Pmax,L),hmin);
  const k22=div(nra,hmin)+div(up(Pmax,su),h2)+div(up(Vmax,Su)+up(Smax,Qu),h3)+div(up(up(Pmax,Pmax),L),h2);
  principal=max(principal,symmetricSpectralUpper(k11,k12,k22));lowest=lowest===null?hmin:min(lowest,hmin);
  K11=max(K11,k11);K12=max(K12,k12);K22=max(K22,k22);
 }
 return {principal_curvature_upper:principal,k11:K11,k12:K12,k22:K22,hmin:lowest,angular_boxes:boxes};
}
module.exports={originalConstants,curvatureUpper,symmetricSpectralUpper};
