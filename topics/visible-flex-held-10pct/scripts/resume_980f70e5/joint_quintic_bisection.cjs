"use strict";
const fs=require('node:fs');
const {ids}=require('./joint_common_positive_annulus.cjs');
const {words,hash}=require('./joint_positive_height.cjs');
const {bisectTrial}=require('./joint_tuned_relative_height.cjs');
const {refine}=require('./joint_quintic_equation.cjs');

function bisect(w,raw,geo){
 const j=hash(words(w.jets.flat(2)));
 if(j!=='0cee7e739c1250eec554b99c1917fae6d61974f59dd14c64788bc9bf8e9d2e55'||w.canonical!==ids.canonical||w.radial.length!==627)throw Error('Different preceding material field');
 const fine=bisectTrial({rat:w.radial,jets:w.jets});
 return refine({...w,radial:fine.rat,jets:fine.jets},raw,geo,128,24,512);
}
module.exports={bisect};
if(require.main===module){
 const [r,g,w,out]=process.argv.slice(2);
 const read=(name,id)=>{const b=fs.readFileSync(name);if(id&&hash(b)!==id)throw Error('Changed scientific input '+name);return JSON.parse(b);};
 fs.writeFileSync(out,JSON.stringify(bisect(read(w),read(r,ids.raw),read(g,ids.geo)))+'\n');
}
