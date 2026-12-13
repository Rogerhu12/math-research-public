// Node.js. Upper bounds on initial distances for the four cells.
// Fixed point arithmetic, floor toward zero, with 20 terms for each sine/cosine.
"use strict";
const U=10n**24n, div=x=>x*U/1000n, B=div(2040n), p=div(17n), L=div(2160n);
function trig(a) {
  let c=0n,s=0n,z=U;
  for(let j=0n;j<=40n;j++){
    if(j%2n) s+=j%4n===1n?z:-z; else c+=j%4n===0n?z:-z;
    z=z*a/((j+1n)*U);
  }
  return [c,s]
}
let V=[[0n,0n]],x=0n,z=0n;
for(let h=0n;h<=1n;h++){
  let [u,v]=trig(h*U);
  x+=p*u/U;z+=p*v/U;
  for(let i=0n;i<=64n;i++){
    const [c,s]=trig(h*U+(i*U)/64n);
    V.push([x+B*(s-v)/U,z+B*(u-c)/U])
  }
  const [w,d]=trig((h+1n)*U);
  x=V.at(-1)[0]+(p+L)*w/U;z=V.at(-1)[1]+(p+L)*d/U;
  V.push([x,z])
}
let m=0n;
for(let [u,v] of V)for(let [w,d] of V)for(let e of [-1n,1n]){
  let a=(u+e*w)**2n+(v-d)**2n;
  if(a>m)m=a
}
if(m>=div(7194n)**2n)throw Error("vertex diameter");
if(div(7195n)**2n+div(2900n)**2n>=div(7760n)**2n)throw Error("extruded diameter");
console.log(V.length,String(m/(U*U/1000000n)), "pass");
