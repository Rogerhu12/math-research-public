'use strict';
// Exact whole-domain polynomial certificate; no floating-point geometry or sampling.
// Astra-new-mechanism-4fe8b2c7-20261202, 2026-12-06.
function polyTools(){
 const key=e=>e.join(","), exp=k=>k.split(",").map(Number);
 const c=n=>new Map([["0,0,0",BigInt(n)]]);
 const mon=(n,e)=>new Map([[key(e),BigInt(n)]]);
 const add=(...ps)=>{let q=new Map();for(const p of ps)for(const[k,a]of p)q.set(k,(q.get(k)||0n)+a);return new Map([...q].filter(x=>x[1]));};
 const mul=(p,q)=>{let o=new Map();for(const[k,a]of p)for(const[l,b]of q){let e=exp(k).map((v,i)=>v+exp(l)[i]),s=key(e);o.set(s,(o.get(s)||0n)+a*b);}return new Map([...o].filter(x=>x[1]));};
 const scale=(p,a)=>new Map([...p].map(([k,b])=>[k,b*BigInt(a)]));
 const sq=p=>mul(p,p);
 const binom=(n,k)=>{if(k<0||k>n)return 0n;let b=1n;for(let j=1;j<=k;j++)b=b*BigInt(n+1-j)/BigInt(j);return b;};
 const gcd=(a,b)=>b?gcd(b,a%b):a, lcm=(a,b)=>a/gcd(a,b)*b;
 const bern=(p,ds)=>{let L=ds.map(n=>{let z=1n;for(let k=0;k<=n;k++)z=lcm(z,binom(n,k));return z;});let D=L.reduce((a,b)=>a*b,1n),o=[];
 for(let i=0;i<=ds[0];i++)for(let j=0;j<=ds[1];j++)for(let k=0;k<=ds[2];k++){
 const ii=[i,j,k];let z=0n;
 for(const[e,a]of p){const ee=exp(e);if(ee.some((v,n)=>v>ii[n]))continue;
 let m=1n;for(let n=0;n<3;n++)m*=binom(ii[n],ee[n])*L[n]/binom(ds[n],ee[n]);z+=a*m;}
 o.push({i:ii,z});
 }return {den:D,coeffs:o};};
 return{c,mon,add,mul,scale,sq,bern,exp};
}
function verifyOptimalEnneperDisk(){
 const {c,mon,add,mul,scale,sq,bern,exp}=polyTools();
 const v=mon(1,[1,0,0]), t=mon(1,[0,1,0]), y=mon(1,[0,0,1]);
 const vt=mul(v,t), vtt=mul(v,sq(t)), vy=mul(v,y);
 const L=add(c(3),scale(v,6),scale(vt,-12),scale(vtt,4),scale(y,6),scale(vy,-6));
 const Q=add(sq(L),scale(mul(sq(vt),sq(add(c(1),scale(t,-1)))),48));
 const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
 const splitT=arr=>{
  const out=[[],[]];
  for(let i=0;i<=4;i++)for(let k=0;k<=4;k++){
   let a=arr.filter(x=>x.i[0]===i&&x.i[2]===k).sort((a,b)=>a.i[1]-b.i[1]).map(x=>x.z);
   if(a.length!==9)throw Error("Missing Bernstein coefficient");
   let left=[a[0]*256n],right=[a[8]*256n],factor=256n;
   for(let j=1;j<=8;j++){
    a=a.slice(0,-1).map((z,l)=>z+a[l+1]);factor/=2n;
    left.push(a[0]*factor);right.push(a[a.length-1]*factor);
   }
   for(let j=0;j<=8;j++){out[0].push({i:[i,j,k],z:left[j]});out[1].push({i:[i,j,k],z:right[8-j]});}
  }return out;
 };
 const certificates=[];
 for(const sign of [-1,1]){
  const mu=sign===1?add(c(1),scale(v,2),scale(vt,-8),scale(vtt,8),scale(y,2),scale(vy,-2)):add(c(1),scale(v,2),scale(y,2),scale(vy,-2));
  const B=add(L,scale(vt,-4*sign),scale(vtt,4*sign));
  const P=add(mul(sq(mu),Q),scale(mul(mu,B),-3),scale(y,-6),scale(vy,6));
  for(const[k,z]of P)if(exp(k).some((e,j)=>e>[4,8,4][j]))throw Error("Degree exceeded");
  const bernstein=bern(P,[4,8,4]);
  const cells=sign===-1?[{lo:"0",hi:"1",den:bernstein.den,a:bernstein.coeffs}]:
   splitT(bernstein.coeffs).map((a,j)=>({lo:j===0?"0":"1/2",hi:j===0?"1/2":"1",den:bernstein.den*256n,a}));
  for(const cell of cells){
   if(cell.a.length!==225||cell.a.some(x=>x.z<0n))throw Error("Negative or missing coefficient");
   const common=cell.a.reduce((q,x)=>gcd(q,x.z),cell.den);
   const a=cell.a.map(x=>({index:x.i,numerator:(x.z/common).toString()}));
   const minima=[];
   for(let j=0;j<=8;j++){
    const row=[];for(let i=0;i<=4;i++){
     const xs=cell.a.filter(x=>x.i[0]===i&&x.i[1]===j);
     row.push((xs.reduce((m,x)=>x.z<m?x.z:m,xs[0].z)/common).toString());
    }minima.push(row);
   }
   certificates.push({sign_of_a:sign,t_interval:[cell.lo,cell.hi],multidegree:[4,8,4],denominator:(cell.den/common).toString(),negative_count:0,zero_count:cell.a.filter(x=>x.z===0n).length,min_y_numerators_by_t_then_v:minima,coefficients:a});
  }
 }
 return{
  statement:"For C>0 and |z|,|zeta|<=sqrt(2), |F(zeta)-F(z)|^2 >= C |N(z).(F(zeta)-F(z))|. The ordinary open normal strip |s|<C/2 is regular and injective. This is not a boundary-normal-cone reach certificate or a closed-completion certificate.",
  exact_integer_arithmetic:true,total_bernstein_coefficients:675,
  original_polynomial:"P=mu^2*(L^2+48*v^2*t^2*(1-t)^2)-3*mu*(L-4*sign*v*t*(1-t))-6*(1-v)*y",
  L:"3+6*v-12*v*t+4*v*t^2+6*(1-v)*y",
  mu_positive_a:"1+2*v*(1-2*t)^2+2*(1-v)*y",
  mu_negative_a:"1+2*v+2*(1-v)*y",
  change_of_variables:"v=(|a|+h)^2/2, t=h/(|a|+h), y=b^2/(2*(1-v)); choose any y at v=1, where b=0",
  certificates
 };
}
if (typeof module !== 'undefined' && require.main === module) {
  const result=verifyOptimalEnneperDisk();
  console.log(JSON.stringify(result,null,2));
}
