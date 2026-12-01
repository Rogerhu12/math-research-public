'use strict';

// Closed intervals with integer endpoints in units of 2^-128. These
// operations have the same implementation as the R444 marked-rim proof.
const S=1n<<128n;
function floor(a,b) {
  if (b<=0n) throw Error('nonpositive denominator');
  return a<0n && a%b ? a/b-1n : a/b;
}
const rat=(a,b=1n)=>[floor(BigInt(a)*S,BigInt(b)),-floor(-BigInt(a)*S,BigInt(b))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
const low=a=>a.reduce((x,y)=>x<y?x:y), high=a=>a.reduce((x,y)=>x>y?x:y);
function mul(a,b) {
  const t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  return [floor(low(t),S),-floor(-high(t),S)];
}
function div(a,b) {
  if (b[0]<=0n) throw Error('interval contains nonpositive denominator');
  return mul(a,[floor(S*S,b[1]),-floor(-S*S,b[0])]);
}
function sq(a) {
  const m=a[0]<=0n && a[1]>=0n ? 0n : low([a[0]*a[0],a[1]*a[1]]);
  return [floor(m,S),-floor(-high([a[0]*a[0],a[1]*a[1]]),S)];
}
function root(a) {
  if(a<0n) throw Error('negative square root');
  if(a<2n)return a;
  let x=1n<<BigInt(Math.ceil(a.toString(2).length/2));
  for(;;){const y=(x+a/x)>>1n;if(y>=x)return x;x=y;}
}
function sqrt(a) {
  const l=root(a[0]*S),h=root(a[1]*S);
  return [l,h*h===a[1]*S?h:h+1n];
}
function real(x) {
  const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);
  const w=v.getBigUint64(0),e=Number((w>>52n)&2047n);
  if(e===2047)throw Error('nonfinite coefficient');
  let m=(w&((1n<<52n)-1n))|(e?1n<<52n:0n);
  if(w>>63n)m=-m;
  const h=(e||1)-1023-52;
  return h>=0?rat(m<<BigInt(h)):rat(m,1n<<BigInt(-h));
}
const norm=x=>x.reduce((a,y)=>add(a,sq(y)),rat(0));
const dot=(x,y)=>x.reduce((a,v,i)=>add(a,mul(v,y[i])),rat(0));
const scale=(x,k)=>x.map(a=>mul(a,k));
const plus=(x,y)=>x.map((v,i)=>add(v,y[i]));
const minus=(x,y)=>x.map((v,i)=>sub(v,y[i]));

function horner(coefficients,x) {
  let value=rat(0);
  for(let i=coefficients.length-1;i>=0;i--)value=add(coefficients[i],mul(value,x));
  return value;
}
module.exports={S,floor,rat,real,neg,add,sub,mul,div,sq,root,sqrt,dot,norm,plus,minus,scale,horner};
