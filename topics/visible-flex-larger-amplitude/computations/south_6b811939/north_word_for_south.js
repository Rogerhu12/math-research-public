'use strict';
/** Build the high north collar dataset from its declared R1368 donor and radial shoulder controls. */
const fs=require('node:fs'),path=require('node:path');
function northWord(modulePath,retained=7,options={}) {
 const {A,seed}=require(path.resolve(modulePath)),donor=A.polarDonor(seed.a0,seed.cut,seed.C);
 const reference=A.controlledShoulder(A,donor,seed.b,{j:7,q:80,steps:720,keep:true});
 const j=options.j??19,Q=options.Q??256,gcq=options.gcq??192,steps=options.steps??256,capSteps=options.capSteps??216;
 if(!Number.isInteger(Q)||Q<64||(Q&(Q-1)))throw Error('physical angle count must be a power of two and at least 64');
 const world=A.outwardWorld(A,donor,seed.b,{j,gcq,q:Q,steps,capSteps,reference,pose:true});
 const y=world.port.y,R=y[2*j+1],p=-y[2*j+2],n=Array.from({length:retained+1},(_,k)=>y[k]/R),m=Array.from({length:retained},(_,k)=>-y[j+1+k]/R);
 if(options.frameDigits!==undefined&&(!Number.isInteger(options.frameDigits)||options.frameDigits<0||options.frameDigits>15))throw Error('frameDigits must be an integer from 0 to 15');
 const frame=Array.from({length:17},(_,i)=>Array.from(world.rim[i*Q/64],v=>options.frameDigits===undefined?v:Number(v.toFixed(options.frameDigits))));
 return {R,p,K:world.port.K,n,m,frame,northJ:j,referencedOrder:7,northG:world.G,northC:world.C,referenceMetric:seed.b,resolution:{j,Q,gcq,steps,capSteps}};
}
if(require.main===module){
 const word=northWord(process.argv[2],Number(process.argv[4]||7),JSON.parse(process.argv[5]||'{}'));
 fs.writeFileSync(process.argv[3],JSON.stringify(word)+'\n');
}
module.exports={northWord};
