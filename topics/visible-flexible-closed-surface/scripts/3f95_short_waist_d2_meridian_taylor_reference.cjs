'use strict';
// Tighten the two Volterra endpoint states after each original spatial
// interval. Its original whole-cell enclosures and arclength rule remain
// valid, and the next interval starts from the intersection.
function transport(arithmetic,advance,order=7) {
  const {rational:F,SCALE,one,z,sub,mul,div,mag,jets}=arithmetic;
  const seed=F(1,1n<<45n),A=jets([0n,seed[1]],z,true,0);
  const weight=mul(seed,[0n,mag(A.A[0])]),gap=div(weight,sub(one,weight))[1];
  let P=[SCALE-gap,SCALE+gap],S=mul(P,jets(seed,z,true,0).F[0]),left=seed;
  let count=0,previous=0n;
  function down112(x){return x>>288n;}
  function up112(x){return -((-x)>>288n);}
  function tighten(previousBox,newBox) {
    const lo=down112(newBox[0]),hi=up112(newBox[1]);
    const b=[lo>previousBox[0]?lo:previousBox[0],hi<previousBox[1]?hi:previousBox[1]];
    if(b[0]>b[1])throw Error('disjoint independently enclosed Volterra endpoints');
    return b;
  }
  return function endpoint(right112,early,p112,b112) {
    if(previous>=right112[0])throw Error('out of order exact radial station');previous=right112[0];
    const target=right112.map(x=>x<<288n);
    while(left[0]<target[0]){
      const n=left[0]/64n,limit=SCALE/768n,step=n<limit?n:limit;
      const right=left[0]+step>=target[0]?target:[left[0]+step,left[0]+step];
      if(right[0]<=left[1])throw Error('overlapping integration stations');
      [P,S]=advance(arithmetic,left,right,P,S,early,order).next;left=right;count++;
    }
    const B=div(S,jets(target,z,early,0).F[0]);
    return [tighten(p112,P),tighten(b112,B)];
  };
}
function augmented(raw) {
  const signature='function table(end,steps=2048,correlated=false,pointwise=false){';
  const first='const m=metric(j,x,first,PS,BS);let increment=mul(h,m.w);';
  if(raw.split(signature).length!==2||raw.split(first).length!==2)throw Error('unexpected reference source');
  const average='BS=hull(B,add(mul(lambda,B),mul(sub(one,lambda),PS)));';
  if(raw.split(average).length!==2)throw Error('ambiguous signed mean');
  return raw.replace(average,'BS=trim(B,add(mul(lambda,B),mul(sub(one,lambda),PS)));')
    .replace(signature,'function table(end,steps=2048,correlated=false,pointwise=false,endpoint){')
    .replace(first,'if(j===5 && endpoint) [P,B]=endpoint(b,first,P,B);\n     '+first);
}
function original(a,advance,ref,steps,order=7) {
  return ref.table(1,steps,true,true,transport(a,advance,order));
}
function load() {
  const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),vm=require('node:vm');
  const fname='3f95_short_waist_d2_complete_meridian_reference.cjs';
  const bytes=fs.readFileSync(path.join(__dirname,fname));
  const h=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
  if(h!=='210b0154e9ac4661572d6ecd664c45aa828730c7')throw Error('different original reference '+h);
  const m={exports:{}};
  new vm.Script('(function(require,module){'+augmented(bytes.toString('utf8'))+'\n})').runInThisContext()(require,m);
  const Taylor=require('./3f95_strong_waist_outer_metric_panel_taylor.cjs');
  return {a:Taylor.arithmetic(),advance:Taylor.advance,ref:m.exports};
}
function install(steps) {
  if(!Number.isSafeInteger(steps)||steps<64||steps>16384)throw Error('invalid Taylor reference resolution');
  const target=require('./3f95_short_waist_d2_complete_meridian_reference.cjs'), ordinary=target.table;
  const t=load(), cache=new Map();
  target.table=(end,n,correlated,pointwise)=>{
    if(end!==1||n!==steps||!correlated||!pointwise)return ordinary(end,n,correlated,pointwise);
    const key=String(pointwise);
    if(!cache.has(key))cache.set(key,t.ref.table(1,n,true,pointwise,transport(t.a,t.advance,7)));
    return cache.get(key);
  };
}
module.exports={transport,augmented,original,load,install};
if(require.main!==module && Number(process.env.R395_TAYLOR_MERIDIAN)>0)install(Number(process.env.R395_TAYLOR_MERIDIAN));
if(require.main===module){
  const {a,advance,ref}=load(),steps=Number(process.argv[2]??512),d=original(a,advance,ref,steps);
  const end=d.cells[2].at(-1);
  console.log(JSON.stringify({steps,Q:ref.asNumber(d.Q),lastCellP:ref.asNumber(end.PS),
    lastCellAverage:ref.asNumber(end.BS),probe:ref.lookup(d,5,.805,.805)}));
}
