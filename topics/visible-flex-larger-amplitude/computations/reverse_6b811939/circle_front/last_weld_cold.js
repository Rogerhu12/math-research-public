'use strict';
const C=require('./local_pulse_cold'),W=require('./weld_last_positive');
function run(){let report;C.run('long',(d,x,g,cfg)=>{const tip=2.075756261859234,w=W.build(d,g,x,cfg,tip,{cut:1.35,width:.17,M:174,J:12,Q:128,smooth:4,edgeQ:512});report={cap:w.receipt,whole:W.audit(d,g,w,{Q:128,split:1})};});return report;}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run()));
