import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {physicalPathPolarWiener} from './2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics.mjs';
import {selectedCurvatureHeads} from './2026-12-07-e68bc6c3-R570-verified-polar-meridian.mjs';
export function referencePolarDerivativePrices(){
 const {I,as,zero,one,two,abs,sub,add,mul,div,sq,upper}=pairedFieldPrimitives();
 return selectedCurvatureHeads().map(({tail,w,rho},side)=>{
  const n=side===1,qv=I(n?'.000000000000000007860':'.00000000000000009501'),dr=I('.000000025');
  const angularTransfer=div(qv,mul(I('.989153'),mul(I('2.09'),mul(w,rho))));
  const centerTransfer=div(mul(I('.003000411'),dr),I('2.09'));
  const trueTail=add(tail,add(angularTransfer,centerTransfer)),paid=n?'.00000000004':'.00000000063';
  if(trueTail[1]>I(paid)[0])throw Error('unpaid high harmonic tail');
  const cap=physicalPathPolarWiener(side,paid),slope=I(n?'.000000000000000000697820':'.000000000000000114487'),db=div(slope,sq(w));
  const cv=mul(I(11),mul(db,add(I('.23'),mul(I('.112'),I('224.02')))));
  const center=n?I('.000000217'):I('.0000000021');
  const raw=add(as(cap.trueDNRelativeToPrincipal),add(cv,center));
  function rt(a){function root(v){let x=1n<<BigInt(Math.ceil(v.toString(2).length/2));for(;;){const y=(x+v/x)>>1n;if(y>=x)return x;x=y;}}
   return [root(a[0]*(1n<<128n)),root(a[1]*(1n<<128n))+1n];}
  const u=rt(sub(one,sq(rho))),d0=I(n?'2.10326932':'2.10317549'),d=as(cap.completeNormalRelative),h=sub(one,d),h3=mul(h,sq(h)),
   g=div(mul(two,sub(one,u)),mul(d0,sq(d0))),gref=I(n?'.000004099098897':'.000035918233789'),
   rel=I('.000000038'),p0=div(mul(two,mul(I(n?'.634498':'.998'),sq(w))),mul(I('2.09'),h3)),
   mix=mul(I(n?'.143431':'.225622'),div(mul(as(cap.mixedBlock),p0),mul(I('2.826'),sub(one,as(cap.zeroBlock))))),
   meanError=add(abs(sub(g,gref)),add(mix,mul(g,add(rel,mul(add(one,rel),sub(div(one,h3),one)))))),
   converted=add(meanError,mul(I(11),mul(db,add(gref,meanError))));
  return {constantReference:-Number(gref[0])/2**128,constantError:upper(converted[1]),side:n?'north':'south',trialCurvatureTail:upper(tail[1]),trueCurvatureTail:upper(trueTail[1]),cap:cap.trueDNRelativeToPrincipal,conversion:upper(cv[1]),raw:upper(raw[1])};
 });
}
if(process.argv[1]?.endsWith('R570-reference-polar-derivative.mjs'))console.log(JSON.stringify(referencePolarDerivativePrices()));
