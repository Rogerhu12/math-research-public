'use strict';
const fs=require('fs'),path=require('path');
const P=require('./c3_polar_pair_redesign'),C=require('./c3_local_shape_curvature'),M=require('./c3_anchored_shape_solver'),G=require('./c3_meridian_gauge'),Y=require('./c3_polar_local_replay');
const localRead=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');
function replay(x,read=localRead){
 const localOpts={Q:128,rad:72,steps:145,target:1.994,goal:.068,cw:18,gw:1,iters:11};
 const shape=M.fit(C,x,read,localOpts);
 const trial={Q:128,sourceRad:108,steps:185,rad:62,iters:9,goal:.042};
 const rmsChart=G.fit(x,shape,read,trial);
 const peakOpts={Q:128,sourceRad:118,steps:180,rad:88,iters:12,goal:.055,rmsWeight:.001};
 const peakChart=G.fit(x,shape,read,peakOpts);
 const fine=G.prepare(x,shape,read,{...peakOpts,Q:256,sourceRad:173,steps:243,rad:157}).ev(peakChart.z);
 const ray=M.fit(C,x,read,{...localOpts,target:1.990,goal:.068,cw:20,gw:1,rays:30,raySteps:145,rayWeight:3,iters:8,start:shape.z,dirs:shape.dirs});
 return {shape,world:Y.audit(x,shape,read),rmsChart,peakChart,peakFine:fine,ray,rayWorld:Y.audit(x,ray,read)};
}
module.exports={replay};if(require.main===module){const x=process.argv[2]?JSON.parse(fs.readFileSync(process.argv[2],'utf8')):P.cold(localRead).twoDirections.x;console.log(JSON.stringify(replay(x)));}