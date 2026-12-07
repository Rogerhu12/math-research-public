// Positive upper-endpoint arithmetic, rounded out at every Q160 product/division.
const S = 1n << 160n;
const ceil = (a,b) => (a+b-1n)/b;
function dec(s) {
  const [a,b=''] = String(s).split('.');
  return ceil(BigInt(a+b)*S,10n**BigInt(b.length));
}
const mul = (a,b) => ceil(a*b,S);
const div = (a,b) => ceil(a*S,b);
const scale = (v,c) => v.map(a=>mul(a,c));
const tup = (a,b=0,c=0,r=0) => [a,b,c,r].map(dec);
const sum = (a,b) => a.map((x,i)=>x+b[i]);
const d=dec('.0000003'), root=dec('.000547723'); // upper sqrt(d)
const poly = a => a[0]+mul(d,a[1]+mul(root,a[2]));
const mag = a => poly(a)+mul(mul(d,d),a[3]);
function product(a,b) {
  return [mul(a[0],b[0]),mul(a[0],b[1])+mul(a[1],b[0]),
    mul(a[0],b[2])+mul(a[2],b[0]),
    mul(a[3],poly(b))+mul(mag(a),b[3])+mul(a[1]+mul(root,a[2]),b[1]+mul(root,b[2]))];
}
function reciprocal(a,n,den) {
  // The known lower bound is the exact rational n/den.
  const w=div(dec(den),dec(n)), w2=mul(w,w);
  const slope=a[1]+mul(root,a[2])+mul(d,a[3]);
  return [w,mul(a[1],w2),mul(a[2],w2),mul(w2,a[3]+mul(w,mul(slope,slope)))];
}
const sq=a=>product(a,a);
const rho=tup(10,310000,50000000,200000000000);
const mu=tup(6,50,0,2000), im=reciprocal(mu,14,10);
const a=product(rho,mu).map((v,i)=>div(mul(v,dec([2,2,1,2][i])),dec([3,5,3,7][i])));
const dq=tup(22,36000,0,19);
const p1=scale(product(sq(dq),product(sq(sq(im)),im)),dec('.3125'));
const p2=scale(product(tup(0,36000+31000*22,0,38+26100000000*22+31000*36000),product(sq(im),im)),dec('.25'));
const p3=[0n,0n,0n,div(mul(dec(24800000000),dec(10)),dec(14))];
const bore=product(sum(sum(p1,p2),p3),reciprocal(rho,16,100));
const pole=scale(product(product(rho,mu),sq(reciprocal(a,49,100))),div(dec(5),dec(36)));
const collar=bore[3]+pole[3]+mul(d,dec(6000));  // t^3 times regular cosecant
if(collar>=dec(1900000000000000)) throw Error('collar');
const X=mul(mul(dec('1.89'),dec('1.89')),dec('1847.842')),Y=mul(dec('1.89'),dec(9350));
const eps=dec('.000000000011');
function chain(power) {
  const k1=32n*(1n<<BigInt(power))/100n-45000n,k2=32n*k1/100n-45000n;
  const s=ceil(S,3n*k1),t=ceil(S,3n*k2);
  return {g:[S,mul(X,s),mul(mul(X,s),mul(X,t))],e:[0n,eps,mul(eps,mul(X,S+s))]};
}
function repeated(left,right) {
  const a=chain(left),b=chain(right),fac=[2,6,24,120];
  let sum=0n;
  for(const [i,[m,n]] of [[1,0],[1,1],[2,1],[2,2]].entries()){
    const ordered=ceil(mul(a.g[m],b.g[n]),BigInt(fac[i]));
    sum+=mul(X,ordered+mul(a.e[m],b.g[n])+mul(a.g[m],b.e[n])+mul(a.e[m],b.e[n]));
  }
  sum+=mul(130n*mul(Y,Y),mul(ceil(a.g[2],2n)+a.e[2],ceil(b.g[2],2n)+b.e[2]));
  return ceil(2n*mul(mul(dec('1.000001'),dec('1.000001')),sum),3n);
}
const pairs=[[20,20,834],[21,20,'125.106'],[21,21,'24.602']];
for(const [l,r,lim] of pairs) if(repeated(l,r)>=dec(lim)) throw Error('ordered wave');
const readable=x=>Number(ceil(x*1000000n,S))/1e6;
console.log(JSON.stringify({collar:readable(collar),repeated:pairs.map(([l,r])=>readable(repeated(l,r)))}));

function edgeChain(power) {
  const [m1,m2]=({19:[42500,33000],20:[44500,34600],21:[45900,36400]})[power].map(BigInt);
  function cutoff(j,m) {
    const k1=j*47n/125n-m,k2=(j-m)*25n/78n;
    return k1<k2?k1:k2;
  }
  function leakage(m) {
    const a=m*31n*S/20000n;
    let term=S,lower=S;
    for(let k=1n;k<=160n;k++){term=term*a/(S*k);lower+=term;}
    return ceil(18000000000000000000n*S*S,lower);
  }
  const k1=cutoff(1n<<BigInt(power),m1),k2=cutoff(k1,m2);
  const s=ceil(S,3n*k1),t=ceil(S,3n*k2),e1=leakage(m1);
  return {g:[S,mul(X,s),mul(mul(X,s),mul(X,t))],e:[0n,e1,mul(X,e1)+mul(mul(X,s),leakage(m2))]};
}
function asymmetric(left,right) {
  const a=edgeChain(left),b=edgeChain(right),fac=[2,6,24,120];
  let sum=0n;
  for(const [i,[m,n]] of [[1,0],[1,1],[2,1],[2,2]].entries()){
    const ordered=ceil(mul(a.g[m],b.g[n]),BigInt(fac[i]));
    sum+=mul(X,ordered+mul(a.e[m],b.g[n])+mul(a.g[m],b.e[n])+mul(a.e[m],b.e[n]));
  }
  sum+=mul(130n*mul(Y,Y),mul(ceil(a.g[2],2n)+a.e[2],ceil(b.g[2],2n)+b.e[2]));
  return ceil(2n*mul(mul(dec('1.000001'),dec('1.000001')),sum),3n);
}

const laterPairs=[[19,19,11258],[20,19,1546],[21,19,331],[20,20,224],[21,20,52],[21,21,17]];
for(const [l,r,limit] of laterPairs)if(asymmetric(l,r)>=dec(limit))throw Error('asymmetric ordered wave');
console.log(JSON.stringify({asymmetric:laterPairs.map(([l,r])=>readable(asymmetric(l,r)))}));
