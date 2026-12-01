'use strict';
// Fixed b11c equals the unmarked R395 target on both outer curved charts.
// Determine length from the metric alone. Every integer pair has scale 2^112.
const G=require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const {frac:F,scale:S,add,sub,mul,div,sqrt,sqr,times,power,parts}=G;
const zero=F(0),one=F(1),d=F(9,200),b=[F(-3883029695,10000000000)[0],F(-3883029692,10000000000)[1]];
const ep=F(1,320000),p=power(F(28,25),4);
function join(a,c){return [a[0]<c[0]?a[0]:c[0],a[1]>c[1]?a[1]:c[1]];}
function absup(a){return a[1]>-a[0]?a[1]:-a[0];}
function speed(v,P){
 const w=sqrt(sub(F(2),sqr(v))), y=mul(v,w);
 const rv=mul(add(F(3,4),times(6,mul(b,power(y,5)))),div(times(2,sub(one,sqr(v))),w));
 const f1=sub(times(2,v),d), z1=mul(F(5,4),f1);
 const corr=mul(ep,mul(sqr(mul(p,P)),add(times(10,sqr(z1)),times(9,sqr(rv)))));
 return sqrt(add(add(sqr(rv),sqr(z1)),corr));
}
function run(n){
 if(!Number.isSafeInteger(1000*n)||n<100)throw Error('invalid panel count');
 const cuts=[0,45,550,640,670,700,735,760,790,820,845,865,885,902,973,1000];
 let P=one,B=one,fl=zero;
 const pieces=[];
 for(let s=1;s<cuts.length;s++){
  const l=cuts[s-1],r=cuts[s];let integral=zero;
  // Each endpoint is built as a fresh exact rational, avoiding drift.
  const count=Math.ceil((r-l)*n/1000);
  for(let i=0;i<count;i++){
   const left=F(l*count+(r-l)*i,1000*count),right=F(l*count+(r-l)*(i+1),1000*count);
   const h=F(r-l,1000*count),v=[left[0],right[1]],early=s===1;
   const A=parts(v,early).A,fr=parts(right,early).F,lambda=div(fl,fr);
   if(lambda[0]<0n||lambda[1]>=S)throw Error('Volterra weight');
   const max0=absup(P)>absup(B)?absup(P):absup(B);
   // On a full panel sup|B| is bounded by max(|B_left|,sup|P|).
   // Thus sup|P| and sup|B| are both at most max0/(1-h sup|A|).
   const bound=div([max0,max0],sub(one,mul(h,[0n,absup(A)])))[1];
   let rangeP=[-bound,bound],rangeB=join(B,rangeP);
   for(let q=0;q<3;q++){
    rangeP=add(P,mul([0n,h[1]],mul(A,rangeB)));
    // The running convex weight is in [lambda_right,1].
    rangeB=add(B,mul([0n,S-lambda[0]],sub(rangeP,B)));
   }
   const nextP=add(P,mul(h,mul(A,rangeB)));
   if(l>=550)integral=add(integral,mul(h,speed(v,rangeP)));
   B=add(mul(lambda,B),mul(sub(one,lambda),rangeP));
   P=nextP;fl=fr;
  }
  pieces.push({l,r,L:integral});
 }
 const answers={};
 for(const left of cuts.filter(x=>x>=550&&x<973)){
  for(const right of [973,1000]){
   let x=zero;
   for(const row of pieces)if(row.l>=left&&row.r<=right)x=add(x,row.L);
   answers[left+'-'+right]=x.map(String);
  }
 }
 return {bits:112,n,metric:'b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db',answers};
}
module.exports={run};
if(require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||32768))));
