// Arithmetic in Q(sqrt(-3)). A tuple [a,b,c] represents (a+b*delta)/c.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function K(a,b=0,c=1){a=BigInt(a);b=BigInt(b);c=BigInt(c);if(!c)throw Error("zero denominator");if(c<0n){a=-a;b=-b;c=-c;}const d=gcd(gcd(a,b),c);return [a/d,b/d,c/d];}
const kadd=([a,b,c],[d,e,f])=>K(a*f+d*c,b*f+e*c,c*f);
const kneg=([a,b,c])=>K(-a,-b,c);
const ksub=(x,y)=>kadd(x,kneg(y));
const kmul=([a,b,c],[d,e,f])=>K(a*d-3n*b*e,a*e+b*d,c*f);
const kinv=([a,b,c])=>K(c*a,-c*b,a*a+3n*b*b);
const kdiv=(x,y)=>kmul(x,kinv(y));
const kconj=([a,b,c])=>K(a,-b,c);
const kz=k=>k[0]===0n&&k[1]===0n;
const keq=(a,b)=>kz(ksub(a,b));
const kpow=(x,n)=>n===0?K(1):kmul(x,kpow(x,n-1));
const ksum=xs=>xs.reduce(kadd,K(0));
const ks=x=>"("+x[0]+"+"+x[1]+"d)/"+x[2];
const addp=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>kadd(a[i]||K(0),b[i]||K(0)));
const scalep=(a,s)=>a.map(x=>kmul(x,s));
function mulp(a,b){if(!a.length||!b.length)return [];const p=Array.from({length:a.length+b.length-1},()=>K(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)p[i+j]=kadd(p[i+j],kmul(a[i],b[j]));return p;}
function trim(p){while(p.length&&kz(p[p.length-1]))p.pop();return p;}
function divp(a,b){let r=trim(a.slice());const den=trim(b.slice());if(!den.length)throw Error("divide by zero");const q=Array.from({length:Math.max(0,r.length-den.length+1)},()=>K(0));while(r.length>=den.length){const j=r.length-den.length,c=kdiv(r.at(-1),den.at(-1));q[j]=c;for(let i=0;i<den.length;i++)r[i+j]=ksub(r[i+j],kmul(c,den[i]));trim(r);}return [trim(q),r];}
const rem=(a,b)=>divp(a,b)[1];
function invp(a,f){let u=trim(a.slice()),v=f,s=[K(1)],t=[];while(v.length){const [q,r]=divp(u,v);[u,v]=[v,r];[s,t]=[t,addp(s,scalep(mulp(q,t),K(-1)))];}if(u.length!==1)throw Error("not invertible");return rem(scalep(s,kinv(u[0])),f);}
function trace(a,f){const deriv=f.slice(1).map((c,i)=>kmul(c,K(i+1)));const r=rem(mulp(rem(a,f),deriv),f);return r[f.length-2]||K(0);}

const one=K(1),zero=K(0),gamma=K(7,1,2),bar=kconj(gamma);
const der=p=>p.slice(1).map((e,i)=>kmul(e,K(i+1)));
const modpow=(a,n,f)=>{let b=[one];for(;n;n>>=1,a=rem(mulp(a,a),f))if(n&1)b=rem(mulp(b,a),f);return b;};
function isog(d){
 const g=K(7,d,2),v=[K(40,24*d,13),zero,zero,K(2,6*d),zero,zero,one],dv=der(v),vv=mulp(v,v);
 const h=addp(mulp(der(dv),v),scalep(mulp(dv,dv),K(-1)));
 return [addp(addp(scalep([zero,...vv],K(13)),scalep(mulp([one,zero,zero,one],h),K(-4))),scalep([zero,zero,...mulp(dv,v)],K(-6))),scalep(vv,kmul(g,g)),v];
}
const [N,D,V]=isog(1),[NB,DB,W]=isog(-1);

{
 // Since gamma=4+omega, verify [4]P=-[omega]P in the complete proposed kernel.
 const x=[zero,one],red=a=>rem(a,V),prd=(a,b)=>red(mulp(a,b)),fract=(u,v)=>prd(u,invp(red(v),V));
 const sub=(a,b)=>addp(a,scalep(b,K(-1)));
 function twice(X){const h=prd(X,X),cube=prd(h,X),w=addp(cube,[one]);
  const X2=fract(sub(prd(h,h),scalep(X,K(8))),scalep(w,K(4)));
  const yRatio=sub(fract(scalep(prd(h,sub(X,X2)),K(3)),scalep(w,K(2))),[one]);
  return [X2,yRatio];}
 const [x2,r2]=twice(x),[x4,r4]=twice(x2),omega=K(-1,1,2);
 if(trim(sub(x4,scalep(x,omega))).length||trim(addp(prd(r2,r4),[one])).length)throw Error("norm-13 kernel");
 const deriv=V.slice(1).map((v,j)=>kmul(v,K(j+1)));invp(deriv,V);
}
const a0=K(1,2),relative=[K(-1),K(1,1,2)];
const recovered=[["1048576","175"],["-1048576","25"],["52953088","175"],["104005632","175"],["28286976","35"],["124326912","175"],["2443008","7"],["44162304","175"],["383232","7"],["941548","175"],["799","35"],["1","1"],["0","1"],["-2097152","91"],["2883584","91"],["3604480","7"],["9928704","7"],["112054272","91"],["56027136","91"],["496128","1"],["12376320","91"],["-1544640","91"],["39196","91"],["-1453","7"],["1","1"],["0","1"]];
const cs=relative.map((_,i)=>recovered.slice(13*i,13*i+13).map(([a,b])=>K(a,0,b)));
function at(F,x){return ksum(F.map((c,j)=>kmul(kpow(x,1+3*j),c)));}
function check(x){const f=addp(N,scalep(D,kneg(x)));const frac=(u,v)=>rem(mulp(u,invp(v,f)),f), xb=frac(NB,DB),w=frac(scalep(W,kdiv(bar,gamma)),V);
 const d74=modpow(w,74,f),step=modpow(xb,3,f);
 for(let i=0;i<2;i++){let v=[];for(let j=12;j>=0;j--)v=addp(rem(mulp(v,step),f),[cs[i][j]]);const z=trace(rem(mulp(d74,rem(mulp(v,xb),f)),f),f);
 if(!keq(z,kmul(kmul(a0,relative[i]),at(cs[i],x))))throw Error("wrong fiber "+ks(x));}
}
for(let i=1;i<=14;i++)check(K(i));
console.log("Both new degree-74 vectors verified on 14 complete degree-13 fibers.");

function finiteCertificate(q,ell=1009,delta=260,op=7) {
 const m=(x)=>(x%ell+ell)%ell, pw=(a,k)=>{let x=1;for(;k;k=Math.floor(k/2),a=m(a*a))if(k%2)x=m(x*a);return x;},inv=a=>{if(!m(a))throw Error("zero");return pw(m(a),ell-2);};
 function trim(a){a=a.map(m);while(a.length&&!a.at(-1))a.pop();return a;}
 const add=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0)+(b[i]||0)));
 const sc=(a,d)=>trim(a.map(x=>m(x*d)));
 const mul=(a,b)=>{const v=Array(a.length+b.length).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)v[i+j]=m(v[i+j]+a[i]*b[j]);return trim(v);};
 function div(a,b){let r=trim(a),v=[];if(!b.length)throw Error("zero poly");for(let d=r.length-b.length;d>=0;d=r.length-b.length){const c=m(r.at(-1)*inv(b.at(-1)));v[d]=c;for(let k=0;k<b.length;k++)r[k+d]=m(r[k+d]-c*b[k]);r=trim(r);}return [Array.from(v,x=>x||0),r];}
 function invp(a,f){let u=a,v=f,s=[1],t=[];while(v.length){const [q,r]=div(u,v);[u,v]=[v,r];[s,t]=[t,add(s,sc(mul(q,t),-1))];}if(u.length!==1)throw Error("nonunit");return div(sc(s,inv(u[0])),f)[1];}
 let lambda=m(2+delta),bar=m(2-delta),a=m((2+6*delta)*inv(7)),b=m((2-6*delta)*inv(7)),L=m(lambda*lambda),V=[m(-a),0,0,1],W=[m(-b),0,0,1];
 let N=t=>[m(7*t*t+24*t),0,0,m(28*t+12),0,0,1],NX=N(a),NB=N(b);
 let numer=[0,...NX],denom=sc(mul(V,V),L),barNumer=[0,...NB],barDenom=sc(mul(W,W),bar*bar),Q1=V,Q2=W,ratio=m(bar*inv(lambda));
 if(op===13) {
  const make=d=>{const y=m((7+d)*inv(2)),v=[m((40+24*d)*inv(13)),0,0,m(2+6*d),0,0,1];
   const der=a=>a.slice(1).map((t,i)=>m(t*(i+1))),vv=mul(v,v),dv=der(v);
   const three=add(sc(mul(der(dv),v),1),sc(mul(dv,dv),-1));
   return [add(add(sc([0,...vv],13),sc(mul([1,0,0,1],three),-4)),sc([0,0,...mul(dv,v)],-6)),sc(vv,y*y),v];};
  [numer,denom,Q1]=make(delta);[barNumer,barDenom,Q2]=make(-delta);ratio=m((7-delta)*inv(7+delta));
 }
 const dim=(q-1)/3+1,A=[],rows=[];
 for(let x=1;rows.length<dim+2;x++){try{
   const ff=add(numer,sc(denom,-x)),f=sc(ff,inv(ff.at(-1))),rem=y=>div(y,f)[1],prod=(y,z)=>rem(mul(y,z)),frac=(y,z)=>prod(y,invp(rem(z),f));
   const po=(a,k)=>{let v=[1];for(;k;k=Math.floor(k/2),a=prod(a,a))if(k%2)v=prod(v,a);return v;};
   const xb=frac(barNumer,barDenom),D=frac(sc(Q2,ratio),Q1);
   const fprime=f.slice(1).map((t,j)=>m(t*(j+1))); let cell=prod(po(D,2*q),xb),step=po(xb,3);const row=[];
   for(let j=0;j<dim;j++){row.push(prod(cell,fprime)[op-1]||0);cell=prod(cell,step);}
   if(A.some(r=>r[1] && m(r[1]*inv(r[0]))===pw(x,3)))continue;
   A.push(Array.from({length:dim},(_,j)=>pw(x,1+3*j)));rows.push(row);
 }catch(e){if(e.message!=="nonunit")throw e;} if(x>=ell-1)throw Error("too few fibers");}
 function reduce(a,n){a=a.map(r=>r.slice());let h=0;const pi=[];for(let j=0;j<n;j++){let k=a.findIndex((r,i)=>i>=h&&r[j]);if(k<0)continue;[a[k],a[h]]=[a[h],a[k]];const c=inv(a[h][j]);a[h]=a[h].map(t=>m(t*c));for(let i=0;i<a.length;i++)if(i!==h){const c=a[i][j];a[i]=a[i].map((t,k)=>m(t-c*a[h][k]));}h++;pi.push(j);}return [a,pi];}
 const [sol,pi]=reduce(A.slice(0,dim).map((r,i)=>[...r,...rows[i]]),dim);if(pi.length!==dim)throw Error("fibers");
 const M=sol.map(r=>r.slice(dim));
 const mv=(v,M)=>M[0].map((_,j)=>m(v.reduce((s,c,i)=>s+c*M[i][j],0)));
 for(let i=dim;i<A.length;i++)if(mv(A[i],M).join()!=rows[i].join())throw Error("check fiber");
 let v=Array(dim).fill(0);v[dim-1]=1;const obs=[];for(let i=0;i<dim;i++){obs.push(v);v=mv(v,M);}
 const [R, piv]=reduce(obs,dim);if(op===13)return [q,dim,piv.length,obs,M];return [q,dim,piv.length,Array.from({length:dim},(_,j)=>j).filter(x=>!piv.includes(x))];
}
if(finiteCertificate(37,1009,260,13)[2]!==10)throw Error("modular observability rank");
{
const zero=K(0),one=K(1),r=13;
const trunc=a=>a.slice(0,r+1), prod=(a,b)=>trunc(mulp(a,b)),pow=(a,n)=>{let b=[one];for(;n;n>>=1,a=prod(a,a))if(n&1)b=prod(b,a);return b;};
const u=[one,K(-1,0,7)];for(let m=2;m<=r;m++)u.push(kmul(K(6,0,(6*m-2)*(6*m-3)-12),ksum(u.slice(1).map((t,j)=>kmul(t,u[m-1-j])))));
const logv=u.map((t,j)=>j?kdiv(kneg(t),K(6*j*(6*j-1))):zero),v=[one];for(let m=1;m<=r;m++)v.push(kdiv(ksum(logv.slice(1,m+1).map((t,i)=>kmul(kmul(K(i+1),t),v[m-i-1]))),K(m)));
const h=prod(u,pow(v,2));function hscale(c){const g=kpow(c,6);return h.map((t,i)=>kmul(t,kpow(g,i)));}
function decomp(a,q){let D=(q-1)/3,r=a.slice(),p=[];const vQ=pow(v,2*q);for(let j=D;j>=0;j--){const t=r[D-j];const b=prod(vQ,pow(u,1+3*j));p[j]=t;for(let k=D-j;k<=D;k++)r[k]=ksub(r[k],kmul(t,b[k-D+j]));}return p;}
function normpoly(P){P=trim(P);return scalep(P,kinv(P.at(-1)));}
function gcdp(a,b){a=trim(a.slice());b=trim(b.slice());while(b.length){const r=rem(a,b);a=b;b=r;}return normpoly(a);}
const h37=normpoly(decomp(addp(hscale(K(5,2)),scalep(hscale(K(5,-2)),K(-1))),37));
const h13=normpoly(decomp(addp(hscale(K(7,1,2)),scalep(hscale(K(7,-1,2)),K(-1))),13));

const F=cs;
const same=(a,b)=>trim(addp(a,scalep(b,K(-1)))).length===0;
const eq=(v,w,name)=>{if(!same(v,w))throw Error(name);};
eq(gcdp(gcdp(F[0],F[1]),h37),h13,"common divisor");
eq(h13,[K(16,0,7),K(12,0,7),K(3,0,7),one],"normalized old degree-26 factor");
for(const p of [h37,...F])if(divp(p,h13)[1].length)throw Error("factor remainder");
const fo=(a,b)=>decomp(prod(hscale(a),hscale(b)),37);
const dirs=[[K(1),K(6)],[K(3),K(4,2)],[K(3),K(4,-2)],[K(5),K(0,2)],[K(4),K(-3,2)],[K(4),K(3,2)]];
const hs=dirs.map(([a,b])=>fo(a,b));const minus=(a,b)=>addp(a,scalep(b,K(-1)));
eq(minus(hs[3],hs[0]),scalep(F[1],K(4368)),"real rotation");
eq(minus(hs[1],hs[4]),scalep(F[1],K(2184,2184)),"ordered rotation");
eq(minus(hs[2],hs[5]),scalep(F[1],K(2184,-2184)),"conjugate rotation");
function relations(cols){const n=cols.length;const a=Array.from({length:13},(_,i)=>cols.map(c=>c[i]||zero));let h=0;const piv=[];for(let j=0;j<n;j++){let k=a.findIndex((r,i)=>i>=h&&!kz(r[j]));if(k<0)continue;[a[h],a[k]]=[a[k],a[h]];a[h]=scalep(a[h],kinv(a[h][j]));for(let i=0;i<a.length;i++)if(i!==h)a[i]=addp(a[i],scalep(a[h],kneg(a[i][j])));h++;piv.push(j);}return [...Array(n).keys()].filter(x=>!piv.includes(x)).map(j=>{let v=Array(n).fill(zero);v[j]=one;for(let i=0;i<h;i++)v[piv[i]]=kneg(a[i][j]);return v.map(ks);});}

if(relations([h37,...F,...hs]).length!==3)throw Error("intersection dimension");
console.log("Common degree-26 divisor, three norm-37 identities and dimension bounds verified.");
}
