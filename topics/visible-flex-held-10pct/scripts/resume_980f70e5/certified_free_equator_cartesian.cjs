'use strict';
// Exact original free-equator enclosure in the full exp(i*xi) Laurent basis.
// The finite Taylor/truncation remainder is explicit; FFT samples are not used.
const p=require('./certified_signed_polynomial.cjs');
const c=require('./certify_signed_polynomial_trial.cjs');
const {Q}=require('./keep_macro_variable_anisotropy.cjs');
const S=p.SCALE;
function liftEven(a){
 const width=4*a.order+1,words=Array((a.degree+1)*width).fill(0n),old=2*a.order+1;
 for(let j=0;j<=a.degree;j++)for(let k=-a.order;k<=a.order;k++)words[j*width+2*k+2*a.order]=a.a[j*old+k+a.order];
 return new p.Poly(a.degree,2*a.order,a.parity,words,a.error);
}
function truncate(a,order){
 if(a.order<=order)return a;
 const width=2*order+1,old=2*a.order+1,words=[],error0=a.error;let error=error0;
 for(let j=0;j<=a.degree;j++)for(let k=-a.order;k<=a.order;k++){
  const x=a.a[j*old+k+a.order];if(Math.abs(k)<=order)words.push(x);else error+=p.abs(x);
 }
 return new p.Poly(a.degree,order,a.parity,words,error);
}
function primitive(a){
 if(a.degree!==0)throw Error('Initial angular primitive must have no radial variable');
 if(a.a[a.order]!==0n)throw Error('A zero-mean angular center is required');
 const out=Array(2*a.order+1).fill(0n);let error=p.ceil(11n*a.error,7n);
 for(let k=-a.order;k<=a.order;k++)if(k){
  let n=BigInt(a.parity?1:-1)*a.a[k+a.order],d=BigInt(k);if(d<0n){n=-n;d=-d;}
  const x=n<0n?-((-n+d/2n)/d):(n+d/2n)/d;out[k+a.order]=x;error+=p.ceil(p.abs(n-x*d),d);
 }
 return new p.Poly(0,a.order,1-a.parity,out,error);
}
function tail(bound,degree){
 let f=1n;for(let j=2;j<=degree;j++)f*=BigInt(j);
 return p.ceil(bound**BigInt(degree),S**BigInt(degree-1)*f);
}
function trig(a,order=256,terms=24){
 if(a.degree!==0||a.parity!==1)throw Error('The equatorial angle correction must be an odd radial-constant polynomial');
 if(!Number.isInteger(order)||order<2||!Number.isInteger(terms)||terms<1)throw Error('Positive finite orders required');
 const a2=truncate(p.mul(a,a),order),b=p.bound(a);
 let C=p.integer(0),H=p.integer(0),fact=[1n];
 for(let j=1;j<=2*terms+3;j++)fact.push(fact.at(-1)*BigInt(j));
 for(let k=terms;k>=0;k--){
  const sign=k%2?-1n:1n;
  C=p.add(truncate(p.mul(C,a2),order),p.rational(sign,fact[2*k]));
  H=p.add(truncate(p.mul(H,a2),order),p.rational(sign,fact[2*k+1]));
 }
 const V=truncate(p.mul(a,H),order);
 C=new p.Poly(C.degree,C.order,C.parity,C.a,C.error+tail(b,2*terms+2));
 const W=new p.Poly(V.degree,V.order,V.parity,V.a,V.error+tail(b,2*terms+3));
 return {cos:C,sin:W};
}
function atQuarter(a,quarter){
 if(a.degree!==0)throw Error('Initial coefficient evaluation only');
 let value=0n;
 for(let k=-a.order;k<=a.order;k++){
  const t=((quarter*k+(a.parity?1:0))%4+4)%4;
  value+=BigInt([1,0,-1,0][t])*a.a[k+a.order];
 }
 return [value-a.error,value+a.error];
}
function build(field,support,order=256,terms=24){
 const mean=c.exactMeanShift(field,support),word=x=>new Q(...p.binary64(x));
 const cols=[c.column([word(field.y[0][field.K]).add(mean)])];
 for(let k=1;k<=field.K;k++)cols.push(c.column([word(field.y[0][field.K+k]).div(new Q(2n))]));
 const N=liftEven(c.dataBall({degree:0,order:field.K,parity:0,columns:cols}));
 const J=liftEven(p.endpoint(c.chartPolynomials(support,new Q(0n),new Q(0n),word(.8)).J,0));
 if(p.range(J)[0]<=0n||p.range(N)[1]>=0n)throw Error('Original equator loses its positive chart or negative curvature');
 let B=p.sub(p.negate(p.mul(N,J)),p.integer(1));
 // exactMeanShift proves the true mean is exactly zero. Preserve the tiny
 // center-rounding removal in the uniform error, not in a new angular turn.
 const a=B.a.slice(),constant=a[B.order];a[B.order]=0n;
 B=new p.Poly(0,B.order,B.parity,a,B.error+p.abs(constant));
 const psi=primitive(B),t=trig(psi,order,terms),cosXi=new p.Poly(0,1,0,[S/2n,0n,S/2n]),sinXi=new p.Poly(0,1,1,[S/2n,0n,-S/2n]);
 const C=truncate(p.sub(p.mul(cosXi,t.cos),p.mul(sinXi,t.sin)),order);
 const V=truncate(p.add(p.mul(sinXi,t.cos),p.mul(cosXi,t.sin)),order);
 const T=[p.negate(V),C,p.integer(0)],normal=[C,V,p.integer(0)],A=[p.integer(0),p.integer(0),p.integer(1)];
 const derivatives=T.slice(0,2).map(x=>truncate(p.mul(J,x),order));
 for(const x of derivatives){
  if(x.a[x.order]!==0n)throw Error('The centered equator has an unpaid mean derivative');
  for(let k=-x.order;k<=x.order;k++)if(k%2===0&&x.a[k+x.order]!==0n)throw Error('Original antipodal parity was lost');
 }
 const X=[...derivatives.map(primitive),p.integer(0)],xAxis=atQuarter(X[0],0),yAxis=atQuarter(X[1],1);
 return {X,A,T,normal,J,N,psi,exact_mean_shift:[mean.n.toString(),mean.d.toString()],
  axis_x:xAxis,axis_y:yAxis,axis_gap:[xAxis[0]-yAxis[1],xAxis[1]-yAxis[0]],order,terms};
}
module.exports={liftEven,truncate,primitive,trig,atQuarter,build};
