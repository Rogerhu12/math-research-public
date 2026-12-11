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
  return {det,verified:rows.length,reps:R,values:f,counts,zeros,zeroOrbits,
    matrix:R.map(z=>rows[z])};
}
console.log(JSON.stringify(exactTable137()));
