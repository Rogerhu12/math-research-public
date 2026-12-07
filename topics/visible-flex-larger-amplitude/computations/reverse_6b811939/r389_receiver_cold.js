'use strict';
// Cold nonlinear cap -> waist solve on a prescribed signed radial profile.
// Each amplitude is a new design: W is solved and is reprinted.
const model=require('./r389_free_waist_metric');
const API={...require('./r389_receiver_core'),...require('./r389_inner_m_disk')};
const word={
  "kctrl": [
    -0.4268822795108507,
    0.6754177554361278,
    0.23884825128277726,
    0.7051706994523083,
    -0.12002190754571004
  ],
  "kedge": 0.33753240822814407,
  "cap": {
    "weights": [
      0.3921027296262192,
      0.6303766563946316,
      1.2958162789231944,
      1.514031806942788,
      1.4983302435963912,
      1.881139382684355,
      1.5103607851970393,
      0.5569855175099743,
      0.29657652854160127
    ]
  },
  "tail": 0.03223306583752856
};
function options(){let v={j:5,n:128,nr:11,steps:120,amp:"0.03,0.20,0.38,0.54",worldQ:256,worldSteps:400,worldNr:15,capSteps:100};for(let i=2;i<process.argv.length;i++){let a=process.argv[i].replace(/^--/,'');if(!Object.hasOwn(v,a))throw Error("Unknown option "+a);v[a]=a==='amp'?process.argv[++i]:Number(process.argv[++i]);}return v;}
function main(){const o=options(),cfg={j:o.j,n:o.n,nr:o.nr,steps:o.steps,its:15,kedge:word.kedge,tail:word.tail,kctrl:word.kctrl,capctrl:word.cap};let state={x:[0.4383325195312501,...Array(o.j-1).fill(0)]};
for(const amp of o.amp.split(',').map(Number)){const sol=model.fitWaist(API,state,amp,cfg);const audit=model.capToWaist(API,sol.x,amp,{...cfg,n:o.worldQ,steps:o.worldSteps,nr:o.worldNr,world:true,weld:.07,capWeld:.02,capSteps:o.capSteps});
console.log(JSON.stringify({amp,metricWord:{...word,W:sol.x[0]},positiveCapMixed:[amp,...sol.x.slice(1)],allRetainedWaistMixed:sol.res,fullWaistMixed:sol.fullM,retainedNewtonHistory:sol.hist,worldFixedShapeEvaluation:{waistMixed:audit.fullM,turn:audit.turn,...audit.audit}}));state={x:sol.x,seed:sol.seed};}}
if(require.main===module)main();
module.exports={word};
