'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const parent=require('./3f95_short_waist_d2_joint_exchange_gram.cjs');
const Gram=require('./3f95_short_waist_d2_canonical_meridian_gram.cjs');
const Physical=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const fifth='b9216abc1d486fa4df374bc07c81ea427e26632a3c9ae5ab7373949bea47ba3e';
const digest=c=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(c).buffer)).digest('hex');
function input(dir,file,expected) {
 const data=parent.input(dir),p=JSON.parse(fs.readFileSync(path.join(dir,file)));
 if(p.parent!==data.tags[0]||p.material!==data.tags[2]||p.previous!==data.tags.at(-1)||
    JSON.stringify(p.ancestors)!==JSON.stringify(data.tags.slice(3))||p.controls!==expected||
    digest(p.coefficients)!==expected||p.radial_spans!==28||p.angular_order!==11||
    p.inner_equator_free!==true||p.coefficients.length!==945) throw Error('different inner equator child');
 return {data,p};
}
function solve(dir,output,repair=false){
 const data=parent.input(dir),cfg={R:data.chart.R,M:data.chart.M,Q:data.chart.length,c:data.chart.c};
 const anc=data.physical.map(z=>({radial_spans:z.R,angular_order:z.M,coefficients:z.c}));
 const seed=repair?input(dir,'free-rim-positions.json',fifth).p:null;
 const result={parent:data.tags[0],material:data.tags[2],ancestors:data.tags.slice(3),previous:data.tags.at(-1),
   radial_spans:28,angular_order:11,inner_equator_free:true,...(seed?{continued_from:seed.controls}:{}),history:[]};
 const settings=repair?{nativeKnots:true,radial:{3:[.45,.955],4:[1/6],5:[.045,.54,.4086272321428572]},
   curvatureLimit:2.605,curvatureGoal:2.602,curvatureWeight:1,restoreCurvature:true}:null;
 const grids=repair?[[29,61,.403,.105,15,.10],[31,69,.711,.105,16,.095],[37,79,.277,.092,18,.085],[43,85,.523,.088,18,.08]]:
   [[39,69,.477,.105,16,.075],[51,81,.283,.09,20,.065]];
 let c=seed?.coefficients??null;
 for(const grid of grids)for(let i=0;i<(repair?2:4);i++){
   const [nr,nu,off,ell,passes,bend]=grid;
   const y=Physical.run(data.field,cfg,nr,nu,off,28,11,1,c,true,true,anc,ell,null,passes,bend,true,true,settings);
   c=y.c;const old=y.hist[0],last=y.hist.at(-1);
   const row={grid,initial:[old.G,old.K,old.kAt],accepted:y.hist.length-1,final:[last.G,last.K,last.kAt],
     source:last.source?.proposal??'signed'};
   result.history.push(row);result.controls=digest(c);result.coefficients=c;
   fs.writeFileSync(output+'.tmp',JSON.stringify(result)+'\n');fs.renameSync(output+'.tmp',output);
   console.log(JSON.stringify({controls:result.controls,...row}));if(y.hist.length===1)break;
 }
}
function certify(dir,file,expected,out,goal) {
 const {data,p}=input(dir,file,expected);
 data.tags.push(expected);data.physical.push({R:28,M:11,c:p.coefficients,inner_equator_free:true});
 Gram.certifyInput(data,Number(goal),1024,2048,14,out,null,[12567,.5166836734693878]);
}
if(require.main===module){
 const [action,...args]=process.argv.slice(2);
 if(action==='initial')solve(...args);
 else if(action==='repair')solve(args[0],args[1],true);
 else if(action==='gram')certify(...args);
 else if(action==='repaired-gram'){
   const [dir,out]=args,expected='06cfaff2b4b9ab92cc126ab493b2e04b14272cc6d4162ac81976be8a8b243e78';
   const {data,p}=input(dir,'native-knots-rim.json',expected);
   const old=input(dir,'free-rim-positions.json',fifth).p;
   if(p.continued_from!==fifth)throw Error('incorrect curvature-repair ancestor');
   const group=c=>({R:28,M:11,c,inner_equator_free:true});
   data.tags.push(expected);data.physical.push(group(p.coefficients));
   Gram.certifyInput(data,.08516,1536,2048,15,out,null,[12416,.5169966254218223],{...group(old.coefficients),sha:fifth});
 }
 else throw Error('initial/repair DIRECTORY OUT or gram DIRECTORY CHILD-FILENAME EXPECTED-SHA OUT GOAL');
}
module.exports={input,solve,certify};
