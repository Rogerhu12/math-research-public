'use strict';
// A polynomial center with a uniform absolute remainder on 0<=t<=1,
// |exp(2*i*theta)|=1. All enclosures use integer arithmetic on the 2^-240 grid.
// parity=1 means that every stored Laurent coefficient is multiplied by i.
const BITS=240n,SCALE=1n<<BITS;
const abs=x=>x<0n?-x:x;
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const ceil=(a,b)=>-floor(-a,b);
const nearest=(a,b)=>a<0n?-floor(-a+b/2n,b):floor(a+b/2n,b);
const BINOMIALS=[[1n]];
function choose(n,k){
 if(k<0||k>n)return 0n;
 while(BINOMIALS.length<=n){const last=BINOMIALS.at(-1),next=[1n];for(let j=1;j<last.length;j++)next.push(last[j-1]+last[j]);next.push(1n);BINOMIALS.push(next);}
 return BINOMIALS[n][k];
}

function binary64(x){
 if(!Number.isFinite(x))throw Error('Nonfinite polynomial datum');
 if(x===0)return [0n,1n];
 const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);
 const bits=v.getBigUint64(0),exponent=Number((bits>>52n)&2047n);
 let n=(bits&((1n<<52n)-1n))+(exponent?1n<<52n:0n);
 if(bits>>63n)n=-n;
 const e=(exponent?exponent-1023:-1022)-52;
 return e>=0?[n<<BigInt(e),1n]:[n,1n<<BigInt(-e)];
}

function pack(values,bits){
 const width=bits/4,base=1n<<BigInt(bits),words=[];let carry=0n;
 for(const v of values){let z=v+carry;carry=z<0n?-1n:0n;if(carry)z+=base;words.push(z.toString(16).padStart(width,'0'));}
 return BigInt('0x'+words.reverse().join(''))+carry*(1n<<BigInt(values.length*bits));
}

function unpack(z,bits,length){
 const sign=z<0n?-1n:1n,buf=abs(z).toString(16),width=bits/4,base=1n<<BigInt(bits),half=base/2n;
 if(buf.length>length*width)throw Error('Packed polynomial overflow');
 const out=[];let carry=0n;
 for(let j=0;j<length;j++){
  const end=buf.length-j*width;
  const v=(end>0?BigInt('0x'+buf.slice(Math.max(0,end-width),end)):0n)+carry;
  carry=v>=half?1n:0n;out.push(sign*(v-carry*base));
 }
 if(carry)throw Error('Unexpected final balanced-base carry');
 return out;
}

class Poly {
 constructor(degree,order,parity,coefficients,remainder=0n){
  if(!Number.isInteger(degree)||!Number.isInteger(order)||degree<0||order<0||![0,1].includes(parity)||coefficients.length!==(degree+1)*(2*order+1)||remainder<0n)
   throw Error('Invalid polynomial ball');
  const width=2*order+1;
  while(degree>0&&coefficients.slice(degree*width).every(x=>x===0n)){degree--;coefficients=coefficients.slice(0,(degree+1)*width);}
  this.degree=degree;this.order=order;this.parity=parity;this.a=coefficients;this.error=remainder;
  for(let j=0;j<=degree;j++){
   const middle=j*(2*order+1)+order;
   if(parity&&coefficients[middle]!==0n)throw Error('Nonzero odd constant Fourier coefficient');
   for(let k=1;k<=order;k++)if(coefficients[middle-k]!==BigInt(parity?-1:1)*coefficients[middle+k])
    throw Error('Laurent coefficients do not define the claimed real parity');
  }
  this.norm=coefficients.reduce((s,x)=>s+abs(x),0n);
  this.maximum=coefficients.reduce((s,x)=>abs(x)>s?abs(x):s,0n);
  Object.freeze(coefficients);Object.freeze(this);
 }
 get zero(){return this.norm===0n&&this.error===0n;}
}
const zero=(parity=0)=>new Poly(0,0,parity,[0n]);
function rational(n,d=1n){
 n=BigInt(n);d=BigInt(d);if(d===0n)throw Error('Zero scalar denominator');if(d<0n){n=-n;d=-d;}
 const x=n*SCALE,c=nearest(x,d),e=ceil(abs(x-c*d),d);
 return new Poly(0,0,0,[c],e);
}
function numeric(x){return rational(...binary64(x));}
function integer(x){return rational(BigInt(x));}
function negate(a){return new Poly(a.degree,a.order,a.parity,a.a.map(x=>-x),a.error);}
function add(a,b){
 if(a.zero)return b;if(b.zero)return a;
 if(a.parity!==b.parity)throw Error('Adding different Fourier parities');
 const degree=Math.max(a.degree,b.degree),order=Math.max(a.order,b.order),width=2*order+1,c=Array((degree+1)*width).fill(0n);
 for(const p of [a,b])for(let j=0;j<=p.degree;j++)for(let k=-p.order;k<=p.order;k++)c[j*width+k+order]+=p.a[j*(2*p.order+1)+k+p.order];
 return new Poly(degree,order,a.parity,c,a.error+b.error);
}
const sub=(a,b)=>add(a,negate(b));
function mul(a,b){
 if(a.zero||b.zero)return zero((a.parity+b.parity)%2);
 const degree=a.degree+b.degree,order=a.order+b.order,width=2*order+1,length=(degree+1)*width;
 const extra=ceil(a.norm*b.error+b.norm*a.error+a.error*b.error,SCALE);
 let product;
 if(a.degree===0&&a.order===0)product=b.a.map(x=>x*a.a[0]);
 else if(b.degree===0&&b.order===0)product=a.a.map(x=>x*b.a[0]);
 else {
  const terms=Math.min(a.a.length,b.a.length),bits=4*Math.ceil((a.maximum.toString(2).length+b.maximum.toString(2).length+Math.ceil(Math.log2(terms))+4)/4);
  const padded=p=>{
   const c=Array(p.degree*width+2*p.order+1).fill(0n);
   for(let j=0;j<=p.degree;j++)for(let k=0;k<=2*p.order;k++)c[j*width+k]=p.a[j*(2*p.order+1)+k];
   return c;
  };
  product=unpack(pack(padded(a),bits)*pack(padded(b),bits),bits,length);
 }
 const sign=a.parity&&b.parity?-1n:1n,c=[];let round=0n;
 for(const value of product){const exact=sign*value,z=nearest(exact,SCALE);c.push(z);round+=abs(exact-z*SCALE);}
 return new Poly(degree,order,(a.parity+b.parity)%2,c,extra+ceil(round,SCALE));
}

// Exact rational input coefficients, arranged in increasing radial degree and
// increasing Laurent frequency. Each item is [numerator,positive denominator].
// Optional inputErrors are certified absolute coefficient remainders on the
// same 2^-240 grid; remainder is a uniform function remainder, not differentiated.
function fromRationals(degree,order,parity,words,inputErrors=null,remainder=0n){
 const c=[];let e=BigInt(remainder);
 for(let j=0;j<words.length;j++){
  let [n,d]=words[j].map(BigInt);if(d<=0n)throw Error('Nonpositive coefficient denominator');
  const exact=n*SCALE,z=nearest(exact,d);c.push(z);e+=ceil(abs(exact-z*d),d)+(inputErrors?BigInt(inputErrors[j]):0n);
 }
 return new Poly(degree,order,parity,c,e);
}

// Differentiate exact rational coefficient data before enclosure. A uniform
// remainder alone never licenses taking a derivative of its center.
function differentiateInput(degree,order,parity,words,which){
 if(which==='radial'){
  if(degree===0)return {degree:0,order:0,parity,words:[[0n,1n]]};
  const width=2*order+1,z=[];
  for(let j=1;j<=degree;j++)for(let k=0;k<width;k++){const [n,d]=words[j*width+k];z.push([BigInt(j)*BigInt(n),BigInt(d)]);}
  return {degree:degree-1,order,parity,words:z};
 }
 if(which==='angle'){
  const z=[];
  for(let j=0;j<=degree;j++)for(let k=-order;k<=order;k++){
   const [n,d]=words[j*(2*order+1)+k+order];z.push([2n*BigInt(parity?-k:k)*BigInt(n),BigInt(d)]);
  }
  return {degree,order,parity:1-parity,words:z};
 }
 throw Error('Unknown exact input derivative');
}

const BERNSTEIN_WEIGHTS=new Map();
function bernsteinWeights(n){
 if(BERNSTEIN_WEIGHTS.has(n))return BERNSTEIN_WEIGHTS.get(n);
 let denominator=1n;for(let j=2;j<=n;j++)denominator*=BigInt(j);
 const rows=[];
 for(let i=0;i<=n;i++){
  const row=[denominator];
  // W_ij = (i)_j (n-j)!, so W_ij/n! = choose(i,j)/choose(n,j).
  for(let j=0;j<i;j++)row.push(row[j]*BigInt(i-j)/BigInt(n-j));
  rows.push(row);
 }
 const result={denominator,rows};BERNSTEIN_WEIGHTS.set(n,result);return result;
}
function bernsteinRows(p,k){
 const width=2*p.order+1,{denominator,rows}=bernsteinWeights(p.degree),lo=[],hi=[];
 for(const row of rows){let sum=0n;for(let j=0;j<row.length;j++)sum+=p.a[j*width+k+p.order]*row[j];lo.push(floor(sum,denominator));hi.push(ceil(sum,denominator));}
 return [lo,hi];
}
function bernsteinColumn(p,k){
 const [lo,hi]=bernsteinRows(p,k);
 return [lo.reduce((a,b)=>a<b?a:b),hi.reduce((a,b)=>a>b?a:b)];
}
function bound(p){
 const sums=Array(p.degree+1).fill(p.error);
 for(let k=0;k<=p.order;k++){
  const [lo,hi]=bernsteinRows(p,k),factor=k?2n:1n;
  for(let j=0;j<sums.length;j++)sums[j]+=factor*(abs(lo[j])>abs(hi[j])?abs(lo[j]):abs(hi[j]));
 }
 return sums.reduce((a,b)=>a>b?a:b);
}
function range(p){
 if(p.parity) {const b=bound(p);return [-b,b];}
 const [lo,hi]=bernsteinRows(p,0),rest=Array(p.degree+1).fill(p.error);
 for(let k=1;k<=p.order;k++){
  const [a,b]=bernsteinRows(p,k);
  for(let j=0;j<rest.length;j++)rest[j]+=2n*(abs(a[j])>abs(b[j])?abs(a[j]):abs(b[j]));
 }
 return [lo.map((x,j)=>x-rest[j]).reduce((a,b)=>a<b?a:b),hi.map((x,j)=>x+rest[j]).reduce((a,b)=>a>b?a:b)];
}
function endpoint(p,t){
 if(t!==0&&t!==1)throw Error('Endpoint must be zero or one');
 const width=2*p.order+1,c=Array(width).fill(0n);
 for(let j=0;j<=(t?p.degree:0);j++)for(let k=0;k<width;k++)c[k]+=p.a[j*width+k];
 return new Poly(0,p.order,p.parity,c,p.error);
}

function sqrtUpInteger(n){
 if(n<0n)throw Error('Negative square root');if(n===0n)return 0n;
 let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 while(true){const z=(x+n/x)/2n;if(z>=x)break;x=z;}
 return x*x===n?x:x+1n;
}
function normUp(v){return sqrtUpInteger(v.reduce((s,x)=>s+x*x,0n));}
function quotientUp(a,b){if(a<0n||b<=0n)throw Error('Invalid positive quotient');return ceil(a*SCALE,b);}
function productUp(a,b){if(a<0n||b<0n)throw Error('Invalid positive product');return ceil(a*b,SCALE);}
function decimalUp(a,digits=16){const ten=10n**BigInt(digits),z=ceil(a*ten,SCALE),s=z.toString().padStart(digits+1,'0');return s.slice(0,-digits)+'.'+s.slice(-digits);}

module.exports={BITS,SCALE,Poly,zero,rational,numeric,integer,binary64,fromRationals,differentiateInput,
 add,sub,mul,negate,bernsteinColumn,bound,range,endpoint,normUp,quotientUp,productUp,decimalUp,
 arithmetic:{add,sub,mul},floor,ceil,abs};
