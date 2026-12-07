// node r152-fixed-old-spectral-coefficients.mjs, alongside the original certificate.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
const original=readFileSync(process.env.BRANDT137_SOURCE ||
  new URL("./brandt137-certificate.mjs",import.meta.url),"utf8");
const cut=original.indexOf("const requested=");
assert.ok(cut>0);
const {dimension,numberOfStates,roots,find,rootIndex,signs,impossible,actual,legendre,
  dyadicClasses,norm,brandt,modulus,imaginaryUnit}=
  Function("console",original.slice(0,cut)+
    "\nreturn {dimension,numberOfStates,roots,find,rootIndex,signs,impossible,actual,legendre,dyadicClasses,norm,brandt,modulus,imaginaryUnit}")({log(){}});
assert.equal(dimension,142);
const aR=[-2,-3,-1,0,1,2,0,-1,4,2,1,2,0,-3,0,-1,-1];
const aI=[0,2,-4,0,0,-2,-2,0,0,0,0,2,2,0,4,0,-2];
const oldLog=[];
for(let r=1,k=0;k<136;k++,r=r*3%137){assert.equal(oldLog[r],undefined);oldLog[r]=k;}
const raw=new Map;
for(const [s,c] of [[0,1],[1,1],[2,-1],[5,-1]])for(let r=0;r<=137;r++){
  const weight=Array(17).fill(0);
  if(r>0&&r<137){let k=oldLog[r]%17;weight[k]++;weight[(17-k)%17]+=legendre(r);}
  const state=138*s+r, root=find(state);
  const val=weight.map(x=>x===0?0:x*c*signs[state]);
  if(impossible[root])assert.ok(val.every(x=>x===0));
  if(raw.has(root))assert.deepEqual(val,raw.get(root));
  raw.set(root,val);
}
assert.equal(raw.size,72);
const re=Array(17).fill(0),im=Array(17).fill(0);
let denominator=0,covered=0;const mult=Array(dimension).fill(0);
for(let state=0;state<numberOfStates;state++){
  const root=find(state);
  assert.equal(raw.has(root),norm(dyadicClasses[Math.floor(state/138)])%4===1);
  if(impossible[root])continue;
  const i=rootIndex.get(root),[a,b]=actual[i];
  mult[i]++;
  denominator+=a*a+b*b;
  if(!raw.has(root)){assert.equal(a*a+b*b,0);continue;}
  covered++;
  const v=raw.get(root);
  for(let k=0;k<17;k++){re[k]+=v[k]*a;im[k]-=v[k]*b;}
}
for(const ell of [3,5]){
 const T=brandt(ell),chi=legendre(ell);
 for(let i=0;i<dimension;i++)for(let j=0;j<dimension;j++)
   assert.equal(mult[i]*T[i][j]-chi*mult[j]*T[j][i],0);
}
assert.equal(covered,1656);assert.equal(denominator,5376);
assert.deepEqual(re,aR.map(x=>96*x));assert.deepEqual(im,aI.map(x=>x===0?0:-96*x));
assert.equal(aR.reduce((s,x,i)=>s+x*x+aI[i]**2,0),112);
console.log(JSON.stringify({states:numberOfStates,dimension,covered,roots:raw.size,denominator,re,im}));
