'use strict';
function oracle(a,advance,N=512,order=7){
  if(!Number.isSafeInteger(N)||N<16||N>16384||(N&(N-1)))throw Error('dyadic audit mesh required');
  const {SCALE,rational:F,add,sub,mul,div,mag,min,max,z,one,jets}=a;
  const eps=F(1,1n<<45n),startJ=jets([0n,eps[1]],z,true,0);
  const loss=mul(eps,[0n,mag(startJ.A[0])]),err=div(loss,sub(one,loss))[1];
  let P=[SCALE-err,SCALE+err],S=mul(P,jets(eps,z,true,0).F[0]),left=eps,steps=0;
  function travel(to,early){
    while(left[0]<to[0]) {
      const step=min(SCALE/1024n,left[0]/64n), x=left[0]+step;
      const next=x>=to[0]?to:[x,x];
      if(left[1]>=next[0])throw Error('zero Taylor step');
      [P,S]=advance(a,left,next,P,S,early,order).next;left=next;steps++;
    }
  }
  travel(a.d,true);travel(F(1,2),false);
  const intervals=[];
  for(let i=0;i<N;i++){
    const right=F(N+i+1,2*N),h=sub(right,left);
    const J=jets([left[0],right[1]],z,false,0);
    const B=div(S,jets(left,z,false,0).F[0]);
    const weight=mul(h,[0n,mag(J.A[0])]);
    if(weight[1]>=SCALE)throw Error('coarse positive width');
    const cap=div([0n,max(mag(P),mag(B))],sub(one,weight))[1];
    const dp=mul(weight,[cap,cap])[1],pbox=[P[0]-dp,P[1]+dp];
    const fraction=div(jets(left,z,false,0).F[0],jets(right,z,false,0).F[0]);
    if(J.Fv[0][0]<=0n||fraction[1]>=SCALE)throw Error('positive averaging measure required');
    const lastBound=add(mul(fraction,B),mul(sub(one,fraction),pbox));
    const bbox=[min(lastBound[0],B[0]),max(lastBound[1],B[1])];
    const sharpP=add(P,mul([0n,h[1]],mul(J.A[0],bbox)));
    const derivative=mul(div(J.Fv[0],J.F[0]),sub(sharpP,bbox));
    intervals.push({x:left[0],y:right[1],B,derivative});
    travel(right,false);
  }
  return {intervals,steps};
}
function probe(table,lo112,hi112){
  const lo=lo112<<288n,hi=hi112<<288n,t=table.intervals;
  if(lo<t[0].x||hi>t.at(-1).y||lo>hi)throw Error('outside checked half');
  let left=0,right=t.length;
  while(left<right){const m=(left+right)>>1;if(t[m].y<lo)left=m+1;else right=m;}
  const scale=1n<<400n, floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ceil=(a,b)=>-floor(-a,b);
  let bound=null;
  for(let i=left;i<t.length&&t[i].x<=hi;i++){
    const k=t[i],a=lo>k.x?lo-k.x:0n,b=(hi<k.y?hi:k.y)-k.x;
    const l=k.derivative[0],r=k.derivative[1];
    const z=[k.B[0]+floor((l<0n?b:a)*l,scale),k.B[1]+ceil((r>0n?b:a)*r,scale)];
    bound=bound?[bound[0]<z[0]?bound[0]:z[0],bound[1]>z[1]?bound[1]:z[1]]:z;
  }
  if(!bound)throw Error('uncovered cell');
  return [bound[0]>>288n,-((-bound[1])>>288n)];
}
function monitor(original,table,N) {
  let calls=0,pass=0,first=null,least=null,where=null;
  function inspect(a,b,old){
    calls++;const h=probe(table,a[0],b[1]);
    const left=h[0]-old[0],right=old[1]-h[1],margin=left<right?left:right;
    if(margin>=0n)pass++;else if(!first)first=[String(a[0]),String(b[1]),...old.map(String),...h.map(String)];
    if(least===null||margin<least){least=margin;where=[String(a[0]),String(b[1])];}
  }
  original(N,inspect);
  return {N,signedCells:calls,covered:pass,minMargin:String(least),at:where,first};
}
function code(old) {
  const a='function table(end,steps=2048,correlated=false,pointwise=false){',b='BS=hull(B,add(mul(lambda,B),mul(sub(one,lambda),PS)));';
  const e='     const m=metric(j,x,first,PS,BS);let increment=mul(h,m.w);';
  if([a,b,e].some(x=>old.split(x).length!==2))throw Error('unrecognized original signed transport');
  // Arclength and metric evaluation never feed back into this Volterra recurrence.
  return old.replace(a,'function table(end,steps,correlated,pointwise,inspect){')
    .replace(b,b+'inspect(a,b,BS);').replace(e,'a=b;continue;\n'+e);
}
function load(){
  const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),crypto=require('node:crypto');
  const need=(f,h)=>{const b=fs.readFileSync(path.join(__dirname,f));if(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==h)throw Error('unexpected '+f);return b.toString('utf8');};
  const old=need('3f95_short_waist_d2_complete_meridian_reference.cjs','210b0154e9ac4661572d6ecd664c45aa828730c7');
  need('3f95_short_waist_r433_opening_volterra.cjs','597e23c5e2b38908e14fe7390e624acd58ad355b');
  need('3f95_strong_waist_outer_metric_panel_taylor.cjs','de7bc7bad54cd2bbf4067dcf9ca2bfead9be7c1f');
  const m={exports:{}};new vm.Script('(function(require,module){'+code(old)+'\n})').runInThisContext()(require,m);
  const T=require('./3f95_strong_waist_outer_metric_panel_taylor.cjs');
  return {a:T.arithmetic(),advance:T.advance,original:(n,inspect)=>m.exports.table(1,n,true,true,inspect)};
}
module.exports={oracle,probe,code,monitor,load};
if(require.main===module){
  const t=load(),x=oracle(t.a,t.advance);
  for(const n of process.argv.slice(2).map(Number)){const r=monitor(t.original,x,n);console.log(JSON.stringify(r));}
}
