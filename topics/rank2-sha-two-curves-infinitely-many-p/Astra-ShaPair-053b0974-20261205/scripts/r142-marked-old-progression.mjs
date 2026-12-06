// Exact certificate for the marked 137-division progression.
const q = 24534089n;
for (let d = 2n; d*d <= q; d++) {
  if (q%d === 0n) throw Error("composite");
}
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
function check(v,why){ if(!v) throw Error(why); }
const a=-4867n, b=-920n, c=-364n, d=-216n;
check(a*a+b*b===q && a===1n+11n*c+4n*d && b===11n*d-4n*c,"Gaussian factorization");
check((a-5n)%8n===0n && b%8n===0n && (c+37n*d-1n)%137n===0n,"specified ray");
check(q%137n===129n && q%16n===9n && (a-37n*b-129n)%137n===0n,"rational residues");
const I=quotient(-a,b),N=(c*c+d*d)*137n;
check(I===16080490n && mod(I*I)===q-1n && N===q+1n-2n*a,"embedding and order");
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
for(const S of [P,T]){
  check(mod(S[1]*S[1]-S[0]*(S[0]*S[0]-137n**2n))===0n,"input curve");
  check(multiple(S,N)===null,"point count");
}
const p0=cm(P,c/2n,d/2n),t0=cm(T,c/2n,d/2n);
check(equal(p0,[21393481n,13148725n]) && equal(t0,[7862498n,22904942n]),"marked points");
check(cm(p0,11n,-4n)===null && equal(multiple(p0,9n),t0),"old relation");
console.log("Q=24534089, i0=16080490, N=24543824, tau*P=(21393481,13148725), tau*T=(7862498,22904942)=9*tau*P");