"use strict";
// All reductions use the original 71 calibration and its marked orbit.
const {orbit,rotate,leadingProduct,addPoints,negatePoint,pointKey,times,cm,D,P9,
  elem,mul,add,scale,equal,power,inverse,one,zero,check}=
  require("./e24-primitive-orbit-steinberg-certificate.js");
const m=[2,1,-1,-2,-1,1];
const range=n=>Array.from({length:n},(_,i)=>i);
function annihilator(P) {
  let binary=times(P,9), ternary=times(P,8), i=0, j=0;
  while (binary) {binary=times(binary,2); i++;}
  while (ternary) {ternary=cm(ternary,1,2); j++;}
  return [i,j];
}
const counts=range(6).map(k=>{
  const table=range(4).map(()=>Array(5).fill(0));
  for (const T of orbit) {
    const [i,j]=annihilator(addPoints(rotate(T,k),negatePoint(orbit[0])));
    table[i][j]++;
  }
  return table;
});
function kernelValuations(i,j) {
  // a,b,n,h represent the norm up to a root of unity as 2^a 3^b W^n(1-W)^h.
  let a=0,b=0,n=1,h=0;
  for (let k=0;k<i;k++) [a,b,n,h]=[4*a-6*(n+h),4*b+6*n,0,n+h];
  for (let k=0;k<j;k++) [a,b,n,h]=[3*a-6*(n+h),3*b+3*n,n,-n];
  return [a+(3+6*i)*h,b+(4+3*j)*h];
}
function primitiveValuations(i,j) {
  const result=kernelValuations(i,j);
  for (const [s,t] of [[1,0],[0,1],[1,1]]) if(i>=s&&j>=t) {
    const old=kernelValuations(i-s,j-t);
    for (let h=0;h<2;h++)result[h]+=(-1)**(s+t)*old[h];
  }
  return result;
}
const phi=(i,j)=>(i?3*4**(i-1):1)*(j?2*3**(j-1):1);
const positive=counts.map(table=>[0,1].map(h=>{
  // 2592 is divisible by every phi(i,j); do the averaging integrally.
  let scaled=0;
  for (let i=0;i<4;i++) for (let j=0;j<5;j++) {
    scaled+=432*table[i][j]*(2592/phi(i,j))*primitiveValuations(i,j)[h];
  }
  check(scaled%2592===0,"valuation");
  return scaled/2592;
}));
const native=m.map((_,k)=>[0,1].map(h=>
  m.reduce((s,v,j)=>s+v*positive[(k-j+6)%6][h],0)));
check(native.every(([a,b],j)=>a===216*m[j]&&b===288*m[j]),"native valuations");

const product=range(6).map(()=>one);
for (const T of orbit) for(let j=0;j<6;j++) {
  product[j]=mul(product[j],leadingProduct(rotate(T,j))[1]);
}
const exp=(x,n)=>n>=0?power(x,n):inverse(power(x,-n));
const nativeResidue=m.map((v,j)=>m.reduce((s,a,i)=>mul(s,exp(product[(j+i)%6],a)),
  exp(elem(-648),72*v)));
check(nativeResidue.every((t,j)=>equal(t,exp(elem(648),72*m[j]))),"root of unity");

const marked=new Map(), base18=addPoints(D,P9), lowPoints=new Map();
for(const T of orbit)for(let j=0;j<6;j++)marked.set(pointKey(rotate(T,j)),m[j]);
for(let i=0;i<18;i++)for(let j=0;j<18;j++){
  const P=cm(base18,i,j);
  lowPoints.set(pointKey(P),P);
}
check(lowPoints.size===324,"full level 18");
const spectrum={}, negativeRoots=[], primitive18=[];
for(const P of lowPoints.values()){
  const v=orbit.reduce((s,T)=>s+(marked.get(pointKey(addPoints(P,T)))||0),0);
  const tag=annihilator(P).join(",");
  const row=spectrum[tag]||{};
  row[v]=(row[v]||0)+1;
  spectrum[tag]=row;
  if(v===-96)negativeRoots.push(P[0]);
  if(tag==="1,4")primitive18.push([P,v/48]);
}
const expected={"0,0":{"864":1},"1,0":{"-288":3},"0,1":{"-432":2},
  "1,1":{"144":6},"1,4":{"48":108,"-96":54}};
for(const [tag,row] of Object.entries(spectrum)){
  for(const [v,n] of Object.entries(row))if(v!=="0")check(expected[tag]?.[v]===n,"divisor table");
}
check(negativeRoots.length===54,"negative orbit");
const doubled=new Set(primitive18.filter(([,v])=>v===-2).map(([P])=>pointKey(times(P,2))));
check(doubled.size===54,"dyadic projection");
// Check every multiplicity of the unprojected signed return.
const directReturn=new Map();
for(const [P,v] of primitive18)for(const T of orbit){
  const id=pointKey(addPoints(P,negatePoint(T)));
  directReturn.set(id,(directReturn.get(id)||0)+v);
}
for(const [id,v] of marked)directReturn.set(id,(directReturn.get(id)||0)+3*v);
check([...directReturn.values()].every(v=>v===0),"unprojected return");
const Q=["-5159780352","46438023168","-185752092672","421812043776","-611433971712","617238724608","-477279682560","315714060288","-186074578944","85870927872","-21579706368","-4743235584","8131580928","-3867595776","867801600","-640680192","608767488","-121398912","-127795968","104011776","-41492736","11307600","-2210976","323352","-37044","2700","-108","1"].map(BigInt);
const cubeRoot=elem(3n**47n);
for(const x of negativeRoots){
  const scaled=scale(mul(cubeRoot,x),-1);
  const value=Q.reduceRight((s,a)=>add(mul(s,scaled),elem(a)),zero);
  check(equal(value,zero),"marked factor");
}

function trim(a){while(a.length&&a[a.length-1]===0n)a.pop();return a;}
const sP=(a,k)=>trim(a.map(x=>x*k));
const aP=(a,b)=>trim(range(Math.max(a.length,b.length)).map(i=>(a[i]||0n)+(b[i]||0n)));
const subP=(a,b)=>aP(a,sP(b,-1n));
function mP(a,b){
  if(!a.length||!b.length)return [];
  const z=Array(a.length+b.length-1).fill(0n);
  a.forEach((v,i)=>b.forEach((w,j)=>z[i+j]+=v*w));
  return trim(z);
}
const pP=(a,n)=>n===0?[1n]:mP(a,pP(a,n-1));
function quotient(a,b) {
  check(b[b.length-1]===1n,"monic divisor");
  const rem=a.slice(), out=Array(Math.max(a.length-b.length+1,0)).fill(0n);
  while(rem.length>=b.length){
    const i=rem.length-b.length,v=rem[rem.length-1];
    out[i]=v;
    b.forEach((w,j)=>rem[i+j]-=v*w);
    trim(rem);
  }
  check(!rem.length,"inexact polynomial division");
  return out;
}
const x=[0n,1n], b=-3n;
const n3=aP(aP(pP(x,9),sP(pP(x,6),-96n*b)),aP(sP(pP(x,3),48n*b**2n),[64n*b**3n]));
const d3=sP(mP(pP(x,2),pP(aP(pP(x,3),[4n*b]),2)),9n);
const n6=subP(pP(n3,4),sP(mP(n3,pP(d3,3)),8n*b));
const d6=sP(mP(d3,aP(pP(n3,3),sP(pP(d3,3),b))),4n);
const primitive=quotient(subP(pP(n6,3),sP(pP(d6,3),12n)),subP(pP(n3,3),sP(pP(d3,3),12n)));
check(primitive.length===82&&quotient(primitive,Q).length===55,"exact primitive factor");
console.log(JSON.stringify({native,nativeResidue:nativeResidue.map(t=>t.map(Number)),spectrum,
  primitiveDegree:primitive.length-1,negativeDegree:Q.length-1}));