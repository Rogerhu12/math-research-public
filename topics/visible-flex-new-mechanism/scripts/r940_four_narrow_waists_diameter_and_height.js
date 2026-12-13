// Node.js. Upper bounds on initial distances for the four cells.
// Fixed point arithmetic, floor toward zero, with 20 terms for each sine/cosine.
"use strict";
const U=10n**24n, div=x=>x*U/1000n, B=div(2340n), p=div(17n), L=div(2120n);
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
if(m>=div(7661n)**2n)throw Error("vertex diameter");
if(div(7662n)**2n+div(1740n)**2n>=div(7860n)**2n)throw Error("extruded diameter");
console.log(V.length,String(m/(U*U/1000000n)), "pass");

// Upper and lower monotone sums for the unsmoothed edge, in microunits.
function root(a) {
  let x=U
  for(;;) {
    let y=(x+a/x)/2n
    if(y>=x)return x
    x=y
  }
}
const u=div(2229n), n=4096n, c=div(246n), mu=div(528n), guard=100000000n
let rise=0n, excess=0n
for(let j=0n;j<=n;j++) {
  const a=u*mu*j/(U*n)
  let p=0n,w=U
  for(let i=1n;i<=40n;i++){
    w=w*a/(i*U)
    if(i%2n)p+=w
  }
  let lo=p*c/mu,hi=lo+guard
  if(hi>=div(685n))throw Error("slope")
  if(j)rise+=hi*U/root(U*U-hi*hi)
  if(j<n)excess+=U*U/(root(U*U-lo*lo)+1n)-U
}
rise=rise*u/(n*U)+guard
excess=2n*excess*u/(n*U)-guard
if(rise>=div(782n)||excess<=div(374n))throw Error("height")
console.log(String(rise/(U/1000000n)),String(excess/(U/1000000n)))
