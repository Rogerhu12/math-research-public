'use strict';
// Complete independent inputs for two different regular polar-cap candidates.
// No north pose, sampled boundary, or saved Newton state is needed.
const boundary={R:1.1602048017001125,p:-.5272256742211793,K:.19013924404163388,m:[0,-.18181159128552904,.002705119605785607,-.004885235438276413,-.013735851268654498,.004728764712777666,-.010191854323742663],n:[0,0,.3875714094438504,-.16582630050327474,.09134534641605724,-.0426991338132219,.023973188957832802,-.0011820270782868293]};
const weights=[1.336719679932487,1.5955390821368434,2.0852540485768185,1.8035940837917204,.8649277458647509,.34749915383046737,.2299757553036723];
module.exports={boundary,weights};
if(require.main===module){const chart=process.argv[2]||'n';if(!['n','m'].includes(chart))throw Error('Select n or m');require('./south_pole_audit').run(boundary,weights,chart,undefined,x=>console.log(JSON.stringify(x)));}
