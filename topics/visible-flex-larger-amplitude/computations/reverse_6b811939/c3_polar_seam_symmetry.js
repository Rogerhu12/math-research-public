'use strict';
const A=require('./threefold_interval_v2'),P=require('./c3_finite_cap_enclosure'),C=require('./c3_cap_height_band');
const {add,sub,mul,div,frac,neg,zero,unit,sqrt}=A;
function inspect(get,extra){
 const [c,b,saved]=C.input.N,cut=1.65,core=get('target').L;
 if(!(core>1.57&&core<1.59))throw Error('unexpected old strip length');
 const old=add(A.hull(P.exact(core),frac(158,100)),sub(P.exact(saved),P.exact(cut))),L=add(old,mul(P.exact(C.input.lambda),sub(P.exact(C.input.S[2]),P.exact(.52))));
 // The radial nodes and stored strip length use floating additions. These
 // intervals additionally allow disjoint independent length errors of 1e-6.
 const pad=x=>add(x,[-(A.B/1000000n+1n),A.B/1000000n+1n]),parts=[[get('weak').z,13,5,19,pad(old)],[get('both').z,16,5,19,pad(L)],[get('selected').z,19,7,23,pad(L)]];
 if(extra)parts.push([extra.z,extra.k,extra.j,extra.d,pad(L)]);
 const rad=P.radial(c,b,cut),[r,,bcut]=rad.y,g=div(unit,sqrt(sub(unit,mul(P.exact(c),mul(r,r))))),a=mul(r,bcut);
 function jump(sign){
  let x=zero,z=zero;for(const [word,k,j,d,l] of parts){const start=(k-1)*d;if(word.length!==k*d)throw Error('unexpected shape width');
   let ex=P.exact(word[start]),ez=P.exact(word[start+1]);for(let m=1;m<=j;m++){const co=sign===1||m%2===0?1:-1,f=frac(co);ex=add(ex,mul(f,P.exact(word[start+2+3*(m-1)])));ez=add(ez,mul(f,P.exact(word[start+4+3*(m-1)])));}
   const h=div(frac(k+3),l),scale=mul(h,mul(h,h));x=add(x,mul(scale,ex));z=add(z,mul(scale,ez));}
  const i=sign===1?3:7,[ur,uz]=rad.y.slice(i,i+2),n=sub(g,mul(a,frac(sign)));return mul(n,sub(mul(ur,z),mul(uz,x)));}
 const pos=jump(1),neg=jump(-1),difference=sub(pos,neg);if(difference[0]<=0n&&difference[1]>=0n)throw Error('curvature jet comparison inconclusive');
 return {steps:rad.count,inputLengths:[A.out(pad(old)),A.out(pad(L))],jumps:[A.out(pos),A.out(neg)],difference:A.out(difference),numerator:difference.map(String),denominator:String(A.B)};
}
module.exports={inspect};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8'));console.log(JSON.stringify(inspect(get)));}
