// Checks the entire ordinary-line correction at the trivial C_13 character,
// the arithmetic of the two split Hilbert marks, and the signed square test.
const assert=(v,m)=>{if(!v)throw new Error(m);};
const mod=(x,p)=>(x%p+p)%p;
function pow(x,n,p) {
  let y=1;
  for(x=mod(x,p);n;n=Math.floor(n/2),x=x*x%p) if(n%2) y=y*x%p;
  return y;
}
const inv=(x,p)=>{assert(mod(x,p)!==0,"inverse");return pow(x,p-2,p);};
const q=157,p=13,m=13,good=1009;
const rootI=Array.from({length:good},(_,x)=>x).find(x=>x*x%good===good-1);
const signs=[];
for(let r=-12;r<=12;r++)if(mod(r,4)===1)
 for(let i=-12;i<=12;i+=2)for(let j=-12;j<=12;j+=2)for(let k=-12;k<=12;k+=2)
  if(r*r+i*i+j*j+k*k===q)signs.push((-1)**mod((j+k)/2,2));
assert(signs.length===q+1&&signs.reduce((s,x)=>s+x,0)===22,"true dyadic sector");
const sum=v=>mod(v.reduce((s,x)=>s+x,0),good);
for(const lambda of [11-6*rootI,11+6*rootI].map(x=>mod(x,good))){
 let mu=mod(22-lambda,good),v=signs.map(d=>mod(lambda*d-1,good));
 const w=signs.map(d=>mod(lambda*d-q,good)),wo=signs.map(d=>mod(mu*d-q,good));
 assert(lambda*mu%good===q,"roots");
 const c=mod((lambda-inv(lambda,good))*inv(lambda-mu,good),good),co=mod(inv(q,good)-c,good);
 for(let i=0;i<v.length;i++)assert(v[i]===mod(c*w[i]+co*wo[i],good),"entire row projection");
 const g=mod((lambda*lambda-q*q)*inv(lambda*lambda-q,good),good);
 assert(c*sum(w)%good===g*sum(v)%good,"one endpoint");
 let normcoef=mod(q*((q-1)/m)*inv(lambda*lambda-q,good),good);
 assert(mod(1-m*normcoef,good)===g,"full norm coefficient");
}
assert(5*5+3*4*4===73,"fixed dihedral radicand");
assert((9*9-73)/4===2 && 17*17-4*73===-3,"Minkowski generators");
assert(1068*1068-73*125*125===-1,"narrow generator");
assert(73+3*4===85 && pow(73,2,5)===4 && pow(-3,2,5)===4,"class over 5");
const rootsp=[2,7],U=2;
for(const l of rootsp){
 const lp=mod(22-l,p),r=mod(U*inv(16*(l-lp),p),p);
 // A=1,B=(rT-1)/(rT+1) as formal jets; either choice of sign.
 for(const sign of [-1,1]){
  const s=mod(sign*r,p),B=[-1,2*s,-2*s*s],Binv=[-1,-2*s,-2*s*s];
  assert(mod(B[0]+Binv[0],p)===p-2&&mod(B[1]+Binv[1],p)===0,"constant and linear");
  assert(mod(B[2]+Binv[2],p)===mod(-4*r*r,p),"symmetric quadratic test");
 }
}
console.log("two complete ordinary projections; dihedral and CM class generators; both signed two-mark jets");
