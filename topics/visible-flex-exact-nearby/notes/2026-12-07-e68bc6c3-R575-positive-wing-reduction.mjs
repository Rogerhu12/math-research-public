import {readFileSync} from 'node:fs';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {adaptiveMaterialMesh} from './2026-12-07-e68bc6c3-R575-intermediate-meridional-mesh.mjs';
function positiveWingReduction(middle,covered,mesh){
 const lower=x=>toFloat(x)[0],upper=x=>toFloat(x)[1],mn=(a,b)=>a[0]<b[0]?a:b;
 const subK=I('.0000035'),wmax2=I('2.973'),wmax=I('4.43'),wmin=I('.629');
 const loSouth=div(sub(I(covered[0].referenceIntrinsicKTimesRadiusSquaredLower),subK),wmax2);
 const loNorth=div(sub(I(covered[1].referenceIntrinsicKTimesRadiusSquaredLower),subK),wmax2);
 const determinant=mn(I('.0147'),mn(mul(I('.644'),loSouth),mul(I('1.12'),loNorth)));
 const trace=div(add(I('16.2'),div(I('.028181'),I('.049'))),mul(wmin,sqrt(wmin)));
 const principal=div(determinant,mul(mul(sq(wmax),wmax),trace));
 const z=I('3.043'),f=I('.23261'),poi=div(I('11.474'),I('3.14'));
 const mulNorm=add(sq(poi),sq(add(U,mul(z,poi))));
 const wing=div(mul(sq(f),principal),mulNorm);
 if(wing[0]<=0n)throw Error('positive wing margin');
 const points=[0,...middle.groups,11.969690529955187,4.670,6.233].sort((a,b)=>a-b);
 const result=[];
 for(const m of [24,31,39,46,128,354,512,900]){
  const {counts,minimum}=mesh(middle,m,'.06'),inside=counts.map((count,i)=>points[i]>=4.67&&points[i+1]<=6.233?count:0),n=inside.reduce((a,b)=>a+b,0);
  let h=Z;
  for(let i=0;i<inside.length;i++)if(inside[i]){
   const step=div(sub(I(points[i+1]),I(points[i])),I(inside[i]));
   if(step[1]>h[1])h=step;
  }
  const H2=add(U,mul(I(1+9*m*m),sq(div(h,I('3.14')))));
  const core=div(I('.06'),H2),all=mn(core,wing);
  result.push({m,mixedElements:n,mixedMaximumStep:upper(h),mixedZeroInverse:upper(div(U,core)),completeZeroInverse:upper(div(U,all)),borderedNodalDimension:(n+1)*(m+1)+2,withThreeGaugeNodes:(n+4)*(m+1)+2});
 }
 return {metricChange:upper(subK),southernK:lower(loSouth),northernK:lower(loNorth),frameDeterminant:lower(determinant),
  coefficientTrace:upper(trace),exteriorEigenvalue:lower(principal),exteriorH1Coercivity:lower(wing),exteriorH1Inverse:upper(div(U,wing)),rows:result};
}
const mid=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json',import.meta.url),'utf8'));
const data=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R575-cutoff-strips-receipt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(positiveWingReduction(mid,data.curvature,adaptiveMaterialMesh),null,2));
