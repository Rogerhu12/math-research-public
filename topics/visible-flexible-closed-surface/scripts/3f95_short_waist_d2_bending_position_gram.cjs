'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const previous=require('./3f95_short_waist_d2_canonical_meridian_gram.cjs');
const controlSHA='5bef209f288e9576f61d9226f3be48bc7c73f2607977a532b61fa1a6c3e2d61d';
function input(dir) {
 const data=previous.input(dir),z=JSON.parse(fs.readFileSync(path.join(dir,'new-bending-position.json')));
 const bytes=Buffer.from(Float64Array.from(z.coefficients).buffer),sha=crypto.createHash('sha256').update(bytes).digest('hex');
 if(z.parent!==data.tags[0]||z.material!==data.tags[2]||z.controls!==controlSHA||sha!==controlSHA||
    z.previous!==data.tags.at(-1)||JSON.stringify(z.ancestors)!==JSON.stringify(data.tags.slice(3))||
    z.radial_spans!==30||z.angular_order!==11||z.coefficients.length!==945)throw Error('wrong third physical increment');
 data.tags.push(sha);
 data.physical.push({R:30,M:11,c:z.coefficients});
 return data;
}
module.exports={input};
if(require.main===module){
 const [dir,out]=process.argv.slice(2);
 if(!out)throw Error('usage: INPUT-DIR OUTPUT-JSON');
 previous.certifyInput(input(dir),.09655,1024,2048,13,out,null,[3752,.13143982002249718]);
}
