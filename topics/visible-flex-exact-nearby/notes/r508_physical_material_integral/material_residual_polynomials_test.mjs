import {materialResidualPolynomials} from './material_residual_polynomials.mjs';
/* Compare all three numerators with differentiating the original Hamilton
 * equation in a rational test ring. Coefficients live in F_65537.
 */
export function testMaterialNumerators() {
  const prime=65537,R=4,C=7;
  const mod=x=>(x%prime+prime)%prime;
  const blank=()=>Array.from({length:R},()=>Array(C).fill(0));
  const n=i=>{const a=blank();a[0][0]=mod(i);return a;};
  const binary=(a,b,f)=>a.map((row,i)=>row.map((x,j)=>mod(f(x,b[i][j]))));
  const add=(a,b)=>binary(a,b,(x,y)=>x+y),sub=(a,b)=>binary(a,b,(x,y)=>x-y);
  const mul=(a,b)=>{const out=blank();for(let i=0;i<R;i++)for(let j=0;j<C;j++){
    let v=0;for(let k=0;k<=i;k++)for(let l=0;l<=j;l++)v+=a[k][l]*b[i-k][j-l];
    out[i][j]=mod(v);}return out;};
  const deriv=(a,axis)=>a.map((row,i)=>row.map((_,j)=>axis===0?
    (i+1<R?mod((i+1)*a[i+1][j]):0):(j+1<C?mod((j+1)*a[i][j+1]):0)));
  const dt=a=>deriv(a,0),theta=a=>deriv(a,1),sq=a=>mul(a,a);
  const pow=(a,j)=>{let x=n(1);while(j){if(j%2)x=mul(x,a);j=Math.floor(j/2);if(j)a=sq(a);}return x;};
  const inv=a=>{let x=pow(n(a[0][0]),prime-2);for(let j=0;j<4;j++)x=mul(x,sub(n(2),mul(a,x)));return x;};
  const div=(a,b)=>mul(a,inv(b)),half=inv(n(2));
  let seed=53215;
  function rand(){seed=mod(3229*seed+4663);return seed;}
  const random=()=>blank().map(row=>row.map(rand));
  for(let count=0;count<19;count++) {
    const J=random().map(row=>[row[0],...row.slice(1).map(()=>0)]);J[0][0]=1;
    const u=mul(half,div(dt(J),J)),k=sub(n(0),dt(u));
    const v=random(),h=random(),P=random();
    v[0][0]=mod((1+v[1][0]**2+v[0][1]**2)*half[0][0]);
    const pt=dt(v),a=theta(v),q=dt(pt),aa=theta(a),pa=theta(pt);
    const Cstar=sub(add(aa,mul(u,pt)),J),c22=div(Cstar,J);
    if(!c22[0][0])throw Error('unexpected zero denominator');
    const mx=div(sub(pa,mul(u,a)),J),xx=div(sub(sub(q,mul(u,pt)),J),J);
    const W=sub(mul(n(2),v),div(add(sq(pt),sq(a)),J));
    if(W[0][0]!==1)throw Error('manufactured square root');
    let wr=n(1);for(let j=0;j<4;j++)wr=mul(half,add(wr,div(W,wr)));
    const W3=mul(wr,W),b=sub(n(0),c22),A=div(b,W3),D=inv(mul(J,mul(b,wr)));
    const F=sub(sub(mul(xx,c22),sq(mx)),div(mul(k,W),J));
    const speed=div(mx,b),momentum=div(P,mul(J,W3));
    const V=div(add(mul(n(2),k),div(mul(n(3),mul(J,F)),W)),W3);
    const s=sub(add(dt(h),mul(speed,theta(h))),div(momentum,A));
    const r=add(add(dt(momentum),theta(add(mul(speed,momentum),mul(k,mul(D,theta(h)))))),mul(V,h));
    const actual=materialResidualPolynomials({n,add,sub,mul,theta},{J,u,k},
      {v0:v,v1:pt,v2:q},{h,ht:dt(h),P,Pt:dt(P)});
    const expected=[mul(Cstar,s),mul(n(2),mul(sq(Cstar),mul(mul(J,W),mul(J,mul(W3,r))))),mul(sq(Cstar),theta(s))];
    [actual.E1,actual.E2,actual.E3].forEach((e,j)=>{if(e[0][0]!==expected[j][0][0])throw Error('numerator '+j);});
  }
  return {exactManufacturedJetCases:19,prime,angularJets:C,radialJets:R,comparedNumerators:57};
}

import {pathToFileURL} from 'node:url';
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) console.log(JSON.stringify(testMaterialNumerators()));
