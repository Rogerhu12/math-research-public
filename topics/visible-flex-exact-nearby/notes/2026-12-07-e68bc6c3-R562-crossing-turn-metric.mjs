import {I,Z,U,ONE,add,sub,div,mul,neg,hull,abs,scale,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {physicalSlopeCurvature} from './2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
export function crossMetric(data){
 const gamma=4.061398403453756e-6,lambda=6.581255954053919e-7,fees=I('.000000000444'),width=I('.000008');
 const eta=[gamma-4.45e-10,gamma+4.45e-10];
 if(sub(I(gamma),I(eta[0]))[0]<fees[1]||sub(I(eta[1]),I(gamma))[0]<fees[1])throw Error('amplitude endpoints');
 const north=I('6.230920331077978'),L=I(1/2048),s=add(neg(scale(L,7,8)),I('-1e-12')),r=add(scale(L,25,8),add(scale(L,1,64),I('1e-12'))),N=256;
 const make=e=>directedR487Metric(data,{eta:e,lambda,order:3});
 let kAtCenter=null,kp=null,kInterior=null,atLeft=null,atRight=null;
 for(const e of eta){const m=make(e),root=sub(north,m.southJoin);
  const box=m.evaluate(root,U,root);if(box.kError[1])throw Error('flat error at physical center');
  kAtCenter=kAtCenter?hull(kAtCenter,box.k[0]):box.k[0];
  for(let j=0;j<N;j++){
   const a=add(root,add(s,scale(sub(r,s),j,N))),b=add(root,add(s,scale(sub(r,s),j+1,N)));
   const t=[a[0],b[1]],v=m.evaluate(t,U,t);
   const value=add(v.k[0],[-v.kError[1],v.kError[1]]);
   if(t[0]<=add(root,scale(L,1,8))[1]){if(v.kError[1])throw Error('flat first plateau');kp=kp?hull(kp,v.k[1]):v.k[1];}
   else if(value[0]<=width[1])throw Error('right compensator could change curvature sign');
   kInterior=kInterior?hull(kInterior,value):value;
  }
  for(const side of [-1,1]){
   const t=add(root,side<0?add(neg(scale(L,7,8)),scale(L,1,64)):scale(L,1,8)),v=m.evaluate(t,U,t);
   if(v.kError[1])throw Error('flat edge fee required');
   if(side<0)atLeft=atLeft?hull(atLeft,v.k[0]):v.k[0];else atRight=atRight?hull(atRight,v.k[0]):v.k[0];
  }
 }
 if(kp[0]<=I('2.20')[1]||kp[1]>=I('2.50')[0]||atLeft[1]>=-width[1]||atRight[0]<=width[1])throw Error('new turning graph');
 const shift=div(add(width,[0n,abs(kAtCenter)]),[kp[0],kp[0]]);
 if(shift[1]>=I('.00000370')[0])throw Error('new root has left its plateau');
 const length=sub(sub(scale(L,7,8),scale(L,1,64)),shift),head=sqrt(div(length,[kp[1],kp[1]]));
 const lib=pairedFieldPrimitives(),slope=physicalSlopeCurvature(data,gamma,lambda),lo=lib.as(6.23049308498321)[0],hi=lib.as(6.23245383937978)[1];
 let c1=0n,c2=0n;for(let j=0n;j<1024n;j++){const tt=[lo+(hi-lo)*j/1024n,lo+lib.cd((hi-lo)*(j+1n),1024n)],v=slope.at(lib.sub(tt,slope.southJoin));c1=lib.max(c1,lib.absTop(v.c));c2=lib.max(c2,lib.absTop(v.dc));}
 if(c1>lib.I(2)[0]||c2>lib.I(32)[0])throw Error('true amplitude derivatives');
 return {amplitudeSupport:[lib.upper(c1),lib.upper(c2)],eta,xiRadius:'8e-6',shellWidth:'1/2048',smoothingFraction:'1/64',pieces:N,
  centerK:toFloat(kAtCenter),kPrime:toFloat(kp),oldCurvatureRange:toFloat(kInterior),leftTransitionTop:toFloat(atLeft),
  firstPositiveEnd:toFloat(atRight),movingNorthDistance:toFloat(shift),singularOneLegLower:toFloat(head)[0]};
}
