// Run with node from this scripts directory. The previous certificate supplies B.
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
const previous = readFileSync(new URL('./r136-isogeny-pencil.mjs',import.meta.url),'utf8');
const B = runInNewContext(previous + '\nB', {console:{log(){}}});
const C=B.map(([a,b])=>[a,-b]), n=34, monic=B.slice().reverse();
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
const bd=derivatives(B),cd=derivatives(C),invB=inverse(bd[0]);
const binomial=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]], f=[];
for(let i=0;i<=4;i++) {
  let v=cd[i];
  for(let j=1;j<=i;j++)v=sub(v,scale(multiply(bd[j],f[i-j]),binomial[i][j]));
  f.push(multiply(v,invB));
}
const u=realPoly([0,0,16,-16]),v=realPoly([0,12,-20]);
const du=realPoly([0,32,-48]),ddu=realPoly([32,-96]),dv=realPoly([12,-40]);
const lf=sum([multiply(u,f[2]),multiply(v,f[1])]);
const lf1=sum([multiply(u,f[3]),multiply(add(du,v),f[2]),multiply(dv,f[1])]);
const lf2=sum([multiply(u,f[4]),multiply(add(scale(du,2),v),f[3]),
  multiply(add(ddu,scale(dv,2)),f[2]),scale(f[1],-40)]);
const derivative4=sum([multiply(sub(scale(inverse(X),6),scalar(2)),lf),
  multiply(realPoly([-4,-4]),lf1),multiply(realPoly([0,16,-16]),lf2)]);
const doubleX=multiply(scale(multiply(X,pow2(sub(unit,X))),16),
  inverse(realPoly([1,4,6,4,1])));
const columns=[unit];
for(let j=1;j<n;j++)columns.push(multiply(columns[j-1],doubleX));
function doubleAction([vector,denominator]){
  const result=sum(vector.map(([a,b],k)=>scale(columns[k],a,b)));
  return normalize(result[0],result[1]*denominator);
}
function orbit(x) {
  const values=[];
  let v=x;
  for(let j=0;j<17;j++){values.push(v);v=doubleAction(v);}
  assertEqual(v,x,'incorrect doubling orbit');
  return values;
}
function quadraticTrace([vector,denominator]) {
  let trace=zero,v=vector;
  for(let i=0;i<n;i++) {trace=addG(trace,v[i]);v=reduce([zero,...v]);}
  return normalize(scalar(...trace)[0],denominator*17n);
}
function signedSum(v) {
  const half=sum(orbit(v));
  return scale(sub(scale(half,2),quadraticTrace(half)),4);
}
const jet=signedSum(derivative4), second=signedSum(pow2(f[0]));
assertEqual(pow2(jet),scale(scalar(-11,4),32640n**2n),'fourth jet');
assertEqual(scale(second,32640),scale(jet,4),'second old moment');
const oldOrbit=orbit(f[0]),halfProduct=oldOrbit.reduce(multiply,unit);
assertEqual(scale(halfProduct,512),scalar(1,-1),'old endpoint');
const fullTrace=add(unit,scale(quadraticTrace(sum(oldOrbit)),4));
assertEqual(fullTrace,scalar(-11,4),'old trace');
console.log('Exact old denominator, invariant trace, endpoint and second moment accepted.');
