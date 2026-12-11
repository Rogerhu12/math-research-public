"use strict";
function makeRing(p,lift=2){
 const N=lift===2?p*p:p,mod=(x,n=N)=>(x%n+n)%n;
 const mul=(x,y)=>mod(x*y),power=(x,n)=>{let a=1;for(x=mod(x);n;n=Math.floor(n/2),x=mul(x,x))if(n%2)a=mul(a,x);return a};
 const ip=new Int32Array(p);ip[1]=1;for(let x=2;x<p;x++)ip[x]=mod(-Math.floor(p/x)*ip[p%x],p);
 const inv=x=>{let r=ip[mod(x,p)];if(!r)throw Error('not inv '+x);return lift===2?mul(r,mod(2-mul(x,r))):r};
 const I0=mod(-71*ip[66],p),I=lift===1?I0:I0+p*mod(-(I0*I0+1)/p*ip[(2*I0)%p],p);
 const ff=t=>({t:mod(t)}),O=ff(0),neg=P=>P.t!==undefined?ff(-P.t):{x:P.x,y:mod(-P.y)};
 const form=(P,d)=>P.t!==undefined?ff(P.t+d):{x:mod(P.x+mul(2*P.y%N,d)),y:mod(P.y+mul(mod(3*mul(P.x,P.x)-1),d))};
 function add(P,Q){
  if(P.t!==undefined)return form(Q,P.t);if(Q.t!==undefined)return form(P,Q.t);
  let dx=mod(Q.x-P.x),dy=mod(Q.y-P.y),s;
  if(dx%p)s=mul(dy,inv(dx));
  else if((P.y+Q.y)%p)s=mul(mod(mul(P.x,P.x)+mul(P.x,Q.x)+mul(Q.x,Q.x)-1),inv(mod(P.y+Q.y)));
  else if(dy%p)return ff(mul(dx,inv(dy)));
  else return ff(mul(mod(P.y+Q.y),inv(mod(3*mul(P.x,P.x)-1))));
  let x=mod(mul(s,s)-P.x-Q.x);return {x,y:mod(mul(s,mod(P.x-x))-P.y)};
 }
 const times=(n,P)=>{if(n<0)return times(-n,neg(P));let V=O;for(;n;n=Math.floor(n/2),P=add(P,P))if(n%2)V=add(V,P);return V};
 const iP=P=>P.t!==undefined?ff(mul(I,P.t)):{x:mod(-P.x),y:mul(I,P.y)};
 const gauss=(a,b,P)=>add(times(a,P),times(b,iP(P)));
 const roots=Array.from({length:p},()=>[]);for(let y=0;y<p;y++)roots[y*y%p].push(y);
 const pts=[];for(let x=0;x<p;x++)for(let y of roots[mod(x*x*x-x,p)]){
   let Y=y&&lift===2?y+p*mod(((x*x*x-x-y*y)/p)*ip[2*y%p],p):y,P={x:y===0&&x===p-1?N-1:x,y:Y};
   if(lift===2){const t=times(9256,P);if(t.t===undefined)throw Error('canonical lift');P=form(P,mod(-mul(t.t,inv(9256))));}
   pts.push(P);
 }
 if(!pts.every(P=>mul(P.y,P.y)===mod(mul(mul(P.x,P.x),P.x)-P.x)))throw Error('lift not on curve');
 return {p,N,mod,mul,power,ip,inv,I,O,add,neg,times,iP,gauss,pts};
}

function traceRows(r,a,b,d) {
 const {p,N,mod,mul,power,inv,I,pts,gauss,add,times}=r,q=a*a+b*b,deg=4*d,alpha=mod(a+b*I),ac=mod(a-b*I);
 const ker=pts.filter(P=>gauss(a,b,P).t!==undefined),kx=[...new Set(ker.map(P=>P.x))];
 if(kx.length!==(q-1)/2||ker.some(P=>gauss(a,b,P).t!==0))throw Error('kernel '+q);
 const gf=X=>kx.reduce((z,c)=>mul(z,mod(X-c)),1);
 const evals=new Map();
 function divsq(P,n) {
   let x=P.x,y=P.y,x2=mul(x,x),x4=mul(x2,x2),x6=mul(x4,x2);
   const z=[0,1,mod(2*y),mod(3*x4-6*x2-1),mul(mod(4*y),mod(x6-5*x4-5*x2+1))];
   const at=k=>{if(z[k]!==undefined)return z[k];let m=Math.floor(k/2),w;if(k%2)w=mod(mul(at(m+2),power(at(m),3))-mul(at(m-1),power(at(m+1),3)));
    else w=mul(mul(at(m),inv(z[2])),mod(mul(at(m+2),power(at(m-1),2))-mul(at(m-2),power(at(m+1),2))));
    return z[k]=w;};return mul(at(n),at(n));
 }
 function probe(P){
   if(P.t!==undefined||P.y%p===0)return null;
   const key=P.x%p+p*(P.y%p);if(evals.has(key))return evals.get(key);
   const Pa=times(a,P),Pb=times(Math.abs(b),P),Pbgauss=gauss(a,-b,P),g=gf(P.x);
   if(Pa.t!==undefined||Pb.t!==undefined||Pbgauss.t!==undefined||g%p===0)return null;
   let pair=mul(mul(mod(Pa.x+Pb.x),inv(q)),mul(divsq(P,a),divsq(P,Math.abs(b))));
   let cc=mul(mul(ac,inv(alpha)),mul(pair,inv(mul(g,g))));
   let v=[power(cc,deg),mul(Pbgauss.x,Pbgauss.x)];evals.set(key,v);return v;
 }
 let ee=1;for(let i=0;i<(q-1)/2;i++)ee=ee*d%q;if(ee===q-1)ee=-1;
 const rhs=mul(mod(q*ee),inv(ac)),rows=[],seen=new Set();
 for(let P of pts){let E=gauss(a,b,P);if(E.t!==undefined)continue;let key=mul(E.x,E.x)%p;if(seen.has(key))continue;seen.add(key);
  let vals=[probe(P),...ker.map(T=>probe(add(P,T)))];if(vals.some(x=>!x))continue;
  let rr=Array(d+1).fill(0);
  vals.push([mod(-rhs),mul(E.x,E.x)]);
  for(let [z,w] of vals)for(let i=0;i<=d;i++,z=mul(z,w))rr[i]=mod(rr[i]+z);
  rows.push(rr);
 }
 return rows;
}
function echelon(r,arrays,d){
 let {p,mod,mul,inv}=r,rows=arrays.flat(),piv=[],rank=0;
 for(let j=0;j<=d;j++){let k=rank;while(k<rows.length&&rows[k][j]%p===0)k++;if(k===rows.length)continue;
  [rows[rank],rows[k]]=[rows[k],rows[rank]];let row=rows[rank],v=inv(row[j]);for(let z=0;z<=d;z++)row[z]=mul(row[z],v);
  for(let z=0;z<rows.length;z++)if(z!==rank&&rows[z][j]){let s=rows[z][j];for(let y=0;y<=d;y++)rows[z][y]=mod(rows[z][y]-mul(s,row[y]));}piv.push(j);rank++;}
 let free=Array.from({length:d+1},(_,i)=>i).filter(i=>!piv.includes(i));
 let sol=null;if(free.length===1){let f=free[0];sol=Array(d+1).fill(0);sol[f]=1;for(let i=0;i<rank;i++)sol[piv[i]]=mod(-rows[i][f]);}
 return {rank,free,sol,res:rows.slice(rank).map(x=>x.some(v=>v!==0)).filter(Boolean).length};
}

function actualTopHurwitz(p,d,P) {
 const N=p*p,n=(p-1)/4,k=n-1;
 const mod=(x,m=N)=>(x%m+m)%m,mul=(x,y)=>mod(x*y);
 const ip=new Int32Array(p);ip[1]=1;for(let i=2;i<p;i++)ip[i]=mod(-Math.floor(p/i)*ip[p%i],p);
 const inv=x=>{let z=ip[mod(x,p)];if(!z)throw Error('nonunit');return mul(z,mod(2-mul(x,z)));};
 const f=[1],A=[1],A3=[],D=[],C=[1],J=[];
 for(let i=0;i<k;i++){
   if(i){f[i]=mul(f[i-1],mul(2*i-1,inv(2*i)));A[i]=mul(f[i],inv(4*i+1));}
   A3[i]=mul(f[i],inv(4*i+3));
 }
 f[k]=mul(f[k-1],mul(2*k-1,inv(2*k)));A[k]=mul(f[k],inv(4*k+1));
 for(let i=0;i<k;i++) {
   let x=mul(i+1,A[i+1])%p,y=0;
   for(let j=0;j<=i;j++){
    y=mod(y+mul(A3[j],f[i-j]));
    if(j<i)x=mod(x-(A[i-j]%p)*J[j],p);
   }
   J[i]=x;D[i]=mod(d*y-p*x+inv(2));
   let cc=0;for(let j=0;j<=i;j++)cc=mod(cc+mul(D[j],C[i-j]));
   C[i+1]=mul(cc,inv(i+1));
 }
 let B=0;for(let j=0;j<=d&&j<n;j++){let e=d-j;if(e===0){if(P[j])throw Error('origin');continue;}if(n>=e)B=mod(B+mul(P[j]||0,C[n-e]));}
 let fac=1;for(let j=2;j<p;j++)fac=mul(fac,j);
 const H=mul(fac,B);return {B,fac,H,Hdivp:H/p,n,clast:C[k]};
}
const p=9397,r=makeRing(p),a=[[3,-2],[5,-8]].map(z=>traceRows(r,...z,137)),orig=a.flat().map(row=>row.slice()),e=echelon(r,a,137);
if(a[0].length!==177||a[1].length!==24||e.rank!==137||e.res||e.free.join(',')!=='136'||orig.some(row=>row.reduce((y,c,j)=>r.mod(y+r.mul(c,e.sol[j])),0)!==0))throw Error('trace system');
for (const [a0,b0,x,y] of [[3,-2,8901001,87752678],[5,-8,35981282,48046985]]) {
 if(r.mul(y,y)!==r.mod(r.mul(r.mul(x,x),x)-x)||r.gauss(a0,b0,{x,y}).t!==0)throw Error("generator");
}
if(r.pts.length+1!==9256)throw Error('point count');
for(let t=2;t*t<=p;t++)if(p%t===0)throw Error('composite');
if(r.mul(r.I,r.I)!==r.N-1)throw Error('square root');
const h=actualTopHurwitz(p,137,e.sol);if(h.H!==46674899||h.B!==41628710||h.fac!==62330300||h.Hdivp!==4967)throw Error('Hurwitz');
console.log(JSON.stringify({p,I:r.I,counts:a.map(x=>x.length),rank:e.rank,free:e.free,low:e.sol.slice(0,6),h}));


function independentJetTop(p,d,P) {
 const N=p*p,n=(p-1)/4,mod=x=>(x%N+N)%N,mul=(x,y)=>x*y%N;
 const ip=Array(p).fill(0),iv=Array(p).fill(0);ip[1]=1;
 for(let j=2;j<p;j++)ip[j]=(p-Math.floor(p/j)*ip[p%j]%p)%p;
 for(let j=1;j<p;j++)iv[j]=mul(ip[j],mod(2-mul(j,ip[j])));
 const z=()=>Array(n+1).fill(0);
 function product(a,b) {
  const c=z();
  for(let i=0;i<=n;i++)if(a[i])for(let j=0;i+j<=n;j++)c[i+j]=mod(c[i+j]+mul(a[i],b[j]));
  return c;
 }
 const u=z(),b=z(),le=z();u[0]=b[0]=1;
 for(let j=1;j<n;j++){
  let v=0;for(let k=0;k<j;k++)v=mod(v+mul(u[k],b[j-1-k]));
  u[j]=mul(mod(-2*v),mul(iv[4*j],iv[4*j+1]));
  for(let k=0;k<=j;k++)b[j]=mod(b[j]+mul(u[k],u[j-k]));
 }
 const w4=[0,...product(b,b).slice(0,n)];
 for(let j=1;j<=n;j++)le[j]=mul(b[j-1],mul(iv[4*j],iv[4*j-1]));
 const e=z();e[0]=1;
 for(let j=1;j<=n;j++){
  let v=0;for(let k=1;k<=j;k++)v=mod(v+mul(mul(k,le[k]),e[j-k]));
  e[j]=mul(mul(4*d,iv[j]),v);
 }
 let q=z();
 for(let j=0;j<=d;j++){q=product(q,w4);q[0]=mod(P[j]||0);}
 return product(e,q)[n];
}
const testPrimes=[17,29,37,41,53,61,73,89,97,101,109,113,137,157,173,181,193,197,229,233,241,257,269,277,281,293,313];
for(const q of testPrimes){
 const P=[1,-5,-5,0];
 if(independentJetTop(q,3,P)!==actualTopHurwitz(q,3,P).B)throw Error('independent recurrence '+q);
}
console.log(JSON.stringify({independentRecurrenceChecks:testPrimes.length}));
