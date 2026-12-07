"use strict";
// Exact arithmetic in (Z/p^5)[omega]/(omega^2+omega+1).
// The proof in R1250 bounds all omitted d; these are finite independent normalization checks.
function checkCoupledTameLattice(p){
 const P=BigInt(p),prec=5,modulus=P**BigInt(prec),q=p*p,M=q-1;
 const mod=x=>((x%modulus)+modulus)%modulus;
 const add=(a,b)=>[mod(a[0]+b[0]),mod(a[1]+b[1])];
 const neg=a=>[mod(-a[0]),mod(-a[1])];
 const mul=(a,b)=>[mod(a[0]*b[0]-a[1]*b[1]),mod(a[0]*b[1]+a[1]*b[0]-a[1]*b[1])];
 const scale=(a,b)=>[mod(a[0]*b),mod(a[1]*b)];
 const pow=(a,n)=>{let z=[1n,0n];for(;n>0n;n>>=1n,a=mul(a,a))if(n&1n)z=mul(z,a);return z;};
 const inv=n=>{let a=mod(n),b=modulus,x=1n,y=0n;while(b){const t=a/b;[a,b]=[b,a-t*b];[x,y]=[y,x-t*y];}if(a!==1n)throw Error("nonunit");return mod(x);};
 const phi=a=>[mod(a[0]-a[1]),mod(-a[1])];
 const vpScalar=n=>{n=mod(n);let v=0;while(v<prec&&n%P===0n){v++;n/=P;}return v;};
 const vp=a=>Math.min(vpScalar(a[0]),vpScalar(a[1]));
 const teich=a=>{for(let i=0;i<prec+1;i++)a=pow(a,BigInt(q));return a;};
 const factors=[[1n,0n],[0n,1n],teich([2n,1n])];
 function coordinate(k,c,a){
   let out=[0n,0n];
   for(let d=0;d<=2*p;d++){
     const index=a+d*M;if(index%k)continue;let n=BigInt(index/k),v=0;while(n%P===0n){v++;n/=P;}
     const e=1+d-v;if(e>=prec)continue;if(e<0)throw Error("unexpected denominator");
     out=add(out,scale(pow(c,BigInt(index/k)),-(P**BigInt(e))*inv(n)));
   }
   return a===p?phi(out):out;
 }
 let count=0;
 for(let k=1;k<=3*q+p;k++)for(const c of factors){
   const x=coordinate(k,c,1),y=coordinate(k,c,p),rel=add(x,scale(y,-(1n+P)));
   if(vp(rel)<2)throw Error("coupling failed "+p+" "+k);
   count++;
 }
 const x1=coordinate(1,factors[0],1),y1=coordinate(1,factors[0],p),xp=coordinate(p,factors[0],1),yp=coordinate(p,factors[0],p);
 const det=add(mul(x1,yp),neg(mul(xp,y1)));
 if(vp(det)!==2)throw Error("determinant failed");
 return {p,factors:count,modulus:String(modulus),column1:[x1.map(String),y1.map(String)],columnP:[xp.map(String),yp.map(String)],determinantValuation:vp(det),allCouplings:true};
}
for (const p of [11,17,23,29]) console.log(JSON.stringify(checkCoupledTameLattice(p)));
