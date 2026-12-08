'use strict';
const {run}=require('./multiray_soft_cold'),P=require('./soft_axis_single_g'),O=require('./pulse_whole_fit');
function cold(opts={}){let report;run({M:256,northQ:128,stages:2},(old,a)=>{const pack=P.setup(old,a.x,{N:3072,fieldJ:10,fieldR:15,fieldEnd:1.1});report=O.solve(pack.d,pack.model,null,opts);});return report;}
module.exports={cold};if(require.main===module)console.log(JSON.stringify(cold(process.argv[2]?JSON.parse(process.argv[2]):{})));
