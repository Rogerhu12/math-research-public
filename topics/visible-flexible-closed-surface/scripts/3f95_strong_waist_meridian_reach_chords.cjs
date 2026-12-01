'use strict';
// Necessary chord bounds for fixed b11c circles on the two outer charts.
// Released positions and material labels may subsequently be tested against them.
const V=require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const L=require('./3f95_strong_waist_full_meridian_chord_lengths.cjs');
const {frac:F,scale:S,add,sub,mul,div,sqrt,times,sqr}=V;
function sin15(x){
 // x is positive, at most 3/2. The decreasing alternating terms bracket sin.
 if(x[0]<0n||x[1]*2n>3n*S)throw Error('sine proof domain');
 const y=sqr(x);let t=x,sum=x;
 let lo,hi;
 for(let j=1;j<=7;j++){
  t=div(mul(t,y),F((2*j)*(2*j+1)));
  sum=j%2?sub(sum,t):add(sum,t);
  if(j===6)hi=sum[1];
  if(j===7)lo=sum[0];
 }
 return [lo,hi];
}
function constraints(input,r,eps){
 if(!(r[0]>0n&&eps[0]>=0n&&eps[1]<S))throw Error('radius or strain');
 const out={};
 for(const [key,pair] of Object.entries(input.answers)){
  const length=pair.map(BigInt);
  const xl=div(mul(sqrt(sub(F(1),eps)),[length[0],length[0]]),times(2,r));
  const shortest=mul(times(2,r),sin15(xl));
  const longest=mul(sqrt(add(F(1),eps)),length);
  out[key]={all_crossing_chords_ge:String(shortest[0]),same_angle_chords_le:String(longest[1])};
 }
 return {metric:input.metric,bits:112,n:input.n,r:r.map(String),eps:eps.map(String),out};
}
module.exports={constraints};
if(require.main===module){
 const data=L.run(Number(process.argv[2]||65536));
 console.log(JSON.stringify(constraints(data,F(367,1000),F(1,1000000))));
}
