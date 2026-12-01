'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const canonical=require('./3f95_short_waist_d2_canonical_meridian_gram.cjs');
const previous=require('./3f95_short_waist_d2_bending_position_gram.cjs');
const controlSHA='6ad9a8302adf7febeca65e12626153ab18bfef1868e36ec6c8c5903db7060d62';
function input(dir) {
 const data=previous.input(dir),z=JSON.parse(fs.readFileSync(path.join(dir,'new-exchange-wide.json')));
 const sha=crypto.createHash('sha256').update(Buffer.from(Float64Array.from(z.coefficients).buffer)).digest('hex');
 if(z.parent!==data.tags[0]||z.material!==data.tags[2]||z.controls!==controlSHA||sha!==controlSHA||
    z.previous!==data.tags.at(-1)||JSON.stringify(z.ancestors)!==JSON.stringify(data.tags.slice(3))||
    z.radial_spans!==36||z.angular_order!==13||z.coefficients.length!==1353)throw Error('wrong fourth physical increment');
 data.tags.push(sha);data.physical.push({R:36,M:13,c:z.coefficients});return data;
}
module.exports={input};
if(require.main===module){
 const [dir,out]=process.argv.slice(2);if(!out)throw Error('usage: INPUT-DIR OUTPUT-JSON');
 canonical.certifyInput(input(dir),.091,1024,2048,13,out,null,[3752,.5126152980877391]);
}
