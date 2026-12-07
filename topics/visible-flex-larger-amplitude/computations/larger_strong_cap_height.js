"use strict";
/* Extra meridian quadrature for the exact polar cap in R1368.
 * Use with Node 18+ in the same directory as larger_strong_cap_enclosure.js.
 * All enclosure values are directed integers at scale 10^30.
 */
const {run,encode}=require("./larger_strong_cap_enclosure.js");
const S=10n**30n,min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const floor=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d);
const ceil=(n,d)=>-floor(-n,d);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const mul=(a,b)=>{const t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(t.reduce(min),S),ceil(t.reduce(max),S)];};
const div=(a,b)=>{if(b[0]<=0n)throw Error('positive denominator required');return [floor(a[0]*S,a[0]>=0n?b[1]:b[0]),ceil(a[1]*S,a[1]>=0n?b[0]:b[1])];};
const I=x=>[BigInt(x)*S,BigInt(x)*S];
function sine(a){
  if(a[0]<0n || a[1]>26n*S/10n)throw Error("angle leaves Taylor region");
  const m=(a[0]+a[1])/2n,w=max(m-a[0],a[1]-m),x=[m,m],x2=mul(x,x);
  let term=x,sum=x,hi;
  for(let n=1;n<=11;n++){
    term=div(mul(term,x2),I((2*n)*(2*n+1)));
    sum=n%2?sub(sum,term):add(sum,term);
    if(n===10)hi=sum[1];
  }
  return [sum[0]-w,hi+w];
}
function isqrt(n){if(n<0n)throw Error("negative square");if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
function heights(){
  const grid=50000,h=[S/BigInt(grid),S/BigInt(grid)],cut=2359n*S/2000n;
  let s=I(0),a=I(0),b=I(0),z0=I(0),z1=I(0),dz=I(0),last;
  const cap=run(grid,(i,r0,r1,U,gamma,amp,p)=>{
    const ds=div(h,p),na=add(a,mul(ds,mul(U,add(gamma,amp)))),nb=add(b,mul(ds,mul(U,sub(gamma,amp))));
    const sa=sine([a[0],na[1]]),sb=sine([b[0],nb[1]]);
    z0=add(z0,mul(ds,sa));z1=add(z1,mul(ds,sb));dz=add(dz,mul(ds,sub(sa,sb)));s=add(s,ds);a=na;b=nb;
    if(s[1]<cut)last={i:i+1,s:s.slice(),z0:z0.slice(),z1:z1.slice(),dz:dz.slice()};
  });
  if(!last||last.i!==cap.lower.i)throw Error("different lower arclength bracket");
  const delta=cut-last.s[0];
  const height0=add(last.z0,[-delta,delta]),height1=add(last.z1,[-delta,delta]);
  const vertical=add(last.dz,[-2n*delta,2n*delta]);
  const horizontal=cap.lower.gap[0];
  if(vertical[0]<=0n || horizontal<=0n)throw Error("axial order");
  const lower=isqrt(horizontal*horizontal+vertical[0]*vertical[0]);
  if(lower<=797n*S/1000n)throw Error("eight-label bound");
  return {grid,lastLowerCell:last.i,horizontalLower:horizontal,height0,height1,vertical,eightLabelLower:lower};
}
if(require.main===module)console.log(JSON.stringify(encode(heights()),null,2));
module.exports={heights};

