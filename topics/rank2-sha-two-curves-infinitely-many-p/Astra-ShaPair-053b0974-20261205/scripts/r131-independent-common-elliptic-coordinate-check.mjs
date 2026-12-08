// Exact BigInt verification for supplement 131; no external dependencies.
function checkCommonEllipticCoordinate(){
 const p=157n,d=219n,mod=a=>{a%=p;return a<0n?a+p:a;};
 const pow=(a,n)=>{let r=1n;a=mod(a);for(;n;n>>=1n,a=mod(a*a))if(n&1n)r=mod(r*a);return r;};
 const inv=a=>{if(!mod(a))throw Error("zero field denominator");return pow(a,p-2n);};
 const sqrt=a=>{a=mod(a);if(a===0n)return 0n;if(pow(a,(p-1n)/2n)!==1n)return null;let x=pow(a,(p+3n)/8n);if(mod(x*x)!==a)x=mod(x*pow(2n,(p-1n)/4n));if(mod(x*x)!==a)throw Error("sqrt failure");return x;};
 const F=(a,b=0n)=>[mod(BigInt(a)),mod(BigInt(b))],add=(x,y)=>F(x[0]+y[0],x[1]+y[1]),neg=x=>F(-x[0],-x[1]),sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>F(x[0]*y[0]+2n*x[1]*y[1],x[0]*y[1]+x[1]*y[0]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],zero=x=>x[0]===0n&&x[1]===0n;
 const fi=x=>{const c=inv(x[0]*x[0]-2n*x[1]*x[1]);return F(x[0]*c,-x[1]*c);},div=(x,y)=>mul(x,fi(y)),sq=x=>mul(x,x);
 const fsqrt=x=>{if(zero(x))return F(0n);if(x[1]===0n){const c=sqrt(x[0]);if(c!==null)return F(c);const b=sqrt(mod(x[0]*inv(2n)));if(b!==null)return F(0n,b);return null;}const norm=sqrt(mod(x[0]*x[0]-2n*x[1]*x[1]));if(norm===null)return null;for(const n of[norm,mod(-norm)]){const c=sqrt(mod((x[0]+n)*inv(2n)));if(c!==null&&c!==0n){const y=F(c,mod(x[1]*inv(2n*c)));if(eq(sq(y),x))return y;}}return null;};

 const check=(v,m)=>{if(!v)throw Error(m);},bar=x=>F(x[0],-x[1]),norm=x=>mod(x[0]*x[0]-2n*x[1]*x[1]),key=x=>x.join(","),fp=(x,n)=>{let r=F(1);for(;n;n>>=1n,x=sq(x))if(n&1n)r=mul(r,x);return r;};
 const prod=a=>a.reduce(mul,F(1)),chi=a=>{a=mod(a);return a===0n?0n:pow(a,(p-1n)/2n)===1n?1n:-1n;};
 const ip=F(28),ss=fsqrt(F(-d)),root73=fsqrt(F(73));check(ss&&root73,"fixed quadratic fields");
 const xi=div(F(12),ss),delta=div(mul(F(13),ip),root73),vartheta=div(add(F(65),mul(F(96),ip)),mul(F(11),root73));
 const xroots=[],allPoints=[],seen=new Set();
 let e1order=1;
 for(let x=0n;x<p;x++){
  const y0=sqrt(x*x*x-x);if(y0===null)continue;
  const ys=y0===0n?[F(0)]:[F(y0),F(-y0)];
  e1order+=ys.length;
  const X0=fsqrt(F(x)),r=fsqrt(F(x*x-1n));check(X0&&r,"isogeny roots lie in quadratic field");
  const Xs=zero(X0)?[X0]:[X0,neg(X0)],Us=[add(F(2n*x),mul(F(2),r)),sub(F(2n*x),mul(F(2),r))];
  for(const yy of ys){
   let fibres=0;const local=new Set();
   for(const X of Xs)for(const U of Us){
    const V=mul(F(2),mul(X,U)),pk=key(U)+";"+key(V);
    if(local.has(pk))continue;local.add(pk);
    const py=div(mul(X,sub(U,div(F(4),U))),F(4));
    if(!eq(py,yy))continue;
    check(eq(sq(V),add(mul(sq(U),U),mul(F(4),U))),"E1 prime equation");
    check(eq(sq(X),F(x)),"isogeny abscissa");
    const translate=[div(F(4),U),neg(div(mul(F(4),V),sq(U)))];
    check((eq(bar(U),U)&&eq(bar(V),V))||(eq(bar(U),translate[0])&&eq(bar(V),translate[1])),"Frobenius lift condition");
    check(!seen.has(pk),"disjoint original fibres");seen.add(pk);
    xroots.push(X);allPoints.push([U,V]);fibres++;
   }
   check(fibres===2,"complete degree two fibre");
  }
 }
 check(e1order===136&&xroots.length===270,"whole target degree");
 const direct=e=>prod(xroots.map(x=>sub(e,x))),expected=[26n,73n,96n],tests=[xi,delta,vartheta],L=tests.map(direct);
 check(L.every((v,i)=>eq(v,F(expected[i]))),"actual three polynomial readings");
 const charRoots=[];
 for(let x=0n;x<p;x++){
  const xr=F(x),xt=mul(ss,F(x));
  const cr=chi(sub(sq(sq(xr)),F(1))[0]),ct=chi(sub(sq(sq(xt)),F(1))[0]);
  for(let j=0n;j<1n+cr;j++)charRoots.push(xr);
  for(let j=0n;j<1n-ct;j++)charRoots.push(xt);
 }
 const counts=aa=>{const m=new Map();for(const z of aa)m.set(key(z),(m.get(key(z))||0)+1);return [...m].sort((a,b)=>a[0].localeCompare(b[0]));};
 check(JSON.stringify(counts(charRoots))===JSON.stringify(counts(xroots)),"complete quartic multiplicities");
 const read=neg(mul(fp(F(d),135n),div(mul(L[0],L[1]),L[2])));
 check(eq(read,F(52))&&eq(read,F(113n*113n)),"full chord square and minus sign");
 const eta=div(mul(F(4),sub(F(21),ss)),F(11)),oldX=[],rprods=[F(1),F(1),F(1)];
 const B=x=>sub(add(sub(fp(x,p+1n),mul(div(F(14),mul(F(3),ss)),fp(x,p))),mul(div(F(14),mul(F(3),ss)),x)),div(F(146),mul(F(3),sq(ss))));
 for(let a=0n;a<p;a++)for(let b=0n;b<p;b++){
  const y=F(a,b);if(norm(y)!==mod(-72n))continue;
  const X=div(mul(F(12),sub(y,F(1))),mul(ss,sub(y,F(12))));
  check(zero(B(X)),"old Frobenius polynomial");
  check(!eq(bar(X),X)&&!eq(bar(X),neg(X)),"old support disjoint from both target lines");
  const left=[mod(11n*inv(24n*73n)*norm(sub(y,eta))),mod(11n*inv(24n*73n)*norm(sub(y,bar(eta)))),mod(inv(73n)*norm(sub(y,F(1))))];
  const denominator=inv(norm(sub(mul(ss,X),F(12))));
  const right=[mod(66n*norm(sub(X,F(1)))*denominator),mod(66n*norm(add(X,F(1)))*denominator),mod(363n*norm(X)*denominator)];
  check(left.every((r,i)=>r===right[i]&&r!==0n),"all physical four-mark values");
  left.forEach((r,i)=>rprods[i]=mul(rprods[i],F(r)));oldX.push(X);
 }
 check(oldX.length===158&&new Set(oldX.map(key)).size===158,"whole original moving support");
 check(rprods.every(r=>eq(r,F(1))),"three whole uncoloured products");
 const lhs=prod(oldX.map(direct)),rhs=prod(charRoots.map(x=>{
  const actual=B(x);
  const slice=eq(bar(x),x)?add(sq(x),F(2n*inv(9n))):sub(add(neg(sq(x)),div(mul(F(28),x),mul(F(3),ss))),div(F(146),mul(F(3),sq(ss))));
  check(eq(actual,slice)&&!zero(slice),"cross resultant fixed quadratics");
  return slice;
 }));
 check(eq(lhs,rhs),"complete cross resultant");
 check(eq(B(F(0)),F(2n*inv(9n)))&&eq(B(F(1)),F(11n*inv(9n)))&&eq(B(xi),F(242n*inv(657n))),"three old marked tests");
 return {q:p.toString(),i:"28",targetOrder:e1order,liftedTargetOrder:xroots.length+2,oldLines:oldX.length,L:L.map(x=>x[0].toString()),AminusSquare:read[0].toString(),crossResultant:lhs.map(x=>x.toString()),checks:["all two-isogeny fibres and equations","complete rational or translated-Frobenius lift condition","all quartic-character multiplicities including 0 and two-torsion","three actual polynomial tests and the tame minus sign","all original norm-torus points and marked constants","whole disjoint original and target supports","complete cross-resultant without deleted terms"]};
}
console.log(JSON.stringify(checkCommonEllipticCoordinate(),null,2));
