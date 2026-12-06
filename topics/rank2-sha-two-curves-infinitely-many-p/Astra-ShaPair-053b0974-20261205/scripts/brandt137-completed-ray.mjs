// node scripts/brandt137-completed-ray.mjs
// Optionally set BRANDT137_SOURCE to the original R108 certificate.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
const path=process.env.BRANDT137_SOURCE||new URL("./brandt137-certificate.mjs",import.meta.url);
const original=readFileSync(path,"utf8");
const library=original.slice(0,original.indexOf("const requested="));
const {mod,power,legendre,dyadicIdentity,evaluateState,action,conjugate,pairsByNorm,eigenvalue}=
  Function("console",library+"\nreturn {mod:residue,power,legendre,dyadicIdentity,evaluateState,action,conjugate,pairsByNorm,eigenvalue};")({log(){}});
const table=[[-2,-3,-1,0,1,2,0,-1,4,2,1,2,0,-3,0,-1,-1],[0,2,-4,0,0,-2,-2,0,0,0,0,2,2,0,4,0,-2]];
const logs=new Array(137);for(let a=1,k=0;k<136;k++,a=3*a%137) logs[a]=k;
const product=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const bar=([a,b])=>[a,-b];
const add=(a,b)=>a.map((x,j)=>x+b[j]);
const sub=(a,b)=>a.map((x,j)=>x-b[j]);
function hecke(n){
 let out=[1,0],left=n;
 for(let ell=2;ell<=left;ell++){
  if(left%ell)continue;
  const ae=eigenvalue(ell),ce=ell*legendre(ell);
  let h=[1,0],prev=[0,0];
  while(left%ell===0){left/=ell;const next=sub(product(ae,h),prev.map(x=>ce*x));prev=h;h=next;}
  out=product(out,h);
 }
 return out;
}
function evaluate(Q,n){
 const maximum=n*Q,reps=pairsByNorm(maximum),candidates=reps[Q];
 let i=1;while(i*i%Q!==Q-1)i++;
 const pi=candidates.find(([a,b])=>mod(a,2)===1&&mod(a+b,4)===1&&mod(a+i*b,Q)===0);
 const minimum=x=>Math.min(x,Q-x,x*i%Q,Q-x*i%Q);
 const quotient=(a,b)=>a*power(b,Q-2,Q)%Q;
 function plus(a,b){return mod(a+i*b,Q)}
 const old=(A,B)=>{const [state,e]=action(conjugate([...A,...B].map(x=>2*x)),dyadicIdentity,0);return evaluateState(state).map(x=>e*x);};
 function charts(A,B){
  const a=plus(...A),b=plus(...B),aa=plus(...bar(A)),bb=plus(...bar(B));
  const left=[a,bb,b,aa].map(Boolean);
  const yFirst=left[0]&&left[1]? minimum(power(quotient(a,bb),2,Q)) : 0;
  const ySecond=left[2]&&left[3]? minimum(power(quotient(b,aa),2,Q)) : 0;
  // In G_Q the fixed factor -1 in each squared label is trivial.
  const both=left.every(Boolean)?minimum(quotient(a*b%Q,aa*bb%Q)):0;
  if(both){assert.equal(yFirst,both);assert.equal(ySecond,both);}
  const v=a||bb?[a,mod(-bb,Q)]:[b,aa];
  const physical=v.every(Boolean)?minimum(power(i*quotient(...v)%Q,2,Q)):0;
  assert.equal(physical,yFirst||ySecond);
  return {physical,yFirst,ySecond,both};
 }
 const bins=()=>Array.from({length:Q},()=>[0,0]);
 const addBin=(a,b,v)=>{if(b)a[b]=add(a[b],v);};
 const residual=bins(),primitive=bins(),first=bins(),second=bins(),both=bins(),boundary=bins();
 const oldField=([a,b])=>mod(a-37*b,137);
 for(let m=0;m<=maximum;m++)for(const A of reps[m])for(const B of reps[maximum-m]){
  const c=charts(A,B);
  addBin(residual,c.physical,old(A,B));
  const a=oldField(A),b=oldField(B);if(!a||!b)continue;
  const odd=m%2?m:maximum-m,s=mod(odd,8)===1?1:-1;
  const theta=table.map(row=>s*legendre(a)*row[mod(logs[b]-logs[a],17)]);
  addBin(first,c.yFirst,theta);addBin(second,c.ySecond,theta);addBin(both,c.both,theta);
 }
 for(let m=0;m<=Q;m++)for(const A of reps[m])for(const B of reps[Q-m]){
  addBin(primitive,charts(A,B).physical,old(A,B));
 }
 if(n%Q)for(let m=0;m<=n;m++)for(const A of reps[m])for(const B of reps[n-m])for(const t of [pi,bar(pi)]){
  const Ap=product(A,t),Bp=product(B,bar(t));
  addBin(boundary,charts(Ap,Bp).physical,old(Ap,Bp));
 }
 const lam=hecke(n),report=[];
 for(let b=1;b<Q;b++){
  const completed=sub(add(first[b],second[b]),both[b]);
  assert.ok(completed.every((x,j)=>x===residual[b][j]));
  const expected=product(lam,primitive[b]);
  assert.ok(completed.every((x,j)=>x===expected[j]));
  if(n%Q){
    const defect=sub(completed,both[b]);
    assert.ok(defect.every((x,j)=>x===boundary[b][j]));
    if(defect.some(Boolean))report.push([b,...defect.map(x=>x/32)]);
  }
 }
 return {Q,n,lambda:lam,defect:report};
}
for(const [Q,n] of [[41,17],[73,17],[89,17],[89,33],[89,41],[89,73],[17,17],[17,289],[17,697],[41,41],[73,73],[89,89]]){
 const row=evaluate(Q,n);if(Q===41&&n===17)assert.deepEqual(row.defect,[[2,-1,0],[4,-1,2],[16,1,0]]);
 console.log(JSON.stringify(row));
}

