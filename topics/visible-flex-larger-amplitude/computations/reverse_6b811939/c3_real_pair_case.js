'use strict';
const shape=require('./c3_finite_pair_rich'),L=require('./c3_finite_rich_fit'),chart=require('./c3_finite_material'),cert=require('./c3_chart_bound'),support=require('./c3_polar_support'),curv=require('./c3_metric_K');
const word=[-.66,2.36,3.1,2.24,.82,.76,0,0,0,0],bracket=[2.02,2.18],eps=.19;
const start=[.72,1,-.15,0,0,0,0,0,0,0,0];
function design(stage=2,read){const first=L.fit(word,bracket,eps,{q:32,rad:16,steps:44,N:40,stepsFit:12,start},read);if(stage===1)return first;
 const input=first.x.concat(Array(31-first.x.length).fill(0)),second=L.fit(word,bracket,eps,{q:64,rad:20,steps:64,N:64,stepsFit:12,damp:.025,start:input},read);if(stage===2)return second;
 const extended=second.x.concat(Array(59-second.x.length).fill(0));return L.fit(word,bracket,eps,{q:64,rad:26,steps:70,N:100,stepsFit:15,damp:.014,start:extended},read);}
function audit(x,o,read){const pts=[],rows=[],Q=o.q,visit=(u,n)=>pts.push([u[0]*n[0]+u[1]*n[1]+u[2]*n[2],n[2]]);const evaluate=shape.model(word,bracket,eps,{...o,onShoulder:visit,capture:(s,L,w)=>rows.push({s,w})},read);
 const world=evaluate(x,true);rows.poleHeight=world.pose;rows.D=world.D;support.cap(word[0],eps,word[1],Q,o.steps,visit);
 const lam=world.w[1]*x[1];support.cap(word[2],world.w[2]*eps*x[0],world.arcSouth,Q,o.steps,(u,n)=>visit([lam*u[0],lam*u[1],world.pose-lam*u[2]],[n[0],n[1],-n[2]]));
 const intrinsic=curv.inspect(rows,Q);delete intrinsic.rows;return {world,rows,intrinsic,global:support.whole(pts,world.C,world.D)};}
function run(stage=2,read){const r=design(stage,read);const coarse=audit(r.x,{q:64,rad:38,steps:102,N:100},read),c=chart.fit(coarse.rows,64,null,4,4,10),bound=cert.bound(c.x,4,4,64),fine=audit(r.x,{q:128,rad:88,steps:210,N:160},read),returnChart=chart.compile(fine.rows,128,4,4)(c.x);delete fine.rows;return {stage,log:r.log,x:r.x,world:fine.world,global:fine.global,intrinsic:fine.intrinsic,chartWord:c.x,chartLog:c.log,chart:returnChart,chartPolynomialBound:bound};}
module.exports={run,design,audit,word,bracket,eps,start};if(require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||2))));
