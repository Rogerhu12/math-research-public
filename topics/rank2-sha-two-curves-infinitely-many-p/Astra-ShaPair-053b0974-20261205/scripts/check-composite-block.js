"use strict";
function exactTable137() {
  const p=137,I=37,R=[1,2,3,4,5,6,7,8,9,12,13,14,16,18,24,31,35];
  const f=[[0,2],[0,0],[2,1],[2,0],[0,1],[2,-1],[0,-3],[0,1],[-2,1],
    [0,-2],[0,-1],[0,2],[0,-1],[0,-1],[2,0],[-2,-1],[2,0]];
  const m=(x,n)=>(x%n+n)%n;
  function pow(x,k,n){let v=1;while(k){if(k%2)v=m(v*x,n);x=m(x*x,n);k=Math.floor(k/2)}return v}
  const chi=x=>{let v=pow(m(x,p),68,p);return v===136?-1:v};
  function pos(x,y) {
    x=m(x,p);y=m(y,p);if(!x&&!y)throw Error("zero vector");
    return y?[m(x*pow(y,135,p),p),chi(y)]:[p,chi(x)];
  }
  function act(z,a,b,c,d){return z===p?pos(a,c):pos(a*z+b,c*z+d)}
  const orb=[],seen=new Set(),zeroOrbits=[];
  for(let z=0;z<=p;z++) {
    if(seen.has(z))continue;
    const s=new Map([[z,1]]);let zero=z===0||z===p;
    for(const [j,h] of s) {
      seen.add(j);
      for(const [k,e] of [act(j,I,0,0,1),act(j,0,1,1,0)]) {
        if(s.has(k)){if(s.get(k)!==e*h)zero=true}
        else s.set(k,e*h);
      }
    }
    if(!zero)orb.push(s);else zeroOrbits.push([...s.keys()]);
  }
  if(JSON.stringify(orb.map(s=>s.keys().next().value))!==JSON.stringify(R))
    throw Error("orbit representatives");
  const H=[[1,2,0,0],[1,-2,0,0],[1,0,2,0],[1,0,-2,0],[1,0,0,2],[1,0,0,-2]];
  const rows=[],values=[],counts={};
  for(let z=0;z<=p;z++) {
    let row=Array(17).fill(0),F=[0,0];
    for(const [a,b,c,d] of H) {
      let [k,e]=act(z,a-I*b,-c-I*d,c-I*d,a+I*b),ep=(c||d)?-1:1;
      orb.forEach((s,j)=>{if(s.has(k))row[j]+=ep*e*s.get(k)});
    }
    const TF=[0,0];
    orb.forEach((s,j)=>{for(let a=0;a<2;a++) {
      F[a]+=(s.get(z)||0)*f[j][a];TF[a]+=row[j]*f[j][a];
    }});
    if(TF[0]!==-4*F[1]||TF[1]!==4*F[0])throw Error("eigen row "+z);
    rows.push(row);values.push(F);
    const norm=F[0]*F[0]+F[1]*F[1];counts[norm]=(counts[norm]||0)+1;
  }
  const q=1009,J=469,A=R.slice(0,-1).map((z,i)=>
    rows[z].slice(0,16).map((x,j)=>m(x-(i===j?4*J:0),q)));
  let det=1;
  for(let j=0;j<16;j++) {
    let k=j;while(k<16&&!A[k][j])k++;
    if(k===16)throw Error("zero minor");
    if(k!==j){[A[k],A[j]]=[A[j],A[k]];det=-det}
    const v=A[j][j];det=m(det*v,q);
    for(let i=j+1;i<16;i++) {
      const t=m(A[i][j]*pow(v,q-2,q),q);
      for(let h=j;h<16;h++)A[i][h]=m(A[i][h]-t*A[j][h],q);
    }
  }
  if(m(J*J,q)!==q-1||det!==4)throw Error("minor "+det);
  if(JSON.stringify(counts)!==JSON.stringify({0:14,1:40,4:44,5:32,9:8}))
    throw Error("norm multiplicities");
  const zeros=values.flatMap((x,z)=>x[0]||x[1]?[]:[z===p?"infinity":z]);
  return {fullValues:values,det,verified:rows.length,reps:R,values:f,counts,zeros,zeroOrbits,
    matrix:R.map(z=>rows[z])};
}


const full=exactTable137().fullValues;
const p=9397,I=7545,mod=(a,p)=>(a%p+p)%p;
const pw=(a,k,p)=>{let z=1;while(k){if(k%2)z=z*a%p;a=a*a%p;k=Math.floor(k/2)}return z};
const chi=a=>{let z=pw(mod(a,137),68,137);return z===136?-1:z};
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],conj=([a,b])=>[a,-b];
const norm=([a,b])=>a*a+b*b;
const power=(x,n)=>{let y=[1,0];for(let i=0;i<n;i++)y=mul(y,x);return y};
const rho=[71,66],sigma=[37,100],u0=[1,0],v0=[6,44],lambda=mul(rho,sigma);
const sign=chi(lambda[0]-37*lambda[1]),res=x=>mod(x[0]+I*x[1],p);
function F(u,v){
 const x=mod(u[0]+37*u[1],137),y=mod(v[0]+37*v[1],137);
 if(!x||!y)return[0,0];return full[x*pw(y,135,137)%137].map(a=>a*chi(y));
}
const rows=[];let slopeProduct=1;
for(let k=0;k<=2;k++)for(let j=0;j<=1;j++){
 const u=mul(mul(power(rho,k),power(conj(rho),2-k)),u0);
 const v=mul(mul(power(rho,j),power(conj(rho),1-j)),v0);
 const h=sign*(norm(v)/4%2?-1:1)*F(u,v)[0];
 const t=res(v)?res(conj(u))*pw(res(v),p-2,p)%p:
   (res(u)?mod(-res(conj(v))*pw(res(u),p-2,p),p):null);
 if(h!==-2||norm(u)+norm(v)!==9397*11369)throw Error("weight or norm");
 if(t!==0&&t!==null)slopeProduct=slopeProduct*pw(t,mod(2*h,p-1),p)%p;
 rows.push([k,j,h,t]);
}
const theta0=res(conj(v0))*pw(res(v0),p-2,p)%p;
const angular=pw(theta0,mod(-12,p-1),p),quotient=angular*pw(slopeProduct,p-2,p)%p;
if(theta0!==3030||angular!==2141||slopeProduct!==7500||quotient!==8955||
 quotient!==pw(theta0,mod(-8,p-1),p))throw Error("block identity");
console.log(JSON.stringify({rows,theta0,angular,slopeProduct,quotient}));
