// Exact arithmetic for the two degree-82 stabilizing legs of P_137.
// U and r=1/wp are represented by their Hurwitz coefficients f^(j)(0).
function binomial(n,k) {
  if (k<0 || k>n) return 0n;
  let value=1n;
  for (let j=1;j<=k;j++) value=value*BigInt(n-j+1)/BigInt(j);
  return value;
}
function oldPolynomial(degree, gaussian, hasHalfCharacteristic=false) {
  const top=Math.floor((degree-(hasHalfCharacteristic?2:0))/4);
  const limit=4*top;
  const U=Array(limit+1).fill(0n), r=Array(limit+2).fill(0n);
  const logDerivative=Array(limit+1).fill(0n);
  U[0]=1n;
  function product(a,b) {
    const result=Array(limit+1).fill(0n);
    for(let i=0;i<a.length && i<=limit;i++) if(a[i]) {
      for(let j=0;j<b.length && i+j<=limit;j++) if(b[j])
        result[i+j]+=binomial(i+j,i)*a[i]*b[j];
    }
    return result;
  }
  for(let k=0;k<limit;k++) {
    let rSquared=0n, next=0n;
    logDerivative[k+1]=r[k];
    for(let j=0;j<=k;j++) {
      rSquared+=binomial(k,j)*r[j]*r[k-j];
      next+=binomial(k,j)*logDerivative[j]*U[k-j];
    }
    r[k+2]=(k===0?2n:0n)-6n*rSquared;
    U[k+1]=next;
  }
  const X=product(r,r);
  let term=[1n];
  for(let j=0;j<degree;j++) term=product(term,U);
  if(hasHalfCharacteristic) {
    const t=[1n];
    for(let k=1;k<=limit;k++) {
      let next=-X[k];
      for(let j=1;j<k;j++) next-=binomial(k,j)*t[j]*t[k-j];
      if(next%2n) throw Error('nonintegral half-period series');
      t[k]=next/2n;
    }
    term=product(term,t);
  }
  let power=[1n,0n];
  const target=U.map(u=>{
    const value=power.map(c=>c*u);
    power=[power[0]*gaussian[0]-power[1]*gaussian[1],power[1]*gaussian[0]+power[0]*gaussian[1]];
    return value;
  });
  const coefficients=[];
  for(let j=0;j<=top;j++) {
    const k=4*j;
    const coefficient=target[k].map(c=>{
      if(c%term[k]) throw Error('inexact section coefficient');
      return c/term[k];
    });
    coefficients.push(coefficient);
    for(let k=4*j;k<=limit;k++) for(let h=0;h<2;h++) target[k][h]-=coefficient[h]*term[k];
    term=product(term,X);
  }
  if(target.some(row=>row.some(c=>c))) throw Error('nonzero Hurwitz remainder');
  return coefficients;
}
function ternaryPolynomial(D) {
  const H=Array.from({length:37},()=>[0n,0n]);
  for(let j=0;j<=18;j++) for(let t=0;t<=36-2*j;t++) {
    const z=(-4n)**BigInt(j)*(-1n)**BigInt(t)*binomial(36-2*j,t);
    for(let h=0;h<2;h++) H[j+t][h]+=z*D[j][h];
  }
  const C=Array.from({length:55},()=>[0n,0n]);
  for(let j=0;j<D.length;j++) for(let t=0;t<H.length;t++) {
    const [a,b]=D[j],[c,d]=H[t];
    C[j+t][0]+=a*c-b*d; C[j+t][1]+=a*d+b*c;
  }
  return C;
}
const D=oldPolynomial(73,[3n,8n]), n=18, monic=D.slice().reverse();
const C=ternaryPolynomial(D);
const A137=[0n,1360n,674016n,-13021952n,-376694528n,3056311680n,-23350714880n,138904600320n,-262751276800n,-1148127940416n,-30276456064n,43372087139584n,-194297374089984n,393982140237440n,-457947003580416n,441169120601856n,-621715730332416n,912404036069344n,-925951475580352n,604144588148480n,-204163820877056n,-56701520568704n,123547636444672n,-80747411880704n,29315435836160n,-5132401747776n,-281575001216n,288750765824n,-24068899072n,-7759604352n,558281728n,4855040n,-1157376n,-20144n,-32n];
const zero=[0n,0n], one=[1n,0n];
const addG=(x,y)=>[x[0]+y[0],x[1]+y[1]];
const subG=(x,y)=>[x[0]-y[0],x[1]-y[1]];
const negG=x=>[-x[0],-x[1]];
const conj=x=>[x[0],-x[1]];
const mulG=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1]];
const nonzero=x=>x[0]!==0n || x[1]!==0n;
function exactDivideG(x,y) {
  const z=mulG(x,conj(y)), norm=y[0]**2n+y[1]**2n;
  if(!norm || z[0]%norm || z[1]%norm)throw Error('inexact Gaussian division');
  return z.map(v=>v/norm);
}
function gcd(a,b) {
  a=a<0n?-a:a; b=b<0n?-b:b;
  while(b) [a,b]=[b,a%b];
  return a;
}
function zeros(){return Array(n).fill(zero);}
function normalize(vector,denominator) {
  if(denominator<0n){vector=vector.map(negG);denominator=-denominator;}
  let content=denominator;
  for(const [x,y] of vector) {
    content=gcd(gcd(content,x),y);
    if(content===1n)break;
  }
  return [vector.map(([x,y])=>[x/content,y/content]),denominator/content];
}
function reduce(poly) {
  for(let j=poly.length-1;j>=n;j--) {
    if(!nonzero(poly[j]))continue;
    for(let i=0;i<n;i++)poly[j-n+i]=subG(poly[j-n+i],mulG(poly[j],monic[i]));
  }
  return poly.slice(0,n);
}
function polynomial(poly) {
  const padded=poly.slice();
  while(padded.length<n)padded.push(zero);
  return [reduce(padded),1n];
}
const realPoly=coeffs=>polynomial(coeffs.map(x=>[BigInt(x),0n]));
const scalar=(a,b=0)=>polynomial([[BigInt(a),BigInt(b)]]);
const X=realPoly([0,1]), unit=scalar(1), nil=scalar(0);
function add([a,d],[b,e]) {
  const factor=gcd(d,e),p=e/factor,q=d/factor;
  return normalize(a.map(([x,y],i)=>[x*p+b[i][0]*q,y*p+b[i][1]*q]),d*p);
}
function scale([a,d],s,t=0) {
  const c=[BigInt(s),BigInt(t)];
  return normalize(a.map(x=>mulG(x,c)),d);
}
const sub=(a,b)=>add(a,scale(b,-1));
function multiply([a,d],[b,e]) {
  const product=Array(2*n-1).fill(zero);
  for(let i=0;i<n;i++)if(nonzero(a[i]))
    for(let j=0;j<n;j++)if(nonzero(b[j]))product[i+j]=addG(product[i+j],mulG(a[i],b[j]));
  return normalize(reduce(product),d*e);
}
// Solve the regular multiplication system, using fraction-free elimination.
function inverse([a,d]) {
  let col=a;
  const rows=Array.from({length:n},()=>Array(n+1).fill(zero));
  rows[0][n]=[d,0n];
  for(let j=0;j<n;j++) {
    for(let i=0;i<n;i++)rows[i][j]=col[i];
    col=reduce([zero,...col]);
  }
  let previous=one;
  for(let k=0;k<n-1;k++){
    if(!nonzero(rows[k][k])) {
      let i=k+1;
      while(i<n&&!nonzero(rows[i][k]))i++;
      if(i===n)throw Error('noninvertible element');
      [rows[i],rows[k]]=[rows[k],rows[i]];
    }
    const pivot=rows[k][k];
    for(let i=k+1;i<n;i++) {
      for(let j=k+1;j<=n;j++) {
        const numerator=subG(mulG(rows[i][j],pivot),mulG(rows[i][k],rows[k][j]));
        rows[i][j]=exactDivideG(numerator,previous);
      }
      rows[i][k]=zero;
    }
    previous=pivot;
  }
  const det=rows[n-1][n-1],out=zeros();
  for(let j=n-1;j>=0;j--) {
    let rhs=mulG(det,rows[j][n]);
    for(let i=j+1;i<n;i++)rhs=subG(rhs,mulG(rows[j][i],out[i]));
    out[j]=exactDivideG(rhs,rows[j][j]);
  }
  return normalize(out.map(z=>mulG(z,conj(det))),det[0]**2n+det[1]**2n);
}
function fullOldTrace(v) {
  const [vector,denominator]=v;
  let trace=zero, column=vector;
  for(let j=0;j<n;j++) {
    trace=addG(trace,column[j]);
    column=reduce([zero,...column]);
  }
  return exactDivideG(mulG([4n,0n],trace),[denominator,0n]);
}
for(const gamma of [[9n,1n],[9n,-1n]]) {
  const E=oldPolynomial(82,gamma,true);
  const numerator=multiply(polynomial(A137.map(a=>[a,0n])),polynomial(E));
  const value=fullOldTrace(multiply(numerator,inverse(polynomial(C))));
  if(value[0]!==6n || value[1]!==16n) throw Error('incorrect 73-Weyl average');
  console.log(gamma.map(String),value.map(String));
}
