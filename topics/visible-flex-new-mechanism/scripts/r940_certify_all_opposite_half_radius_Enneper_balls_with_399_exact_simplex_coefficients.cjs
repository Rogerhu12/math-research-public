"use strict";
// Complete exact integer proof on the barycentric simplex x+y+z<=751/1000.
function exactEnneperOppositeHalfBalls(){
 const add=(p,q)=>{const r=new Map(p);for(const[k,v]of q)r.set(k,(r.get(k)||0n)+v);return new Map([...r].filter(([k,v])=>v!==0n));};
 const scale=(p,a)=>new Map([...p].map(([k,v])=>[k,v*a]));
 const mul=(p,q)=>{let r=new Map();for(const[k,v]of p)for(const[l,w]of q){const a=k.split(",").map(Number),b=l.split(",").map(Number),h=a.map((x,i)=>x+b[i]).join(",");r.set(h,(r.get(h)||0n)+v*w);}return new Map([...r].filter(([k,v])=>v!==0n));};
 const pow=(p,n)=>{let r=new Map([["0,0,0",1n]]);for(let i=0;i<n;i++)r=mul(r,p);return r;};
 const one=new Map([["0,0,0",1n]]),x=new Map([["1,0,0",1n]]),y=new Map([["0,1,0",1n]]),z=new Map([["0,0,1",1n]]);
 const U=add(one,add(x,y)),mu=add(pow(add(U,z),2),scale(mul(x,z),-4n));
 const nineD=add(pow(add(scale(U,3n),scale(z,-1n)),2),scale(mul(x,z),12n));
 const M9=add(mul(mu,nineD),scale(one,-9n));
 const E81=scale(mul(z,add(mul(x,pow(add(U,scale(z,-1n)),2)),mul(y,pow(add(U,z),2)))),576n);
 const H81=add(pow(M9,2),scale(E81,-1n));
 const factorial=n=>{let v=1n;for(let i=2;i<=n;i++)v*=BigInt(i);return v;};
 const fall=(i,a)=>a>i?0n:factorial(i)/factorial(i-a);
 function certificate(p,n){
  const rows=[];for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++)for(let k=0;k<=n-i-j;k++){
   let sum=0n;for(const[key,c]of p){const[a,b,d]=key.split(",").map(Number),degree=a+b+d;if(degree>n)throw Error("degree");sum+=c*751n**BigInt(degree)*1000n**BigInt(n-degree)*fall(i,a)*fall(j,b)*fall(k,d)*factorial(n-degree);}
   rows.push([i,j,k,n-i-j-k,sum.toString()]);
  }
  return {degree:n,denominator:(1000n**BigInt(n)*factorial(n)).toString(),coefficients:rows,negative:rows.filter(r=>BigInt(r[4])<0n).length,zero:rows.filter(r=>BigInt(r[4])===0n).length,minimumPositive:rows.map(r=>BigInt(r[4])).filter(v=>v>0n).reduce((a,v)=>v<a?v:a).toString()};
 }
 return {domain:"x>=0,y>=0,z>=0,x+y+z<=751/1000",M9:certificate(M9,4),H81:certificate(H81,11),power_coefficients:{M9:[...M9].map(([k,v])=>[k,v.toString()]),H81:[...H81].map(([k,v])=>[k,v.toString()])}};
}
const result=exactEnneperOppositeHalfBalls();
if(result.M9.negative!==0||result.H81.negative!==0)throw new Error("A Bernstein coefficient is negative");
if(result.M9.coefficients.length!==35||result.H81.coefficients.length!==364)throw new Error("Incomplete simplex coefficient set");
console.log(JSON.stringify(result,null,2));
