'use strict';
function compile(read){const orig=read('c3_frozen_arc_design'),model={exports:{}},mod={exports:{}};let s=orig;
 function swap(a,b){if(!s.includes(a))throw Error('parent signature '+a.slice(0,30));s=s.replace(a,b);}
 swap('d=2+3*J;','d=4+3*J;');swap('}return a;}\\n function apply'.replace('\\n','\n'),'}a.push(Array(9).fill(0),Array(9).fill(0));return a;}\n function apply');
 swap('const denom=Math.sqrt(A*B);', 'let la=0,lb=0;for(const [st,f] of ps){la+=f*z[st+d-2];lb+=f*z[st+d-1];}const sa=Math.exp(la),sb=Math.exp(lb);A*=sa;B*=sb;if(lin){for(let i=0;i<ns;i++){dA[i]*=sa;dB[i]*=sb;}for(let i=0;i<ps.length;i++){dA[i*d+d-2]+=A*ps[i][1];dB[i*d+d-1]+=B*ps[i][1];}}const denom=Math.sqrt(A*B);');
 swap('w0=.045,wx=3,wq=t.w','w0=.015,wx=3,wq=t.w');
 swap('loss+=wq*(w0*quad+wx*ex*ex);','const pw=.20*(p/(o.reference||.048))**6;loss+=wq*(w0*quad+wx*ex*ex+pw*p*p);');
 swap('+wx*ex*dx);for(let k=0;k<=h;k++)','+(wx*ex+4*pw*p)*dx);for(let k=0;k<=h;k++)');
 swap('+(ex>0?wx*dx*vx[k]:0)','+((ex>0?wx:0)+4*pw)*dx*vx[k]');
 new Function('module','require','process',s)(model,require,{argv:[]});
 const s2=read('c3_frozen_arc_refine');new Function('module','require','process',s2)(mod,n=>n.endsWith('c3_frozen_arc_design')?model.exports:require(n),{argv:[]});
 return {...mod.exports,prep:model.exports.prep};
}
function expand(z,K,J,m,J0=J){const d=2+3*J0,p=4+3*J,a=Array(K*p).fill(0);for(let i=0;i<K;i++)for(let j=0;j<Math.min(d,p-2);j++)a[i*p+j]=z[i*d+j];return a;}
module.exports={compile,expand};