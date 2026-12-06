for(const [ell,d] of [[137,[11n,-4n]],[73,[3n,-8n]]]){const n=(ell-1)/4,limit=ell-1;const data=(()=>{function bc(n,k){if(k<0||k>n)return 0n;let v=1n;for(let j=0;j<k;j++)v=v*BigInt(n-j)/BigInt(j+1);return v;}
const U=Array(limit+1).fill(0n),R=Array(limit+2).fill(0n),V=Array(limit+1).fill(0n);U[0]=1n;
for(let n=0;n<limit;n++){R[n+2]=(n===0?2n:0n)-6n*Array.from({length:n+1},(_,j)=>bc(n,j)*R[j]*R[n-j]).reduce((a,b)=>a+b,0n);V[n+1]=R[n];for(let j=0;j<=n;j++)U[n+1]+=bc(n,j)*V[j]*U[n-j];}
function dot(a,b){let result=Array(limit+1).fill(0n);for(let i=0;i<a.length&&i<=limit;i++)if(a[i])for(let j=0;j<b.length&&i+j<=limit;j++)if(b[j])result[i+j]+=bc(i+j,i)*a[i]*b[j];return result;}
let power=[1n];for(let i=0;i<ell;i++)power=dot(power,U);
const Xjet=dot(R,R), target=U.map((u,n)=>{let x=1n,y=0n;for(let j=0;j<n;j++)[x,y]=[d[0]*x-d[1]*y,d[1]*x+d[0]*y];return [u*x,u*y];}),D=[];
for(let j=0;j<=(ell-1)/4;j++){const k=4*j,b=target[k].map(x=>{if(x%power[k])throw Error('nonintegral polynomial');return x/power[k];});D.push(b);for(let i=k;i<=limit;i++)target[i]=target[i].map((x,h)=>x-b[h]*power[i]);power=dot(power,Xjet);}
if(target.some(row=>row.some(x=>x)))throw Error('division polynomial mismatch');
const monic=D.slice().reverse();const zero=[0n,0n], one=[1n,0n];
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
const sum=terms=>terms.reduce(add,nil);
const pow2=x=>multiply(x,x);
function assertEqual(x,y,label) {
  if(sub(x,y)[0].some(nonzero))throw Error(label);
}
function derivatives(poly) {
  let v=poly.slice();
  const result=[];
  for(let j=0;j<=4;j++) {
    result.push(polynomial(v));
    v=v.slice(1).map(([a,b],k)=>[a*BigInt(k+1),b*BigInt(k+1)]);
  }
  return result;
}
const r=multiply(polynomial(D.map(conj)),inverse(polynomial(D)));const lx=multiply(scale(X,-4),inverse(pow2(sub(unit,X)))); const evalP=(co)=>co.reduceRight((g,h)=>add(multiply(lx,g),scalar(...h)),nil);
const rl=multiply(evalP(D.map(conj)),inverse(evalP(D))); function count([vec,den]) {let tr=zero,v=vec;for(let i=0;i<n;i++){tr=addG(tr,v[i]);v=reduce([zero,...v]);}return exactDivideG(addG([den,0n],mulG([4n,0n],tr)),[den,0n]).map(String);}
return [count(r),count(multiply(r,rl))];})();const want=ell===137?[["-11","4"],["11","-4"]]:[["-3","8"],["-3","8"]];if(JSON.stringify(data)!==JSON.stringify(want))throw Error('incorrect old reference trace');console.log(ell,data);}