'use strict';
const assert=require('assert');
let seed=13;
function rnd(){seed=(1664525*seed+1013904223)>>>0;return BigInt((seed>>>10)%17-8)}
const v=()=>[rnd(),rnd(),rnd()];
const dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0n);
const plus=(a,b)=>a.map((x,i)=>x+b[i]);
const minus=(a,b)=>a.map((x,i)=>x-b[i]);
const n=a=>dot(a,a);
const zero=[0n,0n,0n];
let passes=0, anchors=[0,0], negative=0;
for(let j=0;j<480;j++){
 const a=v(),b=v(),p=v(),q=v(),x=v(),y=v();
 for(const sign of [-1,1]){
  const [c,e,d,g,t,u]=sign===1?[a,b,p,q,x,y]:[b,a,q,p,y,x];
  const base=n(c)-n(e), goal=base+7n;
  const truth=(w,z)=>n(plus(c,w))-n(plus(e,z));
  const yz=truth(d,g);
  if(yz<=goal)continue;
  const active=base-n(d)+n(g)<=goal, anchor=active?g:zero;
  const intercept=base-n(d)+n(anchor);
  const lin=(w,z)=>intercept+2n*dot(plus(c,d),w)-2n*dot(plus(e,anchor),z);
  const upper=(w,z)=>truth(w,z)+n(minus(z,anchor));
  assert(intercept<=goal && lin(d,g)>=yz && yz>goal);
  assert.strictEqual(upper(t,u)-lin(t,u),n(minus(t,d)));
  assert.strictEqual(upper(t,u)-truth(t,u),n(minus(u,anchor)));
  assert.strictEqual(lin(d,g),yz+n(minus(g,anchor)));
  passes++;anchors[Number(active)]++;negative+=Number(sign<0);
 }
}
assert(passes>300 && Math.min(...anchors)>20 && negative>100);
console.log(JSON.stringify({rejected_signed_rays:passes,positive:passes-negative,negative,zero_anchor:anchors[0],witness_anchor:anchors[1],exact:true}));
