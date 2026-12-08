'use strict';
const A=require('./coherent_mirror_audit'),P=require('./soft_axis_single_g'),H=require('./multiray_soft_cold');
function cold(){let r;H.run({},(z,f)=>{const p=P.setup(z,f.x),out=[];for(const sub of [40,96,192,384]){const o=A.measure(p.d,p.model,{full:.041,end:.32,sub,part:2,Q:128});out.push({sub,axisGram:o.axisGram,axisK:o.axisK,G:o.G,C:o.C,D:o.D,globalK:o.peakK});}r=out;});return r;}
module.exports={cold};if(require.main===module)console.log(JSON.stringify(cold()));
