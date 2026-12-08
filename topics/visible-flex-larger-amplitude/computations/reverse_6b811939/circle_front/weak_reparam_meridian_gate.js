'use strict';
const F=require('./weak_focal_cells'),I=require('./weak_verified_strip');
function measure(x,depth=7,N=8192){const tb=F.worktable(N),L=I.L,branches=[];
 function integral(controls,depth){if(!depth){const u=F.part(F.hull(controls),0);return I.root(I.dot(u,u));}const [a,b]=F.split(controls,I.C(.5));return I.scale(I.add(integral(a,depth-1),integral(b,depth-1)),.5);}
 for(const k of [0,N]){const A=F.columnCov(tb,k,k),pieces=F.build(A,x,16,12);let t=[0,0];for(const p of pieces)t=I.add(t,I.prod(I.div(L,I.C(pieces.length)),integral(p[1],depth)));branches.push(t);}
 const raw=I.sub(branches[0],branches[1]);const y=I.C(.435);const cap=I.div(I.scale(I.sub(y,I.div(I.prod(y,I.sq(y)),I.C(3))),2),I.root(I.C(2.66)));
 const full=branches.map(a=>I.add(I.add(I.cut,cap),a));const diff=I.sub(I.sq(full[0]),I.sq(full[1])),den=I.add(I.sq(full[0]),I.sq(full[1])),bias=I.div(diff,den);
 return{N,depth,shoulder:branches,gap:raw,full,bias};}
module.exports={measure};
if(require.main===module){const x=require('./weak_variable_cylinder_fit').run({steps:24}).shape,hash=require('node:crypto').createHash('sha256').update(JSON.stringify(x)).digest('hex');if(hash!=='eb659704c8a442c240f86c7b9e2122f2b61396028794cd35584ddf5a4df0c4e2')throw Error('Different first24 word');const out=measure(x,7,8192);if(!(out.gap[1]<0&&out.bias[1]<-.00046592))throw Error('Meridian gap not certified');console.log(JSON.stringify(out));}
