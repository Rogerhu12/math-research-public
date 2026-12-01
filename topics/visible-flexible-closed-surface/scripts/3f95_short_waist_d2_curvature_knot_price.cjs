'use strict';
// Fit the fifth physical group on native Hermite knots and the physical spline breakpoints.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const Current=require('./3f95_short_waist_d2_inner_equator_continuation.cjs');
const Knots=require('./3f95_short_waist_d2_physical_knot_contacts.cjs');
const Step=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const prev='06cfaff2b4b9ab92cc126ab493b2e04b14272cc6d4162ac81976be8a8b243e78';
const sha=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');
function solve(dir,out){
 const {data,p}=Current.input(dir,'native-knots-rim.json',prev),
       anc=data.physical.map(g=>({radial_spans:g.R,angular_order:g.M,coefficients:g.c})),
       chart={R:data.chart.R,M:data.chart.M,Q:data.chart.length,c:data.chart.c},
       radial=Knots.generate(data.field.charts[2].knots.at(-1)).knots;
 let c=p.coefficients;const result={...p,continued_from:prev,continuation:[]};
 for(const grid of [[23,64,0,.114,16,.09],[27,76,.317,.102,18,.085],[37,88,0,.094,22,.075]]){
   const [nr,nu,offset,ell,passes,bend]=grid;
   for(let it=0;it<2;it++){
     const y=Step.run(data.field,chart,nr,nu,offset,28,11,1,c,true,true,anc,ell,null,passes,bend,true,true,
        {nativeKnots:true,radial,curvatureLimit:2.601,curvatureGoal:2.597,curvatureWeight:1.15,restoreCurvature:true});
     c=y.c;const a=y.hist[0],b=y.hist.at(-1),item={grid,accepted:y.hist.length-1,old:[a.G,a.K,a.kAt],actual:[b.G,b.K,b.kAt],source:b.source?.proposal??'signed'};
     result.coefficients=c;result.controls=sha(c);result.continuation.push(item);
     fs.writeFileSync(out+'.tmp',JSON.stringify(result)+'\n');fs.renameSync(out+'.tmp',out);
     console.log(JSON.stringify({controls:result.controls,...item}));if(y.hist.length===1)break;
   }
 }
}
module.exports={solve};
if(require.main===module)solve(...process.argv.slice(2));
