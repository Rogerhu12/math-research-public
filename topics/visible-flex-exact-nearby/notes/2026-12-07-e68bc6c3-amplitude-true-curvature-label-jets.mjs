import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {densityClockPrices} from './2026-12-07-e68bc6c3-amplitude-negative-band-density-transfer.mjs';
const {I,U,Z,add,sub,mul,div,scale,sq,sqrt,neg,fromFloat:F,toFloat,min,max}=A;
const abs=x=>x[1]>-x[0]?x[1]:-x[0],asTop=x=>[x[1],x[1]],fl=a=>a.map(x=>toFloat(x)[1]);
function arctable(N){
 if(N<16||(N&(N-1)))throw Error('power of two angular grid required');
 let C=Z,S=U;
 for(let j=4;j<N;j*=2){C=sqrt(scale(add(U,C),1,2));S=div(S,scale(C,2));}
 const cs=[],ss=[];let a=U,b=Z;
 for(let j=0;j<N/4;j++){
  for(const [k,x,y] of [[0,a,b],[1,neg(b),a],[2,neg(a),neg(b)],[3,b,neg(a)]]){
   cs[j+k*(N/4)]=x;ss[j+k*(N/4)]=y;
  }
  [a,b]=[sub(mul(a,C),mul(b,S)),add(mul(a,S),mul(b,C))];
 }
 return [cs,ss];
}
function fullFiniteJets(phase,N){
 const [co,si]=arctable(N),a=phase.physicalOutputLabel.map(x=>scale(F(x),3)),n=a.length,
   lips=[0,1,2].map(k=>a.reduce((s,v,j)=>add(s,scale([abs(v),abs(v)],(j+1)**(k+2))),Z)),
   rad=div(I('3.141592653589794'),I(N)),ranges=[null,null,null];
 for(let i=0;i<=N/2;i++){
  let vals=[U,Z,Z];
  for(let j=1;j<=n;j++){
   const q=(i*j)%N,c=a[j-1];vals[0]=add(vals[0],mul(scale(c,j),co[q]));
   vals[1]=sub(vals[1],mul(scale(c,j*j),si[q]));
   vals[2]=sub(vals[2],mul(scale(c,j*j*j),co[q]));
  }
  for(let k=0;k<3;k++){
   const e=mul(asTop(lips[k]),rad)[1],w=[vals[k][0]-e,vals[k][1]+e];
   ranges[k]=ranges[k]?[min(ranges[k][0],w[0]),max(ranges[k][1],w[1])]:w;
  }
 }
 return {slope:ranges[0],jets:[asTop(ranges[0]),[abs(ranges[1]),abs(ranges[1])],[abs(ranges[2]),abs(ranges[2])]]};
}
function compose(a,b){
 return [mul(a[0],b[0]),add(mul(a[1],sq(b[0])),mul(a[0],b[1])),
 add(mul(a[2],mul(sq(b[0]),b[0])),add(scale(mul(a[1],mul(b[0],b[1])),3),mul(a[0],b[2])))];
}
export function physicalCurvatureLabelPrices(wide,extended,N=2048){
 if(!wide.complete||!extended?.analyticLabels?.admissible)throw Error('the verified conjugacy is required');
 const t=densityClockPrices(),K=extended.analyticLabels.best,V=fullFiniteJets(wide.phase,N),
  real=[K.output.realFirstDerivativeUpper,K.output.realSecondDerivative,K.output.realThirdDerivative].map(F),HN=compose(real,V.jets),mn=mul(F(K.outputDerivativeLower),V.slope)[0],
  s=t.southCurvatureParameterToNorthX,n=t.northToNorthCurvatureParameter,g=t.southXToSouthCurvatureParameter,
  prop=(v,l,t0)=>{if(l<=0n)throw Error('orientation was lost');const inv=div(U,[l,l]),i2=sq(inv),i3=mul(i2,inv),i4=sq(i2),i5=mul(i4,inv),invjet=[inv,mul(v[1],i3),add(scale(mul(sq(v[1]),i5),3),mul(v[2],i4))];
   return {minFirst:toFloat([l,l])[0],upper:fl(v),coordinate:t0,physicalUpper:fl([v[0],scale(v[1],3),scale(v[2],9)]),physicalMinFirst:toFloat([l,l])[0],inverseMinFirst:toFloat(div(U,v[0]))[0],inverseUpper:fl(invjet),inversePhysicalUpper:fl([invjet[0],scale(invjet[1],3),scale(invjet[2],9)])};},
  m=(x,y)=>mul([x,x],F(y))[0],
  sx=compose(HN,[s.x1[1],s.x2Abs,s.x3Abs].map(F)),nx=compose(HN,[n.x1[1],n.x2Abs,n.x3Abs].map(F)),smin=m(mn,s.x1[0]),
  SM=compose(sx,[g.phi1[1],g.phi2Abs,g.phi3Abs].map(F));
 return {state:wide.stateSha256,clock:wide.timesSha256,cost:'outward Q160, entire real torus, normalized x=3theta',finitePhysicalOutputSlope:toFloat(V.slope),finiteOutputDerivatives:fl(V.jets),
  northMaterial:prop(HN,mn,'x_N'),southMaterial:prop(SM,m(mn,t.originalMaterialFootDerivative[0]),'x_S'),
  northCurvature:prop(nx,m(mn,n.x1[0]),'phi_N'),southCurvature:prop(sx,smin,'phi_S')};
}
