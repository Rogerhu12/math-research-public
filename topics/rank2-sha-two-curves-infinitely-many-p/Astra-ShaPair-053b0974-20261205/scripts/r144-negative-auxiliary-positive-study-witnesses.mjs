// Arithmetic is exact in BigInt. The input points use the R113 sign of T.
function verify({q,a,b,c,d,positive,expectedI,p0Expected,t0Expected}) {
  for(let r=2n;r*r<=q;r++) if(q%r===0n) throw Error("composite");
  function check(test,message) { if(!test) throw Error(message); }
const mod = x => ((x%q)+q)%q;
function power(a,n) {
  let x=mod(a), r=1n;
  while (n>0n) {
    if (n&1n) r=r*x%q;
    x=x*x%q;
    n >>= 1n;
  }
  return r;
}
function quotient(x,y) {
  if (mod(y)===0n) throw Error("zero denominator");
  return mod(x)*power(y,q-2n)%q;
}
const I=quotient(-a,b);
const P=[quotient(-3136n,25n),quotient(77112n,125n)];
const T=[quotient(38025n,289n),I*quotient(2151240n,4913n)%q];
const equal=(S,U)=>S===null || U===null ? S===U : S[0]===U[0] && S[1]===U[1];
const neg=S=>S===null?null:[S[0],mod(-S[1])];
const ii=S=>S===null?null:[mod(-S[0]),mod(I*S[1])];
function add(S,U){
  if(S===null) return U;
  if(U===null) return S;
  if(S[0]===U[0] && mod(S[1]+U[1])===0n)return null;
  const slope = S[0]===U[0] ? quotient(3n*S[0]*S[0]-137n**2n,2n*S[1])
                             : quotient(U[1]-S[1],U[0]-S[0]);
  const x=mod(slope*slope-S[0]-U[0]);
  return [x,mod(slope*(S[0]-x)-S[1])];
}
function multiple(S,a){
  if(a<0n)return multiple(neg(S),-a);
  let t=null;
  while(a>0n){
    if(a&1n)t=add(t,S);
    S=add(S,S);
    a>>=1n;
  }
  return t;
}
const cm=(S,a,b)=>add(multiple(S,a),multiple(ii(S),b));

  check(a*a+b*b===q && mod(I*I)===q-1n && I===expectedI && 2n*I<q,"label");
  check((a-1n)%4n===0n && b%4n===0n && q%8n===1n,"primary");
  const sign=positive?1n:-1n;
  check(power(137n,(q-1n)/2n)===mod(sign),"twist");
  const x=11n*c+4n*d,y=11n*d-4n*c;
  if(positive) {
    check(a===1n-4n*x+4n*y && b===-4n*x-4n*y,"(1+i)^5 delta lambda");
  } else {
    check(-a===1n+2n*x && -b===2n*y,"2 delta tau");
  }
  check((c-d)%2n!==0n && (c+37n*d)%137n!==0n &&
        (c-37n*d)%137n!==0n,"old coprimality");
  const N=q+1n-2n*sign*a;
  for(const W of [P,T]){
    check(mod(W[1]*W[1]-W[0]*(W[0]*W[0]-137n**2n))===0n,"curve");
    check(multiple(W,N)===null,"order");
  }
  const P0=cm(P,c,d), T0=cm(T,c,d);
  check(equal(P0,p0Expected)&&equal(T0,t0Expected)&&P0!==null,"coordinates");
  check(cm(P0,11n,-4n)===null && equal(multiple(P0,106n),T0)
       && equal(multiple(P0,51n),neg(ii(T0))),"common old orbit");
  console.log(String(q),String(N),String(I),String(P0),String(T0));
}
verify({q:15641n,a:125n,b:4n,c:-5n,d:-2n,positive:false,expectedI:3879n,
  p0Expected:[2955n,14790n],t0Expected:[12052n,382n]});
verify({q:51093433n,a:-5427n,b:-4652n,c:104n,d:29n,positive:true,expectedI:25513766n,
  p0Expected:[25879181n,35009083n],t0Expected:[38622093n,3703282n]});
