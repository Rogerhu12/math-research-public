"use strict";
const G=require("./joint_positive_annulus_guard.cjs"),{algebra}=require("./joint_interface_wiener.cjs"),{signedEndpointSeries}=require("./common_5d3a_centered_signed_interface.cjs");
function audit(){
 const H=algebra(8,G),order=8,S=G.SCALE,coeff=Array(17).fill(0n),abs=n=>n<0n?-n:n;
 for(let k=0;k<=order;k++){const v=(k%2?-1n:1n)*(S/(1n<<BigInt(20+3*k)))+BigInt(3*k+1);coeff[order+k]=v;coeff[order-k]=v;}
 const inputError=171n,p={degree:0,order,parity:0,a:coeff.map(String),error:inputError.toString()},a=signedEndpointSeries(p,H),prim=H.primitive(a),checks=[];
 const co=n=>[1n,0n,-1n,0n][((n%4)+4)%4],si=n=>[0n,1n,0n,-1n][((n%4)+4)%4];
 for(let angle=0;angle<4;angle++)for(let d=0;d<=2;d++)for(const sign of [-1n,1n]){
  const trig=(k,der)=>der===0?co(k*angle):der===1?-BigInt(2*k)*si(k*angle):-(BigInt(2*k)**2n)*co(k*angle);
  let exact=sign*inputError*trig(order,d),center=0n;
  for(let k=-order;k<=order;k++)exact+=coeff[k+order]*trig(k,d);
  for(let k=-H.K;k<=H.K;k++){if(k%2&&a.c[k+H.K])throw Error("Conversion changed angular parity");if(k%2===0)center+=a.c[k+H.K]*H.B*trig(k/2,d);}
  const multiplier=[1n,1024n,2098176n][d],allowed=a.e*H.B*multiplier;
  if(abs(exact-center)>allowed)throw Error("Exact angular derivative escaped weighted conversion");
  checks.push({quarter_pi:angle,derivative:d,sign:Number(sign),passed:true});
 }
 const denominator=1680n;
 for(let angle=0;angle<4;angle++)for(const sign of [-1n,1n]){
  let exact=sign*inputError*(denominator/16n)*si(8*angle),center=0n;
  for(let k=-order;k<=order;k++)if(k)exact+=coeff[k+order]*(denominator/BigInt(2*k))*si(k*angle);
  for(let k=-H.K;k<=H.K;k++)if(k%2===0)center-=prim.c[k+H.K]*H.B*denominator*si(k/2*angle);
  if(abs(exact-center)>prim.e*H.B*denominator)throw Error("Exact zero-mean primitive escaped weighted conversion");
  checks.push({quarter_pi:angle,primitive:true,sign:Number(sign),passed:true});
 }
 return {checks:checks.length,all_passed:true,retained_physical_order:8,input_physical_order:16,nonzero_discarded_modes:true};
}
module.exports={audit};if(require.main===module)console.log(JSON.stringify(audit()));
