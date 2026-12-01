'use strict';
const H=require('./3f95_strong_waist_equator_bearing_physical.cjs');
function spectral(degree=8){
 if(!Number.isInteger(degree)||degree<2)throw Error('invalid temporal order');
 const sources=new Map();
 function build(model,sign,options){
  const data=Array.from({length:degree+1},(_,i)=>H.produce(model,(1-Math.cos(Math.PI*i/degree))/2,sign,options));
  const first=data[0],ks=2*first.degree+1,stride=first.rows.length*9*ks,coef=new Float64Array((degree+1)*stride);
  for(let l=0;l<=degree;l++){const off=l*stride;
   for(let j=0;j<=degree;j++){const mul=(l===0||l===degree?1:2)/degree*(j===0||j===degree?.5:1)*Math.cos(Math.PI*j*l/degree);
    let pos=off;for(const station of data[j].rows)for(const deriv of station.row)for(const axis of deriv)for(const v of axis)coef[pos++]+=mul*v;}}
  return {coef,stride,first,ks};
 }
 function produce(model,t,sign,options){
  const key=JSON.stringify([model.beta,model.bar,sign,...['N','M','degree','cells','sub','end','b4','b8','six'].map(k=>options[k])]);
  if(!sources.has(key))sources.set(key,build(model,sign,options));
  const {first,ks,coef,stride}=sources.get(key),z=1-2*t,beta=new Float64Array(degree+1);
  beta[0]=1;beta[1]=z;for(let j=2;j<=degree;j++)beta[j]=2*z*beta[j-1]-beta[j-2];
  const ans=new Float64Array(stride);
  for(let j=0;j<=degree;j++)for(let k=0;k<stride;k++)ans[k]+=beta[j]*coef[j*stride+k];
  let ptr=0;const rows=first.rows.map(st=>({v:st.v,row:Array.from({length:3},()=>Array.from({length:3},()=>{
    const a=ans.subarray(ptr,ptr+ks);ptr+=ks;return a;}))}));
  return {...first,t,rows};
 }
 function sourcesForIdentity(){return [...sources.entries()].map(([key,{coef}])=>({key,coefficients:coef}));}
 return {produce,sourcesForIdentity,degree};
}
module.exports={spectral};
