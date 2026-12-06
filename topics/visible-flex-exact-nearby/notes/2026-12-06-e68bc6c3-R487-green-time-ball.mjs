/* Certified finite time polynomials plus a uniform ball on [-1,1].
 * The stored centers are frozen binary64 dyadics. Every omitted product power,
 * input interval radius, and elementary floating error is charged in e.
 */
const EPS=2**-50,TINY=1e-300;
export const upper=x=>x+EPS*Math.abs(x)+TINY;
const sum=(a,b)=>upper(a+b),prod=(a,b)=>upper(a*b);
export function timeBallAlgebra(order=6){
 const make=(c,e=0)=>({c:Float64Array.from(c),e:upper(e)}),
  constant=(x,e=0)=>{const c=new Float64Array(order+1);c[0]=x;return make(c,e);};
 function centerNorm(a){let s=0;for(const x of a.c)s=sum(s,Math.abs(x));return s;}
 const norm=a=>sum(centerNorm(a),a.e);
 function add(a,b,sign=1){
  const c=new Float64Array(order+1);let e=sum(a.e,b.e);
  for(let k=0;k<=order;k++){c[k]=(a.c[k]||0)+sign*(b.c[k]||0);e=sum(e,prod(EPS,Math.abs(a.c[k]||0)+Math.abs(b.c[k]||0)));}
  return make(c,e);
 }
 function scale(a,s){
  const c=new Float64Array(order+1);let e=prod(a.e,Math.abs(s));
  for(let k=0;k<=order;k++){c[k]=(a.c[k]||0)*s;e=sum(e,prod(EPS,Math.abs(c[k])));}
  return make(c,e);
 }
 function multiply(a,b){
  const c=new Float64Array(order+1),aa=centerNorm(a),bb=centerNorm(b);
  let e=sum(sum(prod(a.e,bb),prod(b.e,aa)),prod(a.e,b.e));
  for(let k=0;k<=order;k++){if(!a.c[k])continue;for(let j=0;j<=order;j++){
   if(!b.c[j])continue;const v=a.c[k]*b.c[j],err=prod(EPS,Math.abs(v));
   if(k+j>order)e=sum(e,sum(Math.abs(v),err));
   else{e=sum(e,sum(err,prod(EPS,Math.abs(c[k+j])+Math.abs(v))));c[k+j]+=v;}
  }}return make(c,e);
 }
 function sqrtInverse(a){
  const q0=a.c[0],qTail=Array.from(a.c.slice(1)).reduce((s,x)=>sum(s,Math.abs(x)),0),
   qLow=-upper(-q0+sum(qTail,a.e));
  if(!(qLow>0))throw Error('positive real Taylor denominator required');
  const y=new Float64Array(order+1);y[0]=1/Math.sqrt(q0);
  for(let n=1;n<=order;n++){let z=0;for(let k=1;k<=n;k++)z+=(2*n-k)*a.c[k]*y[n-k];y[n]=-z/(2*n*q0);}
  if(!Number.isFinite(y[0]))throw Error('nonfinite sqrt witness');
  const yNorm=Array.from(y).reduce((s,x)=>sum(s,Math.abs(x)),0),
   yTail=Array.from(y.slice(1)).reduce((s,x)=>sum(s,Math.abs(x)),0),
   yLow=-upper(-y[0]+yTail);
  if(!(yLow>0))throw Error('positive inverse sqrt witness required');
  // The recurrence merely selects frozen dyadic coefficients. Validation below
  // checks the full degree-3*order polynomial q*y*y-1, including every power.
  const yy=new Float64Array(2*order+1),def=new Float64Array(3*order+1);
  let round=0;
  for(let i=0;i<=order;i++)for(let j=0;j<=order;j++){
   const z=y[i]*y[j];round=sum(round,prod(4*EPS,Math.abs(z)+Math.abs(yy[i+j])));yy[i+j]+=z;
  }
  const qNorm=centerNorm(a);round=prod(round,qNorm);
  for(let i=0;i<=order;i++)for(let j=0;j<yy.length;j++){
   const z=a.c[i]*yy[j];round=sum(round,prod(4*EPS,Math.abs(z)+Math.abs(def[i+j])));def[i+j]+=z;
  }
  round=sum(round,prod(4*EPS,Math.abs(def[0])+1));def[0]-=1;
  let residual=round;for(const z of def)residual=sum(residual,Math.abs(z));
  residual=sum(residual,prod(a.e,prod(yNorm,yNorm)));
  const den=qLow*yLow,denFee=prod(8*EPS,Math.abs(den)+Math.abs(q0*y[0]));
  if(!(den>denFee))throw Error('inverse sqrt posterior denominator');
  return make(y,upper(residual/(den-denFee)));
 }
 const inverse=a=>{const r=sqrtInverse(a);return multiply(r,r);};
 function fromIntervals(rows,extra=0){
  const c=new Float64Array(order+1);let e=extra;
  for(let k=0;k<rows.length;k++){
   const [l,h]=rows[k],m=(l+h)/2,rad=upper(Math.max(m-l,h-m));
   if(k<=order){c[k]=m;e=sum(e,rad);}else e=sum(e,Math.max(Math.abs(l),Math.abs(h)));
  }return make(c,e);
 }
 function bernsteinRange(a){
  const d=order,bin=(n,k)=>{let v=1;for(let i=1;i<=k;i++)v=v*(n+1-i)/i;return v;};
  const p=new Float64Array(d+1);let fee=a.e;
  for(let k=0;k<=d;k++)for(let j=k;j<=d;j++){
   const x=a.c[j]*bin(j,k)*2**k*(j-k&1?-1:1);
   fee=sum(fee,prod(32*EPS,Math.abs(x)+Math.abs(p[k])));p[k]+=x;
  }
  let l=Infinity,h=-Infinity;
  for(let i=0;i<=d;i++){let b=0;for(let k=0;k<=i;k++){const x=p[k]*bin(i,k)/bin(d,k);fee=sum(fee,prod(32*EPS,Math.abs(x)+Math.abs(b)));b+=x;}l=Math.min(l,b);h=Math.max(h,b);}
  return[-upper(-l+fee),upper(h+fee)];
 }
 return{order,make,constant,centerNorm,norm,add,subtract:(a,b)=>add(a,b,-1),scale,multiply,sqrtInverse,inverse,fromIntervals,bernsteinRange};
}
