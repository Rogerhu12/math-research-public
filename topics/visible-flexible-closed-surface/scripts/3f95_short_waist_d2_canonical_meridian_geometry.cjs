'use strict';

const canonical=require('./3f95_short_waist_d2_canonical_meridian_gram.cjs');
const tube=require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs');
const size=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const reference=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
const band=require('./3f95_short_waist_d2_prefix_closed_production.cjs');
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const [dir,out,levels='11',panels='8192']=process.argv.slice(2);
if(!out)throw Error('supply the full coefficient directory and the output directory');
const data=canonical.input(dir),retained=band.literalBand(path.join(dir,'band'));
const diameter=size.correlatedDiameter(data.field,data.physical,reference,256,1024);
const material=size.material([retained.rows[0]]),marks=size.marker(data.field,data.physical);
fs.mkdirSync(out,{recursive:true});
const info={tags:data.tags,diameter,material,marks,source:crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex')};
fs.writeFileSync(path.join(out,'size-and-material.json'),JSON.stringify(info)+'\n');
console.log(JSON.stringify(info));
const result=tube.runVerified(data,'tube',128,Number(levels),Number(panels),out,true);
console.log(JSON.stringify({tags:data.tags,complete:result.complete,minima:result.history.at(-1).paid_bounds}));
if(!result.complete)process.exitCode=1;

