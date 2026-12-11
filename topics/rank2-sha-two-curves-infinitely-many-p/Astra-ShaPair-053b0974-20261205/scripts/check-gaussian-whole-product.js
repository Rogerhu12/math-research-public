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

function gaussianProductModel(ell, fullValues) {
  const red=(a,p)=>(a%p+p)%p;
  const pow=(a,k,p)=>{let z=1;while(k){if(k%2)z=z*a%p;a=a*a%p;k=Math.floor(k/2)}return z};
  const chi=a=>{let x=pow(red(a,137),68,137);return x===136?-1:x};
  const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],norm=([a,b])=>a*a+b*b;
  const conj=([a,b])=>[a,-b],h=Math.floor(Math.sqrt(ell));
  const bucket=Array.from({length:ell+1},()=>[]);
  for(let a=-h;a<=h;a++)for(let b=-h;b<=h;b++)
    if(a*a+b*b>0&&a*a+b*b<=ell)bucket[a*a+b*b].push([a,b]);
  let trace=0;
  for(let a=0;a<ell;a++){let c=pow(red(a*a*a-a,ell),(ell-1)/2,ell);trace-=c===ell-1?-1:c}
  const A=trace/2,B=Math.sqrt(ell-A*A),I=red(-A*pow(B,ell-2,ell),ell);
  const e=chi(ell),component=e===1?0:1,rowSign=chi(A-37*B);
  const residue=z=>red(z[0]+I*z[1],ell);
  function F(u,v) {
    const x=red(u[0]+37*u[1],137),y=red(v[0]+37*v[1],137);
    if(!x||!y)return[0,0];
    const z=x*pow(y,135,137)%137;
    return fullValues[z].map(a=>a*chi(y));
  }
  function weight(u,v) {
    const eu=u[0]%2===0&&u[1]%2===0,ev=v[0]%2===0&&v[1]%2===0;
    if(eu===ev)throw Error("parity");
    const even=eu?u:v,ep=(norm(even)/4)%2?-1:1;
    return rowSign*ep*F(u,v)[component];
  }
  const primary=[];
  for(let n=1;n<ell;n++)for(const u of bucket[n])
  if(red(u[0],4)===1&&u[1]%2===0)
  for(const v of bucket[ell-n])if(v[0]%2===0&&v[1]%2===0)
    primary.push({u,v,h:weight(u,v)});
  if(primary.length!==ell-1)throw Error("all multiplicative indices");
  let theta=1,index=1,aug=0;const seen=new Set();
  const beta=red(11+4*I,ell);
  for(const {u,v,h:w} of primary) {
    const den=residue(mul(u,v)),num=residue(conj(mul(u,v)));
    const spin=num*pow(den,ell-2,ell)%ell;
    const t=residue(conj(u))*pow(residue(v),ell-2,ell)%ell;
    const a=t*pow(beta,ell-2,ell)%ell;
    seen.add(a);aug+=w;
    theta=theta*pow(spin,red(w,ell-1),ell)%ell;
    index=index*pow(a,red(w,ell-1),ell)%ell;
  }
  if(aug||seen.size!==ell-1||theta!==index*index%ell)
    throw Error("complete product at "+ell);
  function valuation(z,rho) {
    let v=0,n=norm(rho);
    while(z[0]||z[1]) {
      const w=mul(z,conj(rho));
      if(w[0]%n||w[1]%n)break;
      z=w.map(a=>a/n);v++;
    }
    return v;
  }
  const checks=[];
  for(let p=5;p<ell;p+=4) {
    let prime=true;for(let j=2;j*j<=p;j++)if(p%j===0){prime=false;break}
    if(!prime)continue;
    let rho;
    for(let a=1;a*a<p;a+=2) {
      const b=Math.sqrt(p-a*a);
      if(Number.isInteger(b)){rho=[a,b];break}
    }
    if(!rho)throw Error("Gaussian prime");
    const cr=conj(rho),D=z=>valuation(z,rho)-valuation(z,cr);
    let direct=0;
    for(const {u,v,h:w} of primary)direct-=w*(D(u)+D(v));
    let raw=0,pk=p,rk=rho,ck=cr;
    while(pk<ell) {
      for(let n=1;pk*n<ell;n++)
      for(const x of bucket[n])for(const y of bucket[ell-pk*n])
        raw+=weight(mul(rk,x),y)-weight(mul(ck,x),y);
      pk*=p;rk=mul(rk,rho);ck=mul(ck,cr);
    }
    if(raw%4||direct!==-raw/4)throw Error("valuation at "+ell+","+p);
    checks.push([p,direct]);
  }
  return {ell,theta,index,checked:checks.length,valuations:checks.filter(x=>x[1])};
}
const table=exactTable137();
const primes=[5,13,17,29,37,41,53,61,73,89,97,101,109,113,
  157,173,181,193,197,229,233,241,257,269,277,281,293,313];
console.log(JSON.stringify(primes.map(p=>gaussianProductModel(p,table.fullValues))));
