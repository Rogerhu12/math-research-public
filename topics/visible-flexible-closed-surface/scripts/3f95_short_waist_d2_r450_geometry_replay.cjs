'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const input=require('./3f95_short_waist_d2_prefix_closed_production.cjs'),fine=require('./3f95_short_waist_d2_prefix_finite.cjs');
const f=require('./3f95_short_waist_d2_finite_cooriented_positions.cjs'),A=require('./3f95_short_waist_d2_hermite_positions.cjs');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const bandTag='9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e';
const baseTag='f6d0bf19c409a461fbdebc2b199744a053acc02fa35ea12fde07ae835733e19d';
const baseControls='59824cb2f29464252248452bf396e4664ad80e9f4fc0a7922882dc43b5238542';
const oldTag='736d84bf8cd9d4679b2e3e9ed3578bb2f7092cc30c7fd5e282f2e4b5de34009f',oldBare='eb1ff18fea74ce1119f4d206075c265b37d94b89e521fde164b8ab8188f49b0d',oldDelta='48642570606ec2f249983bf58e19a6332f102b28a76ab4550f83f645bd1daff6';
const tag='2aec58b4b9396700e2b197b8b6dcb8cee49ee435533c1430e243745feeb626cf',bare='586abe3c1900737ee99710eef73e1169b375c44beacce294430ae72cf3e6b832',delta='dcdea1784a2b4aff14b343e0494c1cb646bb31293c82e57daa92a26e336913c3';
function literal(raw,length,expected){
 if(raw.length!==8*length||sha(raw)!==expected)throw Error('registered control vector differs');
 const c=Array.from({length},(_,i)=>raw.readDoubleLE(8*i));if(!c.every(Number.isFinite))throw Error('nonfinite control');
 return c;
}
function reproduce(band,out,logfile){
 const rows=fs.readFileSync(logfile,'utf8').split(/\r?\n/).flatMap(line=>{
   const i=line.indexOf('{');if(i<0)return [];try{return [JSON.parse(line.slice(i))];}catch{return [];}
 });
 function entry(stage){const a=rows.filter(q=>q.stage===stage);if(a.length!==1)throw Error('ambiguous registered log entry '+stage);return a[0];}
 const base=entry('R445-selected-controls'),last=entry('final-literal-increment');
 if(base.finite_field!==baseTag||base.sha256!==baseControls||last.parent!==oldTag||last.sha256!==delta)throw Error('different public job control record');
 const body=input.literalBand(band),baseDir=path.join(out,'R445'),oldDir=path.join(out,'R448');
 const co=literal(Buffer.from(base.base64_f64le,'base64'),180,baseControls);
 const core=fine.write(fine.build(body,co,6,17),baseDir,baseControls,bandTag,6,17);
 if(core.sha256!==baseTag)throw Error('wrong initial finite position');
 // The R448 output did not print its 180-vector. Reproduce those eight steps.
 f.run(band,baseDir,oldDir,8);
 const old=path.join(oldDir,'step-8');
 if(sha(fs.readFileSync(path.join(old,'graph.json')))!==oldTag)throw Error('different graph before the recorded increment');
 const Y=f.read(old,body,oldBare,oldDelta),R=A.seal(A.radialField(Y)),cols=f.datasets(Y,R,9).grid(28,12,.13,.19).cols;
 const dc=literal(Buffer.from(last.base64,'base64'),cols.length,delta),target=path.join(out,'R450');
 const ans=f.candidate(Y,R,cols,dc,target,oldTag);
 if(ans.entity!==tag||ans.geometry.underlying_table!==bare||ans.geometry.position_increment!==delta)
   throw Error('reconstructed combination is not the R450 terminal field');
 console.log(JSON.stringify({stage:'R450-original-selected-field-reproduced',entity:tag,bare,delta,positions_reapplied:1,search_steps_repeated_after_R448:0}));
}
if(require.main===module)reproduce(...process.argv.slice(2));
module.exports={reproduce,tag,bare,delta,bandTag};
