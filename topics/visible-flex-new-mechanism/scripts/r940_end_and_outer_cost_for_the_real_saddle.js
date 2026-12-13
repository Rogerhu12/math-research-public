// Node. Fixed-point bounds for an additional portion of the moving shoulder.
"use strict";
const U=10n**20n,R=z=>BigInt(z)*U/10000n
const b=R(10100),r=R(12300),B=R(22400),P=R(12900),L=R(22000),A=R(19500),E=R(12400),M=r+2n*b
function trig(t){
  let c=0n,s=0n,z=U
  for(let j=0n;j<=40n;j++){
    if(j%2n)s+=j%4n===1n?z:-z;else c+=j%4n===0n?z:-z
    z=z*t/((j+1n)*U)
  }
  return [c,s]
}
function terminal(e){
 const p=r+b*(U-trig(e*U/b)[0])/U, l=R(35000)
 let nodes=0,leaves=0,small=U,maxdepth=0
 function cell(a,d,v,w,depth){
  nodes++
  if(depth>42)throw Error("terminal "+[a,d,v,w])
  const [c,s]=trig(a),j=trig(d)[0],f=b*(U-trig(w)[0])/U
  const h=b*v/U>e?v-e*U/b:0n
  const g=b*b*(h*h/U-2n*(U-trig(h)[0]))/(U*U)
  const q=(2n*(l-r*d/U)*((p*s-r*a)/U)+2n*p*(r+f)*(U-j)/U-r*r*a*a/(U*U))/U
  if(g-q>100000000000000n){
    if(g-q<small)small=g-q
    leaves++;maxdepth=Math.max(maxdepth,depth);return
  }
  if(d-a>w-v){const z=(a+d)/2n;cell(a,z,v,w,depth+1);cell(z,d,v,w,depth+1)}
  else{const z=(v+w)/2n;cell(a,d,v,z,depth+1);cell(a,d,z,w,depth+1)}
 }
 cell(R(500),A,0n,314159265358979323847n,0)
 console.log(nodes,leaves,maxdepth,String(small))
}
terminal(R(260))
function outside(){
 const total=P+L+M*A/U+E,phi=R(18700),x=P+r*phi/U
 let low=100n*U,count=0
 for(let k=0n;k<=64n;k++){
   const h=L*k/64n,[c,s]=trig(phi-h*U/r)
   for(let j=0n;j<=128n;j++){
     let sigma=total*j/128n,t0=(sigma-P)*U/M
     let x0=sigma-2n*b*(t0<0n?0n:t0>A?A:t0)/U
     let z=sigma-P-h,t=z*U/M
     if(t<0n)t=0n
     if(t>A)t=A
     let [ct,st]=trig(t)
     const w=z-M*t/U
     const dx=(M*st-r*s+ct*w)/U,dz=(r*c-M*ct+st*w)/U
     let e=(x0>x?x0-x:x-x0)-R(900)
     if(e<0n)e=0n
     const q=(e*e-dx*dx-dz*dz)/U+R(167000)-R(1400)**2n/U
     const rest=q*q/U-4n*R(1400)**2n*(dx*dx+dz*dz)/(U**3n)
     if(q<U/10n||rest<U/10n)throw Error("outer")
     count++;if(rest<low)low=rest
   }
 }
 console.log(count,String(low))
}
outside()
