'use strict';
const pair=require('./c3_real_pair_case'),fit=require('./c3_fermi_fit'),probe=require('./c3_finite_fermi_cold');
function run(read){const x=pair.design(3,read).x,v=fit.optimize(x,{Q:64,rad:22,rays:8,raySteps:36,iters:7,active:[0,1,2,3,4,5,6,7,17,18,19,20,21,32,33,34,35]},read);return {controls:v.x,log:v.logs,independent:probe.audit(v.x,read)};}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run()));
