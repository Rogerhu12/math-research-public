'use strict';
const I=require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const {frac:F,add,mul,sqr,sqrt,sub}=I,zero=F(0);
function dyadic(x){
 const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x,false);const w=v.getBigUint64(0),e=Number((w>>52n)&2047n);
 if(e===2047)throw Error('nonfinite binary coefficient');
 let n=w&((1n<<52n)-1n);if(e)n+=1n<<52n;if(w>>63n)n=-n;
 const p=e?e-1075:-1074;return p>=0?F(n<<BigInt(p)):F(n,1n<<BigInt(-p));
}
function witness(c,donor){
 if(c.length!==1620||donor.length!==9*33*9*55)throw Error('unexpected complete tensor');
 const magnitudes=[],vectors=[];
 for(const t of [0,1]){const v=[zero,zero,zero];
  for(let j=0;j<3;j++)for(let k=2;k<=26;k+=4){
   const sign=(k-2)%8===0?1:-1;
   for(let h=0;h<9;h++)v[j]=add(v[j],mul(F(sign*(t&&h%2?-1:1)),dyadic(donor[h*33*9*55+j*55+2*k])));
   if(k<=7)for(let h=0;h<4;h++)for(const r of [0,1,3,5,7])v[j]=add(v[j],mul(F(sign*(t&&h%2?-1:1)),dyadic(c[3*(135*h+15*r+2*k)+j])));
  }
  vectors.push(v.map(q=>q.map(String)));magnitudes.push(sqrt(v.map(sqr).reduce(add,zero)));
 }
 const dx=sub(magnitudes[1],magnitudes[0]),lo=dx[0]>-dx[1]?dx[0]:-dx[1];return {vectors,magnitudes:magnitudes.map(v=>v.map(String)),lower:String(lo),denominator:String(I.scale),display:Number(lo)/Number(I.scale)};
}
module.exports={dyadic,witness};