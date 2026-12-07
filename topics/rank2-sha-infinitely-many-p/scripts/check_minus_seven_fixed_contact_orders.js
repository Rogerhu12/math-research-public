"use strict";

// Exact coset and homogeneous-polynomial arithmetic for the weight-four symbol.
function matrices(D,sign){
const N=49,n=168, row=()=>Array(n).fill(0);
const mul=(g,h)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]];
const adj=g=>[g[3],-g[1],-g[2],g[0]];
const transform=(p,g)=>{const [m,n,r]=p,[a,b,c,d]=g;return [m*a*a+n*a*c+r*c*c,2*m*a*b+n*(a*d+b*c)+2*r*c*d,m*b*b+n*b*d+r*d*d]};
const mod=x=>(x%49+49)%49;const inv=Array.from({length:49},(_,x)=>Array.from({length:49},(_,y)=>y).find(y=>x*y%49===1));const idx=g=>g[3]%7?mod(g[2]*inv[mod(g[3])]):49+mod(g[3]*inv[mod(g[2])])/7;
const add=(r,g,P,e=1)=>{const j=idx(g)*3;for(let k=0;k<3;k++)r[j+k]+=e*P[k]};
const gs=[...Array.from({length:49},(_,k)=>[1,0,k,1]),...Array.from({length:7},(_,k)=>[0,-1,1,k*7])];
const polys=[[1,0,0],[0,1,0],[0,0,1]],S=[0,-1,1,0],U=[0,-1,1,-1],U2=mul(U,U);const rows=[];
for(const g of gs)for(const P of polys){let r=row();add(r,g,P);add(r,mul(g,S),transform(P,S));rows.push(r);r=row();add(r,g,P);add(r,mul(g,U),transform(P,U));add(r,mul(g,U2),transform(P,U2));rows.push(r)}
function arc(r,aa,bb,P,e){
if(!bb)return;if(bb<0){aa=-aa;bb=-bb}let u=[0,1],v=[1,0];while(bb){let k=Math.floor(aa/bb),t=aa-k*bb;aa=bb;bb=t;let w=[k*v[0]+u[0],k*v[1]+u[1]],g=[w[0],v[0],w[1],v[1]];if(g[0]*g[3]-g[1]*g[2]<0){g[0]=-g[0];g[2]=-g[2]}add(r,g,transform(P,g),e);u=v;v=w}}
const Hecke=[[2,0,0,1],[1,0,0,2],[1,1,0,2]];
for(const g of gs)for(const P of polys){let r=row();add(r,g,P,5);const abs=transform(P,adj(g));for(const h of Hecke){const H=mul(h,g),pp=transform(abs,adj(h));arc(r,H[1],H[3],pp,-1);arc(r,H[0],H[2],pp,1)}rows.push(r)}
const chrq=(a,q)=>{if(a%q===0)return 0;for(let i=1;i<=(q-1)/2;i++)if(i*i%q===a%q)return 1;return -1};
const twist=a=>{if(!a||!(a%2))return 0;const sgn8=(a%8===1||a%8===(sign<0?3:7))?1:-1;return (D===2024?chrq(a,11)*chrq(a,23):1)*sgn8};
let v=row();for(let a=0;a<D;a++){const chi=twist(a);if(chi)arc(v,a,D,[0,D,-a],-chi)}return {rows,v}
}
function reduce(D,sign,modulus=0){
const {rows,v}=matrices(D,sign),n=v.length;let base=[],piv=[];const q=BigInt(modulus);
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let r=a%b;a=b;b=r}return a};
function norm(r,s){if(q){for(let j=s;j<n;j++)r[j]%=q;return}let z=0n;for(let k=s;k<n;k++){z=gcd(z,r[k]);if(z===1n)break}if(z>1n)for(let k=s;k<n;k++)r[k]/=z}
function step(r,keep){r=r.map(BigInt);for(let i=0;i<n;i++){if(q)r[i]%=q;if(!r[i])continue;if(!base[i]){if(keep){base[i]=r;piv.push(i)}return false}const b=base[i],g=q?1n:gcd(b[i],r[i]),s=b[i]/g,t=r[i]/g;for(let j=i+1;j<n;j++)r[j]=s*r[j]-t*b[j];r[i]=0n;norm(r,i+1)}return true}
for(let k=0;k<rows.length;k++)step(rows[k],true);return{rank:piv.length,vanishes:step(v,false),max:Math.max(...v.map(Math.abs))}}

// Outward intervals for the two critical values of weights six and eight.
function interval(Dsign,r,cutoff=100000){
 if(![3,4].includes(r))throw Error("precision budget assumes weight 6 or 8");
 const half=new Array(cutoff+1).fill(0n);
 function table(modulus){
  const residues=Array(modulus).fill(-1);residues[0]=0;
  for(let t=1;t<modulus;t++)residues[t*t%modulus]=1;
  return residues;
 }
 const c7=table(7),c11=table(11),c23=table(23);
 const bound=Math.ceil(Math.sqrt(4*cutoff/7)), ab=Math.ceil(2*Math.sqrt(cutoff));
 for(let b=0;b<=bound;b++)for(let a=-ab;a<=ab;a++){
  if(!b&&a<=0)continue;
  const h=2*a+b,n=a*a+a*b+2*b*b;
  if(n>cutoff||!(n%2)||!n)continue;
  const odd=c7[(h%7+7)%7]*c11[n%11]*c23[n%23];
  if(!odd)continue;
  const sign=((n%8===1||n%8===(Dsign<0?3:7))?1:-1)*odd;
  const trace=BigInt(h),norm=BigInt(n);
  let prev=2n,cur=trace;
  for(let j=2;j<=2*r-1;j++){const next=trace*cur-norm*prev;prev=cur;cur=next}
  half[n]+=BigInt(sign)*cur;
 }
 const N=14168n,sc=10n**34n,L=3141592653589793238n,H=L+1n,den=10n**18n,ceil=(a,b)=>(a+b-1n)/b;
 const xl=2n*L*sc/(N*den),xh=ceil(2n*H*sc,N*den);
 const elower=sc-xh+xl**2n/(2n*sc)-ceil(xh**3n,6n*sc**2n);
 const eupper=sc-xl+ceil(xh**2n,2n*sc)-xl**3n/(6n*sc**2n)+ceil(xh**4n,24n*sc**3n);
 let el=sc,eu=sc,lo=0n,hi=0n;
 for(let i=1;i<=cutoff;i++){
  el=el*elower/sc;eu=ceil(eu*eupper,sc);
  if(!half[i])continue;
  if(half[i]%2n)throw Error("Hecke coefficient not integral");
  const c=half[i]>0n?half[i]:-half[i], n=BigInt(i);
  let ls=sc,us=sc,lt=sc,ut=sc;
  for(let j=1;j<r;j++){lt=lt*n*xl/(sc*BigInt(j));ut=ceil(ut*n*xh,sc*BigInt(j));ls+=lt;us+=ut}
  const denom=sc*n**BigInt(r);
  const l=c*el*ls/denom,u=ceil(c*eu*us,denom);
  if(half[i]>0n){lo+=l;hi+=u}else{lo-=u;hi-=l}
 }
 return {Dsign,r,lo:String(lo),hi:String(hi),scale:String(sc)};
}
for (const [D,sgn,expected] of [[2024,-1,true],[8,-1,false]]) {
  const result=reduce(D,sgn); if(result.rank!==166||result.vanishes!==expected) throw Error("symbol check");
  console.log({D,sgn,...result});
}
for(const [sgn,r] of [[1,3],[-1,4]]) {
  const result=interval(sgn,r); const scale=BigInt(result.scale);
  if(BigInt(result.lo)*100n<=scale*BigInt(sgn===1?102:90) || BigInt(result.hi)*100n>=scale*BigInt(sgn===1?103:92)) throw Error("critical interval");
  console.log(result);
}
