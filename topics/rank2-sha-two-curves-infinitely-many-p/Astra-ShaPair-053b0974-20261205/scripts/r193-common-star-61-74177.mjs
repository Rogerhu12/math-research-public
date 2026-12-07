// Run with Node beside the existing R133/R135 and two Brandt scripts.
// The first test computes the original Jacobi moments modulo 61^2.
import { readFileSync } from "node:fs";
import { runInNewContext } from "node:vm";

const source = (name) => readFileSync(new URL(name, import.meta.url), "utf8");
const p = 61, Q = 74177;
const reduce = (x, m) => (x % m + m) % m;
function power(x, n, m) {
  let a = reduce(x, m), y = 1;
  while (n > 0) {
    if (n % 2) y = y * a % m;
    a = a * a % m;
    n = Math.floor(n/2);
  }
  return y;
}
function check(label, got, want) {
  if (JSON.stringify(got) !== JSON.stringify(want)) throw Error(label + ": " + JSON.stringify(got));
}
function polynomial(name, d, modulus) {
  const data = source(name).match(new RegExp("const A" + d + "=\\[([^\\]]+)\\]"))[1];
  return data.split(",").map(s => Number((BigInt(s.replace("n","")) % BigInt(modulus) + BigInt(modulus)) % BigInt(modulus)));
}
const files = {137:"./r133-absolute-calibration.mjs", 219:"./r135-absolute-219-calibration.mjs"};
const modulus = p*p, order = p-1;
const blank = () => Array(order+2).fill(0);
const choose = [[1]];
for (let n=1; n<=order+1; n++) {
  const row=Array(n+1).fill(1);
  for (let j=1; j<n; j++) row[j]=(choose[n-1][j-1]+choose[n-1][j])%modulus;
  choose.push(row);
}
function moment(d, hurwitz) {
  const productAt=(a,b,n)=>{
    let x=0;
    for(let j=0;j<=n;j++) x=(x+a[j]*b[n-j]*(hurwitz?choose[n][j]:1))%modulus;
    return x;
  };
  const product=(a,b)=>Array.from({length:order+2},(_,n)=>productAt(a,b,n));
  const inverse=(n)=>power(n,p*(p-1)-1,modulus);
  const R=blank(), V=blank(), H=blank(), T=blank();
  if (hurwitz) {
    const s=blank();
    s[1]=1;
    for(let k=2;k<=order;k+=4) {
      R[k]=productAt(s,s,k); V[k+1]=R[k];
      if(k+3<=order+1) s[k+3]=reduce(-2*productAt(R,s,k+1),modulus);
    }
    for(let k=0;k<=order;k++) T[k]=s[k+1];
  } else {
    for(let j=0;j+2<=order;j++) R[j+2]=reduce((2*Number(j===0)-6*productAt(R,R,j))*inverse(j+1)%modulus*inverse(j+2),modulus);
    for(let j=0;j<order;j++) V[j+1]=R[j]*inverse(j+1)%modulus;
  }
  const X=product(R,R);
  if (!hurwitz) {
    T[0]=1;
    for(let j=1;j<=order;j++) T[j]=reduce((-X[j]-productAt(T,T,j))*inverse(2),modulus);
  }
  H[0]=1;
  for(let k=1;k<=order;k++) H[k]=d*productAt(V,H,k-1)%modulus*(hurwitz?1:inverse(k))%modulus;
  let f=blank();
  for(const c of polynomial(files[d],d,modulus).reverse()) { f=product(f,X); f[0]=c; }
  if(d===219) f=product(f,T);
  let jet=productAt(H,f,order);
  if(!hurwitz) for(let j=1;j<=order;j++) jet=jet*j%modulus;
  return jet;
}
for(const hurwitz of [true,false]) check("theta jets",[moment(137,hurwitz),moment(219,hurwitz)],[122,2135]);
const squares=new Set(Array.from({length:p},(_,a)=>a*a%p));
let pointCount=1;
for(let x=0;x<p;x++) { const v=reduce(x*x*x-x,p); pointCount+=v===0?1:2*Number(squares.has(v)); }
check("point count",pointCount,72);
check("ordinary pair",[2,35].map(j=>j*power(10,p-2,p)%p),[49,34]);

// Recompute the angular rows with primary integral representatives. The
// published 137 program also finds the products by the complete unfiltered shell.
function fastGenerators(q) {
  if(q%4!==1) throw Error("expected split prime");
  const table=Array.from({length:q+1},()=>[]), bound=Math.floor(Math.sqrt(q));
  for(let z=-bound;z<=bound;z++) if(!(z%2))
    for(let w=-bound;w<=bound;w++) if(!(w%2) && z*z+w*w<=q)
      table[z*z+w*w].push([z,w]);
  const rows=[];
  for(let a=-bound;a<=bound;a++) if(reduce(a,4)===1)
    for(let b=-bound;b<=bound;b++) if(!(b%2) && a*a+b*b<=q)
      for(const [z,w] of table[q-a*a-b*b]) rows.push([a,b,z,w]);
  if(rows.length!==q+1) throw Error("wrong shell size");
  return rows;
}
const printed=[];
const quiet={log(){}};
const input137=source("./brandt137-certificate.mjs");
runInNewContext(input137,{process:{argv:["node","brandt",String(Q)]},console:{log(s){printed.push(JSON.parse(s));}}});
check("full-shell products",printed.at(-1).product,[1,45421]);
check("full-shell order",printed.at(-1).order,1159);
const helpers=runInNewContext(input137.slice(0,input137.indexOf("const requested="))+
  "\n({action,conjugate,dyadicIdentity,evaluateState})",{console:quiet});
const iQ=Array.from({length:Q},(_,a)=>a).find(a=>a*a%Q===Q-1);
const logs=Array(Q).fill(-1), N=(Q-1)/4;
for(let k=0,x=1;k<Q-1;k++,x=x*3%Q) logs[x]=k%N;
if(logs.slice(1).some(k=>k<0))throw Error("3 is not primitive");
const bins=Array(N).fill(null), counts=new Uint8Array(N);
for(const [a,b,c,d] of fastGenerators(Q)) {
  const [A,B,C,D]=[a+iQ*b,c+iQ*d,-c+iQ*d,a-iQ*b].map(x=>reduce(x,Q));
  const [x,y]=A?[A,C]:[B,D]; if(!x||!y) continue;
  const angle=x*power(y,Q-2,Q)%Q, k=logs[angle];
  const [state,sign]=helpers.action(helpers.conjugate([2*a,2*b,2*c,2*d]),helpers.dyadicIdentity,0);
  const v=helpers.evaluateState(state).map(t=>2*sign*t);
  if(bins[k]&&bins[k].some((t,j)=>t!==v[j]))throw Error("quartic phase");
  bins[k]=v; counts[k]++;
}
if(counts.some(c=>c!==4))throw Error("incomplete quartic bins");
const j137=[0,1].map(j=>reduce(bins.reduce((a,v,k)=>a+k*v[j],0),N));
check("first physical row",j137,[0,18208]);
const input219=source("./brandt219-certificate.mjs");
const program219=input219.slice(0,input219.indexOf("for (const Q of [17,41,89"))
  .replace("for(const beta of generators(Q))","for(const beta of fastGenerators(Q))");
const row219=runInNewContext(program219+"\nperiod("+Q+")",{console:quiet,fastGenerators});
check("second physical row",row219.moment,[0,6832]);
check("determinant imaginary part",reduce(49*row219.moment[1]-34*j137[1],p),17);

// Check both actual embeddings of the R175 old value. Polynomials, in
// ascending degree, are over F_61. The two auxiliary degrees are 593 and 505.
const fp=x=>reduce(x,p);
function trim(a){while(a.length && a.at(-1)===0)a.pop();return a;}
const sum=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,j)=>fp((a[j]||0)+(b[j]||0))));
const scale=(a,c)=>trim(a.map(x=>fp(c*x)));
const difference=(a,b)=>sum(a,scale(b,-1));
function times(a,b) {
  if(!a.length||!b.length)return [];
  const z=Array(a.length+b.length-1).fill(0);
  for(let j=0;j<a.length;j++) if(a[j]) for(let k=0;k<b.length;k++) z[j+k]+=a[j]*b[k];
  return trim(z.map(fp));
}
function quotient(a,b) {
  if(!b.length)throw Error("polynomial division by zero");
  const r=a.slice(), q=Array(Math.max(0,a.length-b.length+1)).fill(0), u=power(b.at(-1),p-2,p);
  for(let i=r.length-b.length;i>=0;i--) {
    q[i]=fp(r[i+b.length-1]*u);
    if(q[i])for(let j=0;j<b.length;j++)r[i+j]=fp(r[i+j]-q[i]*b[j]);
  }
  return [trim(q),trim(r)];
}
function monicGcd(a,b) {
  while(b.length) [a,b]=[b,quotient(a,b)[1]];
  return scale(a,power(a.at(-1),p-2,p));
}
const square=a=>times(a,a), cube=a=>times(square(a),a);
const derivative=a=>trim(a.slice(1).map((x,k)=>fp((k+1)*x)));
const X=[0,1], Y2=[0,p-1,0,1], fourY2=scale(Y2,4), sixteenY4=square(fourY2);
const divisionPolynomials=[[],[1],[1],[-1,0,-6,0,3].map(fp),[2,0,-10,0,-10,0,2].map(fp)];
function psi(n) {
  if(divisionPolynomials[n])return divisionPolynomials[n];
  const m=Math.floor(n/2);
  let value;
  if(n%2) {
    let a=times(psi(m+2),cube(psi(m))), b=times(psi(m-1),cube(psi(m+1)));
    if(m%2) b=times(b,sixteenY4); else a=times(a,sixteenY4);
    value=difference(a,b);
  } else {
    value=times(psi(m),difference(times(psi(m+2),square(psi(m-1))),times(psi(m-2),square(psi(m+1)))));
  }
  divisionPolynomials[n]=value;
  return value;
}
function multiple(n) {
  let den=square(psi(n)), correction=times(psi(n+1),psi(n-1));
  if(n%2)correction=times(correction,fourY2);else den=times(den,fourY2);
  const num=difference(times(X,den),correction);
  const yNum=scale(difference(times(derivative(num),den),times(num,derivative(den))),power(n,p-2,p));
  return {num,den,yNum,yDen:square(den)};
}
function kernelPolynomial(a,b,i) {
  const A=multiple(a), B=multiple(b);
  return monicGcd(sum(times(A.num,B.den),times(B.num,A.den)),
    difference(times(A.yNum,B.yDen),scale(times(B.yNum,A.yDen),i)));
}
function oldSquare(i,a,lambda,mu) {
  const delta=kernelPolynomial(11,4,i), other=kernelPolynomial(a,8,i);
  const degree=a*a+64;
  check("kernel degrees",[delta.length-1,other.length-1],[68,(degree-1)/2]);
  check("Bezout",137*lambda+(degree-1)*mu,1);
  const mult=(x,y)=>quotient(times(x,y),delta)[1];
  function inverse(x) {
    let r=delta, s=x, v=[], w=[1];
    while(s.length) {
      const [q,h]=quotient(r,s);[r,s]=[s,h];[v,w]=[w,difference(v,times(q,w))];
    }
    if(r.length!==1)throw Error("nonunit in old quotient");
    return scale(v,power(r[0],p-2,p));
  }
  function exp(x,n) {
    if(n<0)return exp(inverse(x),-n);
    let product=[1];
    while(n){if(n%2)product=mult(product,x);n=Math.floor(n/2);x=mult(x,x);}
    return product;
  }
  const divide=(x,y)=>mult(x,inverse(y));
  function evalAt(f,x) {
    let v=[];
    for(let k=f.length-1;k>=0;k--)v=sum(mult(v,x),[f[k]]);
    return v;
  }
  const one=[1], shiftedX=scale(inverse(X),-1);
  const B=f=>scale(evalAt(f,shiftedX),power(f[0],p-2,p));
  const U=inverse(mult(exp(B(delta),lambda),exp(B(other),mu)));
  check("arithmetic primary",mult(exp(U,137),B(delta)),one);
  check("arithmetic auxiliary",mult(exp(U,degree-1),B(other)),one);

  // Each point is (x_j, y_j/y) in the generic delta-kernel, y^2=Y2.
  const pts=[null,[X,one]], numerator=divide(sum(scale(square(X),3),[-1]),[2]);
  const x2=difference(divide(mult(numerator,numerator),Y2),scale(X,2));
  const y2=difference(divide(mult(numerator,difference(X,x2)),Y2),one);
  pts.push([x2,y2]);
  for(let j=2;j<136;j++) {
    const [x,y]=pts[j], line=divide(difference(y,one),difference(x,X));
    const xn=difference(difference(mult(Y2,mult(line,line)),x),X);
    pts.push([xn,difference(mult(line,difference(X,xn)),one)]);
  }
  check("minus one",pts[136],[X,[p-1]]);
  const [xh,yh]=pts[69], half=divide(scale(yh,-2),sum(mult(xh,xh),one));
  const t=scale(mult(exp(Y2,2),exp(half,3)),-1), u=exp(inverse(X),2);
  check("old square-root phase",mult(t,t),difference(one,u));
  const f=mult(mult(exp(U,219),t),evalAt(polynomial(files[219],219,p),u));
  let d0=[];
  for(let k=1;k<137;k++) {
    const chi=power(k,68,137)===1?1:-1;
    d0=sum(d0,scale(evalAt(f,pts[22*k%137][0]),chi));
  }
  return mult(d0,d0);
}
for(const [i,want] of [[11,59],[50,44]]) {
  check("old square via 1+2delta",oldSquare(i,23,121,-28),[want]);
  check("old square via 1-2delta",oldSquare(i,21,-103,28),[want]);
}
console.log("p=61, Q=74177: jets [122,2135], slopes [49,34], angles [30i,0], determinant 17i, d0^2 [59,44].");
