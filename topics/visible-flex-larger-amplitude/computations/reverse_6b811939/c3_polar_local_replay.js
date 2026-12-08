'use strict';
const fs=require('fs'),path=require('path');
const P=require('./c3_polar_pair_redesign'),C=require('./c3_local_shape_curvature'),G=require('./c3_local_gram');
const localRead=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');
function audit(x,state,read=localRead,options={}){
 const key='if(o.capture)o.capture(r.s,L,world);';
 const modified=name=>{
  const src=read(name);if(name!=='c3_finite_pair_rich')return src;
  if(!src.includes(key))throw Error('world-capture signature changed');
  return src.replace(key,'if(o.local)o.local(r.s,L,angles,world);'+key);
 };
 const A=C.prep(x,read,{Q:64,rad:40,steps:75,dirs:state.dirs});
 return P.inspect(x,modified,{q:256,rad:110,steps:230,N:120,rays:48,raySteps:280,...options,local:A.local(state.z)});
}
function replay(x,read=localRead){
 const curve=C.fit(x,read,{Q:128,rad:72,steps:145,iters:9,target:9.72/4.934});
 const mix=G.fit(C,x,read,{Q:128,rad:52,steps:145,dirs:curve.dirs,gw:1,cw:12,target:1.990,iters:6,start:curve.z});
 return {curve,curveAudit:audit(x,curve,read),mix,mixAudit:audit(x,mix,read)};
}
module.exports={audit,replay};
if(require.main===module){const x=process.argv[2]?JSON.parse(fs.readFileSync(process.argv[2],'utf8')):P.cold(localRead).twoDirections.x;console.log(JSON.stringify(replay(x)));}
