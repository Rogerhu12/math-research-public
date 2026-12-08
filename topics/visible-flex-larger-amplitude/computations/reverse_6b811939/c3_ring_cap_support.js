'use strict';
const C=require('./c3_cap_height_band');
function make(read,steps=290,Q=128){
 const a=read('threefold_receiver_north'),p='cloud.push(y.slice(0,Q).map(x=>x.slice(0,3)))',b=a.replace(p,'cloud.push(y.slice(0,Q).map(x=>[...x.slice(0,3),...x.slice(9,12)]))');if(a===b)throw Error('unknown polar cloud signature');const mod={exports:{}};new Function('module','require','process',b)(mod,require,{argv:[]});const out=[];for(const [param,cut,scale,sign,z] of [[C.input.N,1.65,1,1,0],[C.input.S,.52,C.input.lambda,-1,C.input.H]]){const cap=mod.exports.run({C:param[0],b0:param[1],S:cut,Q,steps,meshRings:steps,cloud:true});out.push(cap.cloud.flatMap(row=>row.map(([x,y,zz,nx,ny,nz])=>[-scale*x*nx-scale*y*ny-(z+sign*scale*zz-2.4)*sign*nz,-sign*nz])));}
 return dz=>out.map((rows,i)=>rows.reduce((v,r)=>Math.min(v,r[0]+r[1]*(i?0:dz)),Infinity));
}
module.exports={make};
