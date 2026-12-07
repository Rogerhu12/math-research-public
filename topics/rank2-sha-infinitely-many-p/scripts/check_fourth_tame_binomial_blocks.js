"use strict";
// Independent exact-binomial check for R1254. The six fixed inputs keep
// every Number arithmetic intermediate below 2^53; binomials use BigInt.

function checkTwoBinomialBlocks(p){
 const prec=p**3,modulus=p*p,q=p*p,k=(p-5)/6,N=(q+p-6)/6,K=(q-1)/6,rstar=(5*p-1)/6,h=(p-1)/2;
 const mod=(x,m=modulus)=>((x%m)+m)%m;
 const inv=(x,m=modulus)=>{let a=mod(x,m),b=m,u=1,v=0;while(b){const t=Math.floor(a/b);[a,b]=[b,a-t*b];[u,v]=[v,u-t*v];}if(a!==1)throw Error("nonunit");return mod(u,m);};
 const powmod=(a,n,m=modulus)=>{let z=1;for(;n;n=Math.floor(n/2),a=mod(a*a,m))if(n%2)z=mod(z*a,m);return z;};
 const B=[];let bin=1n;for(let i=0;i<=N;i++){if(i)bin=bin*BigInt(2*i)*BigInt(2*i-1)/(BigInt(i)*BigInt(i));const num=Number(bin%BigInt(prec));B[i]=mod((i%2?-num:num)*powmod(inv(4,prec),i,prec),prec);}
 const F=Array(N+1).fill(0);for(let i=0;i<=N;i++){if(i===K)continue;let den=6*i+1,num=B[i];if(den%p===0){if(num%p)throw Error("nonintegral F");den/=p;num/=p;}F[i]=mod(num*inv(den));}
 let rows=0;for(let i=0;i<=k;i++)for(let r=0;r<p&&p*i+r<=N;r++){const e=2*r>=p?1:0,m=p**(2+e);let ar=0;for(let t=1;t<=2*r;t++)if(t%p)ar=mod(ar+inv(t,m),m);for(let t=1;t<=r;t++)ar=mod(ar-inv(t,m),m);ar=mod(2*ar,m);let predicted=mod(B[r]*B[i],m);predicted=mod(predicted*powmod(inv(powmod(4,p-1,m),m),i,m),m);if(e)predicted=mod(predicted*(2*i+1),m);predicted=mod(predicted*(1+p*i*ar),m);if(mod(B[p*i+r],m)!==predicted)throw Error("binomial row "+p+" "+i+" "+r);rows++;}
 const blank=()=>Array(N+1).fill(0),one=blank();one[0]=1;
 const add=(a,b)=>a.map((x,i)=>mod(x+b[i]));
 const sub=(a,b)=>a.map((x,i)=>mod(x-b[i]));
 const mul=(a,b)=>{const c=blank();for(let i=0;i<=N;i++)if(a[i])for(let j=0;j+i<=N;j++)if(b[j])c[i+j]=mod(c[i+j]+a[i]*b[j]);return c;};
 const inverse=a=>{const b=blank();b[0]=inv(a[0]);for(let n=1;n<=N;n++){let s=0;for(let i=1;i<=n;i++)s=mod(s+a[i]*b[n-i]);b[n]=mod(-s*b[0]);}return b;};
 const power=(a,n)=>{let b=one;for(;n;n=Math.floor(n/2),a=mul(a,a))if(n%2)b=mul(b,a);return b;};
 const log=a=>{const z=sub(a,one);let val=blank(),term=one;const first=z.findIndex(x=>x!==0);if(first<0)return val;for(let n=1;n<=Math.floor(N/first);n++){term=mul(term,z);const factor=mod((n%2?1:-1)*inv(n));val=add(val,term.map(x=>mod(x*factor)));}return val;};
 const A=blank(),Cv=blank(),Dv=blank(),Hv=blank();for(let r=0;r<=h;r++)A[r]=mod(B[r]*inv(6*r+1));
 for(let i=0;i<=k;i++){Cv[p*i]=mod(B[i]);Hv[p*i]=A[i];if(i<k)Dv[p*i]=mod((2*i+1)*B[i]*inv(6*i+5));}
 const beta=B[rstar]/p;
 if(!Number.isInteger(beta))throw Error("nonintegral beta");
 const E=blank();for(let n=0;n+rstar<=N;n++)E[n+rstar]=mod(beta*Dv[n]);
 const AC=mul(A,Cv),Fbar=add(AC,E);
 for(let n=0;n<=N;n++)if(mod(Fbar[n],p)!==mod(F[n],p))throw Error("two-block residue "+p+" "+n);
 const Ap=power(A,p),delta=Ap.map((x,n)=>{const d=mod(x-Hv[n]);if(d%p)throw Error("nonintegral Fermat quotient");return d/p;});
 const ih=inverse(Hv),iAC=inverse(AC),last=log(add(one,mul(E,iAC)));
 const bracket=add(add(add(mul(delta,ih),log(Hv)),log(Cv)),last);
 const correction=one.map((x,n)=>mod(x-p*bracket[n]));
 const rhs=mul(mul(F,ih),correction),lhs=power(inverse(F),q+p-1);
 for(let n=0;n<=N;n++)if(lhs[n]!==rhs[n])throw Error("nonlinear full identity "+p+" "+n+" "+lhs[n]+" "+rhs[n]);
 const uplus=blank();uplus[0]=uplus[1]=1;
 const Cshort=blank();for(let i=0;i<=k;i++)Cshort[i]=mod(B[i],p);
 const fullPrefix=mul(power(uplus,h+1),Cshort);
 const prefixRhs=one.slice(),gamma=mod(3*(2*k+1)*B[k],p);
 for(let r=0;r<=h;r++)prefixRhs[r+k+1]=mod(prefixRhs[r+k+1]+gamma*A[r],p);
 for(let n=0;n<=N;n++)if(mod(fullPrefix[n]-prefixRhs[n],p))throw Error("complete prefix identity "+p+" "+n);
 return {p,coefficientCutoff:N,relativeRows:rows,deletedIndex:K,exceptionalResidue:rstar,fullIdentity:true,completePrefixIdentity:true};
}

for (const p of [11,17,23,29,41,47]) console.log(JSON.stringify(checkTwoBinomialBlocks(p)));
