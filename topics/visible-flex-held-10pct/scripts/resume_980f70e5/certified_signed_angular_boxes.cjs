"use strict";
// Full radial Bernstein rows and complete closed angular boxes.
// The frozen polynomial core is imported unchanged. Its uniform remainder is
// added as a function ball and is never differentiated.
const P=require("./certified_signed_polynomial.cjs"),G=require("./joint_positive_annulus_guard.cjs");
const S=P.SCALE,abs=P.abs,floor=P.floor,ceil=P.ceil;
if(G.SCALE!==S)throw Error("Different directed scales");
const weightCache=new Map(),trigCache=new Map(),rowCache=new WeakMap();
function bernsteinWeights(n){
 if(weightCache.has(n))return weightCache.get(n);
 const choose=(a,b)=>{let v=1n;for(let j=1;j<=b;j++)v=v*BigInt(a+1-j)/BigInt(j);return v;};
 const gcd=(a,b)=>{while(b){const t=a%b;a=b;b=t;}return a;};
 const coefficients=Array.from({length:n+1},(_,j)=>choose(n,j));
 const denominator=coefficients.reduce((a,b)=>a/gcd(a,b)*b,1n);
 const rows=Array.from({length:n+1},(_,i)=>Array.from({length:i+1},(_,j)=>choose(i,j)*(denominator/coefficients[j])));
 const value={denominator,rows};weightCache.set(n,value);return value;
}
function radialRows(p){
 if(rowCache.has(p))return rowCache.get(p);
 if(!(p instanceof P.Poly))throw Error("A frozen signed polynomial ball is required");
 const {denominator,rows}=bernsteinWeights(p.degree),width=2*p.order+1;
 const numerator=rows.map(row=>Array.from({length:p.order+1},(_,k)=>{
  let sum=0n;for(let j=0;j<row.length;j++)sum+=p.a[j*width+p.order+k]*row[j];return sum;
 }));
 const value={denominator,numerator};rowCache.set(p,value);return value;
}
function exactTrigTable(n){
 if(trigCache.has(n))return trigCache.get(n);
 if(!Number.isInteger(Math.log2(n))||n<8||n>8192)throw Error("Power-of-two angular table required");
 const one=G.q(1),zero=G.q(0),two=G.q(2);let c=zero;
 for(let m=4;m<n;m*=2)c=one.add(c).div(two).sqrt();
 const s=one.sub(c.mul(c)).sqrt(),table=[];let x=one,y=zero;
 for(let j=0;j<n;j++){
  table.push(Object.freeze([Object.freeze(x),Object.freeze(y)]));
  const nx=x.mul(c).sub(y.mul(s)),ny=x.mul(s).add(y.mul(c));x=nx;y=ny;
 }
 Object.freeze(table);trigCache.set(n,table);return table;
}
function enclose(p,{boxes=64,frequency=2}={}){
 if(!Number.isInteger(Math.log2(boxes))||boxes<4||boxes>4096||![1,2].includes(frequency))throw Error("Invalid complete angular partition");
 const {denominator,numerator}=radialRows(p),trig=exactTrigTable(2*boxes),D=113n*BigInt(boxes),common=S*denominator;
 const ranges=Array.from({length:boxes},()=>[null,null]);
 for(const row of numerator){
  let sum0=0n,sum1=0n,sum2=0n;
  for(let k=1;k<=p.order;k++){const a=2n*abs(row[k]),f=BigInt(frequency*k);sum0+=a;sum1+=a*f;sum2+=a*f*f;}
  const constant=p.parity?0n:row[0],globalLow=floor(constant-sum0,denominator),globalHigh=ceil(constant+sum0,denominator);
  const derivative=ceil(sum1,denominator),second=ceil(sum2,denominator),lip=ceil(derivative*355n,D),quadratic=ceil(second*355n*355n,2n*D*D);
  for(let box=0;box<boxes;box++){
   let lo=constant*S,hi=lo,dlo=0n,dhi=0n;
   for(let k=1;k<=p.order;k++){
    const f=frequency*k,index=(f*(2*box+1))%(2*boxes),[c,s]=trig[index],a=BigInt(p.parity?-2:2)*row[k],v=p.parity?s:c,d=p.parity?c:s,ad=BigInt(p.parity?f:-f)*a;
    if(a>=0n){lo+=a*v.l;hi+=a*v.h;}else{lo+=a*v.h;hi+=a*v.l;}
    if(ad>=0n){dlo+=ad*d.l;dhi+=ad*d.h;}else{dlo+=ad*d.h;dhi+=ad*d.l;}
   }
   const centerLow=floor(lo,common),centerHigh=ceil(hi,common),derivativeLow=floor(dlo,common),derivativeHigh=ceil(dhi,common);
   const dc=abs(derivativeLow)>abs(derivativeHigh)?abs(derivativeLow):abs(derivativeHigh),taylor=ceil(dc*355n,D)+quadratic,radius=lip<taylor?lip:taylor;
   const low=centerLow-radius>globalLow?centerLow-radius:globalLow,high=centerHigh+radius<globalHigh?centerHigh+radius:globalHigh;
   if(low>high)throw Error("Inconsistent directed angular box");
   if(ranges[box][0]===null||low<ranges[box][0])ranges[box][0]=low;
   if(ranges[box][1]===null||high>ranges[box][1])ranges[box][1]=high;
  }
 }
 for(const range of ranges){range[0]-=p.error;range[1]+=p.error;}
 return {scale:S,boxes,frequency,period:"2*pi",radial_domain:[0,1],ranges};
}
function globalRange(boxes){return [boxes.ranges.reduce((a,r)=>r[0]<a?r[0]:a,boxes.ranges[0][0]),boxes.ranges.reduce((a,r)=>r[1]>a?r[1]:a,boxes.ranges[0][1])];}
function serializable(result){return {...result,scale:result.scale.toString(),ranges:result.ranges.map(([a,b],index)=>({index,turns:[[index,result.boxes],[index+1,result.boxes]],lower:a.toString(),upper:b.toString()}))};}
module.exports={enclose,globalRange,serializable};
