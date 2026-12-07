"use strict";
// R1256: exact-binomial input, independent full boundary and quartic checks.
// Fixed p<=227 ensures every Number intermediate stays below 2^53.

function checkNativeBoundary(p){
 if(p>227||p<11||p%6!==5)throw Error("unsupported precision guard");
 const modN=p**3,k=(p-5)/6,m=(p-1)/2,N=m+k+1;
 const mod=(x,n=modN)=>((x%n)+n)%n;
 const inv=(a,n=modN)=>{let b=n,u=1,v=0;a=mod(a,n);while(b){const q=Math.floor(a/b);[a,b]=[b,a-q*b];[u,v]=[v,u-q*v];}if(a!==1)throw Error("nonunit "+p);return mod(u,n);};
 const pow=(a,e,n=modN)=>{let b=1;while(e){if(e%2)b=mod(a*b,n);a=mod(a*a,n);e=Math.floor(e/2);}return b;};
 const blank=()=>Array(N+1).fill(0),one=blank();one[0]=1;
 const mul=(a,b)=>{let c=blank();for(let i=0;i<=N;i++)if(a[i])for(let j=0;j+i<=N;j++)if(b[j])c[i+j]=mod(c[i+j]+a[i]*b[j]);return c;};
 const inverse=a=>{let b=blank();b[0]=inv(a[0]);for(let j=1;j<=N;j++){let s=0;for(let i=1;i<=j;i++)s=mod(s+a[i]*b[j-i]);b[j]=mod(-s*b[0]);}return b;};
 const ppow=(a,e)=>{let b=one;while(e){if(e%2)b=mul(a,b);a=mul(a,a);e=Math.floor(e/2);}return b;};
 const diff=a=>{let b=blank();for(let i=0;i<N;i++)b[i]=mod((i+1)*a[i+1]);return b;};
 const integ=a=>{let b=blank();for(let i=1;i<=N;i++)b[i]=mod(a[i-1]*inv(i));return b;};
 const B=[],H=blank(),blow=blank();let cb=1n;
 for(let i=0;i<=m;i++){
   if(i)cb=cb*BigInt(2*i)*BigInt(2*i-1)/BigInt(i*i);
   B[i]=mod((i%2?-1:1)*Number(cb%BigInt(modN))*pow(inv(4),i));
   if(i<=k){blow[i]=B[i];H[i]=mod(B[i]*inv(6*i+1));}
 }
 const up=blank();up[0]=up[1]=1;
 const ih=inverse(H),Hminusp=ppow(ih,p);
 const P=mul(blow,Hminusp).map((x,i)=>i<=k?x:0);
 const D=mul(mul(mul(mul(up,blow),diff(H)),ih),Hminusp).map((x,i)=>i<k?x:0);
 const L=mul(ppow(up,m+1),P),a=P[k],rhs=one.slice();
 let bin=1n;
 for(let r=0;r<=m;r++){
   if(r)bin=bin*BigInt(m-r+1)/BigInt(r);
   let c=mod(3*(2*k+1)*a);
   c=mod(c*Number(bin%BigInt(modN)));
   c=mod(c*inv(6*r+1+p));
   rhs[k+1+r]=mod(rhs[k+1+r]+c);
 }
 const I=integ(mul(ppow(up,m),P.map((x,i)=>mod(x-2*D[i])))),half=inv(2);
 for(let i=0;i<=N;i++)rhs[i]=mod(rhs[i]+p*mod(half*I[i]));
 for(let i=0;i<=N;i++)if(L[i]!==rhs[i])throw Error("exact boundary "+p+" "+i);
 let hv=0,av=0,power8=1;
 for(let i=0;i<=m;i++){const term=mod(mod(B[i],p)*mod(inv(6*i+1),p)*power8,p);av=mod(av+term,p);if(i<=k)hv=mod(hv+term,p);power8=mod(power8*inv(8,p),p);}
 const cp=inv(mod(3*(2*k+1)*B[k],p),p),pred=mod(-cp*inv(pow(2,(p+1)/2,p),p),p);
 if(hv!==av||av!==pred)throw Error("spectral endpoint "+p);
 const P2=p*p,M=2*p-2,conv=(a,b)=>{const c=Array(M+1).fill(0);for(let i=0;i<a.length;i++)if(a[i])for(let j=0;j<b.length&&i+j<=M;j++)if(b[j])c[i+j]=mod(c[i+j]+a[i]*b[j],P2);return c;};
 let f=[9,mod(-12,P2),6,mod(-4,P2),1],acc=[1],n=m;
 while(n){if(n%2)acc=conv(acc,f);f=conv(f,f);n=Math.floor(n/2);}
 if(acc[p-1]!==0)throw Error("dyadic exceptional "+p);
 return {p,boundaryCoefficients:N+1,modulus:modN,endpoint:av,dyadicCoefficientModP2:acc[p-1]};
}

for (const p of [11,17,23,29,41,47,71,227]) console.log(JSON.stringify(checkNativeBoundary(p)));
