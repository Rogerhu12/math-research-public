'use strict';
const {run:initial}=require('./multiray_soft_cold'),P=require('./soft_axis_single_g'),W=require('./pulse_whole_fit'),C=require('./second_pulse_collar'),D=require('./pulse_connection_fit');
const {material}=require('./material'),{develop}=require('./hard_prefix'),{check}=require('./hard_circle_sixjet'),{FFT}=require('../r389_receiver_core'),{gates}=require('./circle_order');
function run(mode='long',collect=null){let receipt;initial({M:256,northQ:128,stages:2},(raw,old)=>{const p=P.setup(raw,old.x);W.solve(p.d,p.model,null,{},(d,first,g)=>{
 if(mode==='connection'){receipt=D.advance(d,first.x,{nj:11,nr:18,finish:1.47,iter:12,connection:.0028});return;}
 const w=material({alpha:1.28,upper:3,low:1.28/(.88**2*3.4),width:.32,sigma:.16,eps:.008}),Q=2048,core=.3855996561134132,end=.4806285415770337,
 a=check(g,w,develop,FFT,gates,Q,3400,.52,core,true),seed={init(n,m,V){n.set(a.field.n);m.set(a.field.m);V.set(a.field.V);}},b=check({at:t=>g.at(core+t)},seed,develop,FFT,gates,Q,1080,.15,end-core,true),
 front={...b,C:Math.max(a.C,b.C),allG:Math.max(a.allG,b.allG),hardD:Math.max(a.hardD,b.hardD),minS:Math.min(a.minS,b.minS)};
 receipt=C.solve(d,first.x,g,front,{iterate:14,nj:11,nr:19,connection:.0028},collect?((data,fit)=>collect(data,fit,g)):null);receipt.hard={q:Q,core,end,G:front.allG,C:front.C,minN:Math.min(a.minN,b.minN),seamK:g.at(end).K};});});return receipt;}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(process.argv[2])));
