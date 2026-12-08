'use strict';
// A full nonlinear root uses the two conformal layer lengths together with all tensor modes.
const {base}=require('./two_mode_meridian_word'),{run}=require('./division_free_collar'),{root}=require('./mirror_joint'),{audit}=require('./actual_collar_world');
const sequence=[.012,.025,.045,.065,.08,.09,.10,.11,.12,.135,.15,.18,.22,.28];
function design(limit=.045,log=()=>{}){const opt={base,J:6,per:7,Nr:12,iter:22},z=[.0009810964049968168,.0009904340309523241];
 let x=z,y=run(x,[.012,.0072],opt).y,states=[];for(const a of sequence){if(a>limit)break;const amp=[a,.6*a],v=root(x,amp,opt,y);if(v.err>3e-8)throw Error('bordered residual '+v.err);x=v.x;y=v.y;const c=run(x,amp,opt,y),world=audit(c,{Q:128,capSteps:144});
 const info={amp,x:x.slice(),actual:world,rootResidual:v.err};states.push(info);log(info);}return states;}
module.exports={design};
if(require.main===module){design(Number(process.argv[2]||.045),v=>console.log(JSON.stringify(v)));}