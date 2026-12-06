/** Whole angular and radial lower bound on the real part of the label derivative.
 * The genuine trial is real on the real axis. Midpoint selection at positive
 * Fourier indices is charged twice to cover both conjugate coefficients. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {contourPrimitives} from './2026-12-06-e68bc6c3-amplitude-finite-odd-map-full-contour.mjs';
const {ONE,I,qr,mul,sq,div,absTop,fd,cd,min,max,two}=pairedFieldPrimitives(),{pi,trig,harmonics,hyperbolic}=contourPrimitives(),ab=x=>x<0n?-x:x;
export function materialOrientationObserver(T,K,{realGrid=160,modes=36,strip='.004'}={}){
 const E=Math.min(K,modes),[hyp]=hyperbolic(K,I(strip)),curvGuard=div(sq(div(pi,I(realGrid))),two)[1],p=(x,y)=>cd(x*y,ONE),
  grid=Array.from({length:realGrid},(_,i)=>{const[C,S]=harmonics(E,...trig(mul(pi,qr(BigInt(2*i),BigInt(realGrid)))));return C.map((x,j)=>{
   const c=(x[0]+x[1])>>1n,s=(S[j][0]+S[j][1])>>1n;return{c,s,r:max(x[1]-c,S[j][1]-s)};});}),
  trigErr=grid.reduce((m,r)=>r.reduce((v,z)=>max(v,z.r),m),0n),weights=Array.from({length:K+1},(_,j)=>T.weight(j));
 return U=>{let fee=2n*BigInt(K)*U.error,curv=0n,plain=ONE,variation=0n;
  if(U.K!==K)throw Error('unequal orientation mode count');for(let j=1;j<=K;j++){const n=BigInt(j),a=2n*n*(ab(U.re[0][K+j])+ab(U.im[0][K+j]));
   plain+=p(weights[j],a);fee+=p(hyp[j][1]-ONE,a);curv+=n*n*a;fee+=j>E?a:p(a,trigErr);
   for(let i=1;i<U.re.length;i++)variation+=p(weights[j],2n*n*(ab(U.re[i][K+j])+ab(U.im[i][K+j])));}
  let checked=1n<<300n;for(const g of grid){let z=0n;for(let j=1;j<=E;j++)z-=2n*BigInt(j)*(U.re[0][K+j]*g[j].s+U.im[0][K+j]*g[j].c);
   checked=min(checked,ONE+fd(z,ONE));}
  return {lower:checked-fee-p(curv,curvGuard)-variation,upper:plain+2n*BigInt(K)*U.error+variation};
 };
}
