'use strict';
// An entire-function enclosure of the true R449 scalar shooting parameter.
const fs=require('fs'),path=require('path'),vm=require('vm'),crypto=require('crypto');
const read=n=>fs.readFileSync(path.join(__dirname,n),'utf8');
const src=read('3f95_strong_waist_positive_variable_collar.cjs');
if(crypto.createHash('sha256').update(src).digest('hex')!=='0e7199bfe2bb18a1131042f5558a0a2263f894d96c18d8beff5974fae242fbac')throw Error('R449 source');
const cp=[0.4981802225607076,0.1903605598954601,0.0018563577712415549,-0.00015824807448128469,
  1.2574236272634878e-05,-9.173419491794931e-07,5.9377760527786084e-08,-3.1248004808636786e-09];
const names='prepareSoft,global,pt,hull,rat,add,sub,mul,div,sq,sqrt,neg,abs,dot,dim,cz,local,arrAdd,mat,act,zero,one';
const Q=vm.runInNewContext(src+';({'+names+'})',{require,module:{exports:{}},__dirname});
const {pt,hull,rat,add,sub,mul,div,sq,sqrt,neg,abs,dim,cz,local,arrAdd,mat,act,zero,one}=Q;
const PI=hull(rat(3141592653589793,1e15),rat(3141592653589794,1e15));
function poly(x){
 let a=zero,b=zero;
 for(let j=cp.length-1;j>=1;j--){const v=add(pt(cp[j]),sub(mul(mul(pt(2),x),a),b));b=a;a=v;}
 return add(pt(cp[0]),sub(mul(x,a),b));
}
function residual(pre,x){
 const f=add(rat(3,20),mul(rat(1,20),x)),b=poly(x);
 const mix=q=>({w0:q.ww[0].map((v,i)=>v.plus(q.ww[1][i].scale(f)).plus(q.ww[2][i].scale(b))),w1:dim(3,()=>cz(zero)),p:q.p});
 let d=dim(9,()=>zero);
 for(const c of pre.cells){
  const e=local(mix(c.lo),mix(c.box),one,zero,pre.h)[0];
  d=arrAdd(d,arrAdd(e,mat(d,e)));
 }
 return act(d,[neg(div(sqrt(pt(3)),pt(2))),rat(1,2),zero])[1];
}
function run(n=512,N=40,degree=19){
 if(n<256||N<degree*2||degree<1)throw Error('partition/order');
 const pre=Q.prepareSoft(n),branch=Q.global(pre,128);
 const slope=Math.min(...branch.rows.map(v=>v.sr[0]));
 if(slope<=0)throw Error('shooting derivative');
 // The polynomial and the true zero stay in the original connected slope rectangles.
 let dev=add(pt(abs(sub(pt(cp[0]),rat(199,400)))),pt(abs(sub(pt(cp[1]),rat(77,400)))));
 for(let j=2;j<cp.length;j++)dev=add(dev,pt(Math.abs(cp[j])));
 if(dev[1]>=.034)throw Error('shoot approximation left the R449 rectangles');
 const radius=6;
 let factor=one,B=zero;
 for(const c of cp){B=add(B,mul(pt(Math.abs(c)),factor));factor=mul(factor,pt(radius));}
 const fmod=add(rat(3,20),mul(rat(1,20),div(add(pt(radius),rat(1,radius)),pt(2))));
 const actNorm=add(branch.H.tot[0],add(mul(branch.H.tot[1],fmod),mul(branch.H.tot[2],B)));
 // A complex skew cross-product matrix has operator norm <= sqrt(2)|w|.
 // Each real basis vector field first gets its real Euclidean norm integrated.
 const M=mul(sqrt(pt(2)),actNorm);
 if(M[1]>=.6)throw Error('complex propagation bound');
 const sup=add(div(one,sub(one,M)),rat(1,2));
 let power=one;for(let j=0;j<degree;j++)power=mul(power,pt(radius));
 const tail=div(mul(pt(2),sup),mul(pt(radius-1),power));
 let peak=0;
 for(let j=0;j<=N;j++){
  const a=mul(PI,rat(Math.min(j,N-j),N));
  const co=vmCos(a);const x=j>N/2?neg(co):co;
  const z=residual(pre,x);peak=Math.max(peak,abs(z));
  if(j%10===0)console.log(JSON.stringify({stage:'validated-rim-root-collocation',node:j,through:peak}));
 }
 const step=div(mul(PI,pt(degree)),pt(2*N));
 const norm=div(one,sub(one,div(sq(step),pt(2))));
 const res=add(mul(norm,add(pt(peak),tail)),tail);
 return {n,N,degree,coefficient_literals:cp,source_hash:crypto.createHash('sha256').update(src).digest('hex'),slope,
  complex_integral:M[1],ellipse:radius,polynomial_norm:B[1],residual_nodes:peak,tail:tail[1],residual:res[1],parameter_error:div(res,pt(slope))[1]};
}
function vmCos(a){return new QJ([a,zero,zero,zero,zero]).trig()[1].c[0];}
const QJ=vm.runInNewContext(src+';J',{require,module:{exports:{}},__dirname});
module.exports={run,cp};
if(require.main===module)console.log(JSON.stringify(run(...process.argv.slice(2).map(Number))));
