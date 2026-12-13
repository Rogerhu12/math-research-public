// Integer calculation for the initial arm and its mirror.
"use strict";
const U=10n**24n, div=x=>x*U/1000n, B=div(2240n), p=div(1290n), E=div(1240n), L=div(2200n), beta=div(1950n);
function trig(a) {
  let c=0n,s=0n,z=U;
  for(let j=0n;j<=40n;j++){
    if(j%2n) s+=j%4n===1n?z:-z; else c+=j%4n===0n?z:-z;
    z=z*a/((j+1n)*U);
  }
  return [c,s]
}
let V=[[0n,0n]]
for(let j=0n;j<=128n;j++){
  const [c,s]=trig(j*beta/128n)
  V.push([p+B*s/U,B*(U-c)/U])
}
const [w,d]=trig(beta)
V.push([V.at(-1)[0]+(E+L)*w/U,V.at(-1)[1]+(E+L)*d/U])
let m=0n;
for(let [u,v] of V)for(let [w,d] of V)for(let e of [-1n,1n]){
  let a=(u+e*w)**2n+(v-d)**2n;
  if(a>m)m=a
}
if(m>=div(7502n)**2n)throw Error("vertex diameter");
if(div(7503n)**2n+div(2600n)**2n>=div(7941n)**2n)throw Error("extruded diameter");
console.log(V.length,String(m/(U*U/1000000n)), "pass");
