import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {polarDirectionalRows} from './2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
const sum=(...v)=>v.reduce(add,Z),prod=(...v)=>v.reduce(mul,U),top=q=>toFloat(q)[1];
export function projectedCapGap(m,north,cut,options=null){
 const energy=I(options?.energy??(m===3?'2.135727e-9':'3.465329e-9')),n=I(3*m),N=I(3*(m+1));
 let weight=U;for(let j=0;j<m;j++)weight=mul(weight,I('1.01'));
 const l2=mul(weight,sqrt(I(2*m+1))),nz=mul(weight,sqrt(I(2*m)));
 const wl=I(north?'.009733273':'.01831563'),wh=I(north?'.009733305':'.01831565'),rlo=I(north?'.63429':'.998'),rhi=I(north?'.63470':'.998');
 const w2lo=sq(wl),w2hi=sq(wh),wrlo=mul(w2lo,rlo),wrhi=mul(w2hi,rhi);
 const G=north?div(mul(I('1.235'),energy),I(16)):Z,hom=exp(scale(G,2)),dh=sub(hom,U);
 const astar=I(north?'.143':'.225'),baselineFlux=I(north?'4.828840e-14':'8.46263e-13'),baseGap=div(baselineFlux,astar);
 const wtr=prod(I('.00297'),wrhi,I('2.12')),qp=options?.zeroQuintic?Z:I('2.048e-11'),qa=options?.zeroQuintic?Z:I('2.437e-12'),qv=options?.zeroQuintic?Z:I('2.85e-12');
 const [p,a,y]=cut.map(I),d1=add(mul(hom,mul(nz,add(mul(wh,qa),scale(mul(w2hi,a),2)))),prod(dh,I('.5'),wtr));
 const d2=add(mul(hom,mul(nz,add(prod(wh,qa,n),scale(mul(w2hi,y),2)))),prod(dh,I('1.5'),wtr));
 const dp=add(mul(hom,mul(l2,add(mul(wh,qp),scale(mul(w2hi,p),2)))),mul(dh,add(mul(I('.08'),wh),baseGap)));
 const t=div(add(mul(hom,add(qv,mul(I('1.000008'),energy))),mul(dh,I('2.21212'))),sq(I('2.09')));
 const shape=div(add(d1,d2),prod(wrlo,I('2.09'))),xi=div(add(t,mul(I('.000426'),shape)),sub(U,I('.00080284')));
 const center=add(mul(I('2.12'),xi),mul(I('2.12'),sub(exp(G),U)));
 if(center[1]>=I('.00001')[0])throw Error('center outside paid window');
 const A=add(div(add(I(north?'.000139510':'.001181174'),shape),sub(U,I('.010847'))),mul(I('.003000411'),xi));
 if(A[1]>=I('.003')[0])throw Error('shape outside full true chart');
 const B=mul(I('1.013'),A),D=mul(I('.000343201'),A),d=I('2.1031');
 const rem=prod(wrhi,I('2.12'),add(mul(I('.0431'),shape),mul(I('.00027'),t)));
 const mean=prod(wrhi,div(I('2.12'),I('.9997')),add(mul(I('1.001'),t),mul(I('.0141'),shape)));
 const gapOld=div(sum(baseGap,dp,mean,d1,div(rem,I(3))),w2lo);
 const inv=div(U,mul(d,sub(U,D))),displ=mul(wh,gapOld),rp=mul(add(mul(I('.16'),displ),sq(displ)),sq(inv));
 const rc=div(gapOld,prod(d,sub(U,D),rlo,sub(U,B)));
 const correction=div(add(U,rc),mul(sub(U,rp),sqrt(sub(U,rp))));
 const epsD=sub(prod(div(add(U,B),sq(sub(U,D))),correction),U);
 if(epsD[1]>=I('.002')[0])throw Error('insufficient absorption in the projected equations');
 const baseNonprincipalDerivative=prod(wrhi,I('2.12'),I('.0431'),I('.00297'));
 const high=div(sum(mul(hom,baseGap),div(add(rem,mul(dh,baseNonprincipalDerivative)),N)),w2lo);
 const full=div(high,sub(U,epsD)),low=mul(epsD,full);
 const delta= sub(log(I('1.01')),I('.005')),cs=div(I(3),mul(exp(U),delta));
 const highDer=div(sum(prod(hom,cs,baseGap),rem,mul(dh,baseNonprincipalDerivative)),w2lo);
 const fullDerivative=add(highDer,mul(n,low));
 const maxD=prod(rhi,div(U,sq(d)),add(U,epsD));
 // For both cuts at once the material trace pair norm is below 1.000008.
 const source=prod(maxD,w2hi,full,hom),seam=prod(I('1.0000161'),full,add(mul(I(45),I('.11')),prod(I(3),I('3.860'),I('.027'),w2hi,hom)));
 return {m,side:north?'north':'south',normalizedDirichletIncrement:top(shape),centerIncrement:top(center),shape:top(A),
  preliminarySlopeOverRadiusSquared:top(gapOld),relativePrimitiveMultiplier:top(epsD),fullSlopeGapOverRadiusSquared:top(full),
  fullAngularDerivativeGapOverRadiusSquaredLowerStrip:top(fullDerivative),fullRawPrimitiveWiener:top(source),seamFormOnIndices0Through15:top(seam)};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const rec=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-outer-polar-coefficient-receipt.json',import.meta.url)));
 console.log(JSON.stringify([3,7].flatMap(m=>[false,true].map(n=>projectedCapGap(m,n,polarDirectionalRows(rec,m,n).cut))),null,2));
}
